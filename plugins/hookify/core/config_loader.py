#!/usr/bin/env python3
"""
============================================================
FILE: config_loader.py
MỤC ĐÍCH: Tải và phân tích file cấu hình rule cho plugin hookify
CÁCH HOẠT ĐỘNG:
  1. Tìm tất cả file .claude/hookify.*.local.md
  2. Đọc frontmatter YAML (phần giữa ---) để lấy cấu hình rule
  3. Đọc body (phần sau ---) để lấy message cảnh báo
  4. Tạo đối tượng Rule từ dữ liệu đã phân tích
  5. Lọc rule theo event type và trạng thái enabled

CẤU TRÚC FILE RULE (.claude/hookify.*.local.md):
  ---
  name: ten-rule
  enabled: true
  event: bash          ← Loại sự kiện (bash/file/stop/prompt/all)
  pattern: "rm -rf"   ← Mẫu regex để khớp
  action: warn         ← Hành động (warn = cảnh báo, block = chặn)
  ---
  ⚠️ Lệnh nguy hiểm!  ← Message hiển thị khi rule khớp

THUẬT NGỮ:
  - Frontmatter: Metadata YAML ở đầu file Markdown (giữa hai dấu ---)
  - Rule: Quy tắc - điều kiện + hành động khi điều kiện đúng
  - Condition: Điều kiện - field + operator + pattern
  - Dataclass: Lớp dữ liệu Python - tự tạo __init__, __repr__
  - Glob: Mẫu tìm file (ví dụ: *.md = tất cả file .md)
============================================================
"""

import os
import sys
import glob
import re
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field


@dataclass
class Condition:
    """
    Một điều kiện đơn lẻ để khớp (matching).
    
    Ví dụ:
      Condition(field="command", operator="regex_match", pattern="rm -rf")
      → Kiểm tra xem lệnh bash có chứa "rm -rf" không
    
    Thuộc tính:
      field: Trường cần kiểm tra ("command", "new_text", "file_path"...)
      operator: Toán tử so sánh ("regex_match", "contains", "equals"...)
      pattern: Mẫu cần khớp
    """
    field: str      # "command", "new_text", "old_text", "file_path"...
    operator: str   # "regex_match", "contains", "equals"...
    pattern: str    # Mẫu cần khớp

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Condition':
        """Tạo Condition từ dictionary."""
        return cls(
            field=data.get('field', ''),
            operator=data.get('operator', 'regex_match'),
            pattern=data.get('pattern', '')
        )


@dataclass
class Rule:
    """
    Một quy tắc hookify.
    
    Mỗi rule gồm:
    - Tên (name): Để nhận diện
    - Sự kiện (event): Khi nào kiểm tra (bash/file/stop/all)
    - Điều kiện (conditions): Điều kiện để rule khớp
    - Hành động (action): Làm gì khi khớp (warn/block)
    - Thông báo (message): Nội dung hiển thị khi khớp
    
    Ví dụ:
      Rule(name="no-rm-rf", event="bash", 
           conditions=[Condition("command", "regex_match", "rm\\s+-rf")],
           action="block", message="⚠️ Lệnh rm -rf bị cấm!")
    """
    name: str
    enabled: bool
    event: str  # "bash", "file", "stop", "all"...
    pattern: Optional[str] = None           # Mẫu đơn giản (kiểu cũ)
    conditions: List[Condition] = field(default_factory=list)
    action: str = "warn"                    # "warn" hoặc "block"
    tool_matcher: Optional[str] = None      # Ghi đè tool matching
    message: str = ""                       # Nội dung message từ markdown

    @classmethod
    def from_dict(cls, frontmatter: Dict[str, Any], message: str) -> 'Rule':
        """
        Tạo Rule từ frontmatter dict và message body.
        
        Hỗ trợ 2 kiểu cấu hình:
        1. Kiểu mới: Danh sách conditions rõ ràng
        2. Kiểu cũ (legacy): Trường pattern đơn giản
        """
        conditions = []

        # Kiểu mới: danh sách conditions rõ ràng
        if 'conditions' in frontmatter:
            cond_list = frontmatter['conditions']
            if isinstance(cond_list, list):
                conditions = [Condition.from_dict(c) for c in cond_list]

        # Kiểu cũ: trường pattern đơn giản
        simple_pattern = frontmatter.get('pattern')
        if simple_pattern and not conditions:
            # Chuyển đổi pattern đơn giản thành condition
            # Suy luận field từ event type
            event = frontmatter.get('event', 'all')
            if event == 'bash':
                field_name = 'command'
            elif event == 'file':
                field_name = 'new_text'
            else:
                field_name = 'content'

            conditions = [Condition(
                field=field_name,
                operator='regex_match',
                pattern=simple_pattern
            )]

        return cls(
            name=frontmatter.get('name', 'unnamed'),
            enabled=frontmatter.get('enabled', True),
            event=frontmatter.get('event', 'all'),
            pattern=simple_pattern,
            conditions=conditions,
            action=frontmatter.get('action', 'warn'),
            tool_matcher=frontmatter.get('tool_matcher'),
            message=message.strip()
        )


def extract_frontmatter(content: str) -> tuple[Dict[str, Any], str]:
    """
    Trích xuất YAML frontmatter và message body từ markdown.
    
    Tham số:
      content: Nội dung file markdown
      
    Trả về:
      (frontmatter_dict, message_body)
      
    Ví dụ:
      Input:  "---\\nname: test\\n---\\nHello"
      Output: ({"name": "test"}, "Hello")
    """
    if not content.startswith('---'):
        return {}, content

    # Tách theo dấu --- 
    parts = content.split('---', 2)
    if len(parts) < 3:
        return {}, content

    frontmatter_text = parts[1]
    message = parts[2].strip()

    # Parser YAML đơn giản (xử lý list item có indent)
    frontmatter = {}
    lines = frontmatter_text.split('\n')

    current_key = None
    current_list = []
    current_dict = {}
    in_list = False
    in_dict_item = False

    for line in lines:
        # Bỏ qua dòng trống và comment
        stripped = line.strip()
        if not stripped or stripped.startswith('#'):
            continue

        # Kiểm tra mức indent
        indent = len(line) - len(line.lstrip())

        # Key cấp cao nhất (không indent)
        if indent == 0 and ':' in line and not line.strip().startswith('-'):
            # Lưu list/dict trước đó nếu có
            if in_list and current_key:
                if in_dict_item and current_dict:
                    current_list.append(current_dict)
                    current_dict = {}
                frontmatter[current_key] = current_list
                in_list = False
                in_dict_item = False
                current_list = []

            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()

            if not value:
                # Giá trị rỗng → list hoặc cấu trúc lồng theo sau
                current_key = key
                in_list = True
                current_list = []
            else:
                # Cặp key-value đơn giản
                value = value.strip('"').strip("'")
                if value.lower() == 'true':
                    value = True
                elif value.lower() == 'false':
                    value = False
                frontmatter[key] = value

        # Item trong list (bắt đầu bằng -)
        elif stripped.startswith('-') and in_list:
            # Lưu dict item trước đó nếu có
            if in_dict_item and current_dict:
                current_list.append(current_dict)
                current_dict = {}

            item_text = stripped[1:].strip()

            # Kiểm tra inline dict (key: value trên cùng dòng, phân cách bằng dấu phẩy)
            if ':' in item_text and ',' in item_text:
                item_dict = {}
                for part in item_text.split(','):
                    if ':' in part:
                        k, v = part.split(':', 1)
                        item_dict[k.strip()] = v.strip().strip('"').strip("'")
                current_list.append(item_dict)
                in_dict_item = False
            elif ':' in item_text:
                # Bắt đầu dict item nhiều dòng
                in_dict_item = True
                k, v = item_text.split(':', 1)
                current_dict = {k.strip(): v.strip().strip('"').strip("'")}
            else:
                # Item list đơn giản
                current_list.append(item_text.strip('"').strip("'"))
                in_dict_item = False

        # Tiếp tục dict item (indent dưới list item)
        elif indent > 2 and in_dict_item and ':' in line:
            k, v = stripped.split(':', 1)
            current_dict[k.strip()] = v.strip().strip('"').strip("'")

    # Lưu list/dict cuối cùng nếu có
    if in_list and current_key:
        if in_dict_item and current_dict:
            current_list.append(current_dict)
        frontmatter[current_key] = current_list

    return frontmatter, message


def load_rules(event: Optional[str] = None) -> List[Rule]:
    """
    Tải tất cả rule hookify từ thư mục .claude.
    
    Tham số:
      event: Bộ lọc sự kiện tùy chọn ("bash", "file", "stop"...)
      
    Trả về:
      Danh sách đối tượng Rule đã bật (enabled) khớp với event.
    """
    rules = []

    # Tìm tất cả file hookify.*.local.md
    pattern = os.path.join('.claude', 'hookify.*.local.md')
    files = glob.glob(pattern)

    for file_path in files:
        try:
            rule = load_rule_file(file_path)
            if not rule:
                continue

            # Lọc theo event nếu được chỉ định
            if event:
                if rule.event != 'all' and rule.event != event:
                    continue

            # Chỉ bao gồm rule đã bật
            if rule.enabled:
                rules.append(rule)

        except (IOError, OSError, PermissionError) as e:
            print(f"Cảnh báo: Không đọc được {file_path}: {e}", file=sys.stderr)
            continue
        except (ValueError, KeyError, AttributeError, TypeError) as e:
            print(f"Cảnh báo: Không phân tích được {file_path}: {e}", file=sys.stderr)
            continue
        except Exception as e:
            print(f"Cảnh báo: Lỗi không mong đợi khi tải {file_path} ({type(e).__name__}): {e}", file=sys.stderr)
            continue

    return rules


def load_rule_file(file_path: str) -> Optional[Rule]:
    """
    Tải một file rule đơn lẻ.
    
    Trả về:
      Đối tượng Rule hoặc None nếu file không hợp lệ.
    """
    try:
        with open(file_path, 'r') as f:
            content = f.read()

        frontmatter, message = extract_frontmatter(content)

        if not frontmatter:
            print(f"Cảnh báo: {file_path} thiếu YAML frontmatter (phải bắt đầu bằng ---)", file=sys.stderr)
            return None

        rule = Rule.from_dict(frontmatter, message)
        return rule

    except (IOError, OSError, PermissionError) as e:
        print(f"Lỗi: Không đọc được {file_path}: {e}", file=sys.stderr)
        return None
    except (ValueError, KeyError, AttributeError, TypeError) as e:
        print(f"Lỗi: File rule không đúng định dạng {file_path}: {e}", file=sys.stderr)
        return None
    except UnicodeDecodeError as e:
        print(f"Lỗi: Encoding không hợp lệ trong {file_path}: {e}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"Lỗi: Lỗi không mong đợi khi phân tích {file_path} ({type(e).__name__}): {e}", file=sys.stderr)
        return None


# Để test
if __name__ == '__main__':
    # Test phân tích frontmatter
    test_content = """---
name: test-rule
enabled: true
event: bash
pattern: "rm -rf"
---

⚠️ Phát hiện lệnh nguy hiểm!
"""

    fm, msg = extract_frontmatter(test_content)
    print("Frontmatter:", fm)
    print("Message:", msg)

    rule = Rule.from_dict(fm, msg)
    print("Rule:", rule)
