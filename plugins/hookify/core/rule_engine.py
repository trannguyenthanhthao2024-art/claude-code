#!/usr/bin/env python3
"""
============================================================
FILE: rule_engine.py
MỤC ĐÍCH: Bộ máy đánh giá quy tắc (Rule Engine) cho plugin hookify
CÁCH HOẠT ĐỘNG:
  1. Nhận danh sách Rule + dữ liệu input từ hook
  2. Với mỗi rule, kiểm tra TẤT CẢ điều kiện có khớp không
  3. Nếu khớp → phân loại thành "block" hoặc "warn"
  4. Trả về JSON response phù hợp

LUỒNG XỬ LÝ:
  evaluate_rules(rules, input_data)
    → _rule_matches(rule, input_data)      # Rule này có khớp không?
      → _matches_tool(matcher, tool_name)  # Tool có đúng loại không?
      → _check_condition(condition, ...)   # Điều kiện có đúng không?
        → _extract_field(field, ...)       # Lấy giá trị cần kiểm tra
        → _regex_match(pattern, text)      # So khớp regex

THUẬT NGỮ:
  - Rule Engine: Bộ máy quy tắc - hệ thống đánh giá điều kiện
  - LRU Cache: Least Recently Used Cache - bộ nhớ đệm loại bỏ item ít dùng nhất
  - Regex: Regular Expression - biểu thức chính quy để tìm mẫu text
  - Tool Input: Dữ liệu đầu vào của công cụ Claude đang dùng
============================================================
"""

import re
import sys
from functools import lru_cache
from typing import List, Dict, Any, Optional

# Import từ module local
from hookify.core.config_loader import Rule, Condition


# Cache regex đã biên dịch (tối đa 128 pattern)
# LRU Cache giúp không phải biên dịch lại regex mỗi lần dùng
@lru_cache(maxsize=128)
def compile_regex(pattern: str) -> re.Pattern:
    """
    Biên dịch pattern regex với caching.
    
    Tham số:
      pattern: Chuỗi pattern regex
      
    Trả về:
      Pattern regex đã biên dịch (nhanh hơn khi dùng lại)
    """
    return re.compile(pattern, re.IGNORECASE)


class RuleEngine:
    """
    Bộ máy đánh giá quy tắc - kiểm tra rule với dữ liệu hook input.
    
    Lớp này là TRÁI TIM của plugin hookify:
    - Nhận danh sách rule đã tải
    - Nhận dữ liệu từ hook (tool nào đang dùng, input gì)
    - Kiểm tra từng rule xem có khớp không
    - Trả về kết quả (cho phép / cảnh báo / chặn)
    """

    def __init__(self):
        """Khởi tạo rule engine."""
        pass

    def evaluate_rules(self, rules: List[Rule], input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Đánh giá tất cả rule và trả về kết quả tổng hợp.
        
        Kiểm tra tất cả rule và tích lũy kết quả khớp.
        Rule "block" được ưu tiên hơn rule "warn".
        Tất cả message của rule khớp được gộp lại.
        
        Tham số:
          rules: Danh sách đối tượng Rule cần đánh giá
          input_data: JSON input từ hook (tool_name, tool_input...)
          
        Trả về:
          Dict response với systemMessage, hookSpecificOutput...
          Dict rỗng {} nếu không có rule nào khớp.
        """
        hook_event = input_data.get('hook_event_name', '')
        blocking_rules = []   # Rule chặn (action = "block")
        warning_rules = []    # Rule cảnh báo (action = "warn")

        for rule in rules:
            if self._rule_matches(rule, input_data):
                if rule.action == 'block':
                    blocking_rules.append(rule)
                else:
                    warning_rules.append(rule)

        # Nếu có rule chặn → CHẶN thao tác
        if blocking_rules:
            messages = [f"**[{r.name}]**\n{r.message}" for r in blocking_rules]
            combined_message = "\n\n".join(messages)

            # Dùng format chặn phù hợp theo loại sự kiện
            if hook_event == 'Stop':
                return {
                    "decision": "block",
                    "reason": combined_message,
                    "systemMessage": combined_message
                }
            elif hook_event in ['PreToolUse', 'PostToolUse']:
                return {
                    "hookSpecificOutput": {
                        "hookEventName": hook_event,
                        "permissionDecision": "deny"
                    },
                    "systemMessage": combined_message
                }
            else:
                return {
                    "systemMessage": combined_message
                }

        # Nếu chỉ có cảnh báo → hiển thị nhưng vẫn cho phép
        if warning_rules:
            messages = [f"**[{r.name}]**\n{r.message}" for r in warning_rules]
            return {
                "systemMessage": "\n\n".join(messages)
            }

        # Không có rule khớp → cho phép thao tác
        return {}

    def _rule_matches(self, rule: Rule, input_data: Dict[str, Any]) -> bool:
        """
        Kiểm tra xem rule có khớp với input data không.
        
        Tham số:
          rule: Rule cần đánh giá
          input_data: Dữ liệu input từ hook
          
        Trả về:
          True nếu rule khớp, False nếu không
        """
        # Trích xuất thông tin tool
        tool_name = input_data.get('tool_name', '')
        tool_input = input_data.get('tool_input', {})

        # Kiểm tra tool matcher nếu được chỉ định
        if rule.tool_matcher:
            if not self._matches_tool(rule.tool_matcher, tool_name):
                return False

        # Nếu không có điều kiện → không khớp
        # (Rule phải có ít nhất 1 điều kiện mới hợp lệ)
        if not rule.conditions:
            return False

        # TẤT CẢ điều kiện phải khớp (logic AND)
        for condition in rule.conditions:
            if not self._check_condition(condition, tool_name, tool_input, input_data):
                return False

        return True

    def _matches_tool(self, matcher: str, tool_name: str) -> bool:
        """
        Kiểm tra tool_name có khớp với matcher pattern không.
        
        Tham số:
          matcher: Pattern như "Bash", "Edit|Write", "*"
          tool_name: Tên tool thực tế
          
        Trả về:
          True nếu khớp
        """
        if matcher == '*':
            return True  # Khớp tất cả tool

        # Tách theo | cho logic OR
        patterns = matcher.split('|')
        return tool_name in patterns

    def _check_condition(self, condition: Condition, tool_name: str,
                        tool_input: Dict[str, Any], input_data: Dict[str, Any] = None) -> bool:
        """
        Kiểm tra một điều kiện đơn lẻ có khớp không.
        
        Tham số:
          condition: Điều kiện cần kiểm tra
          tool_name: Tool đang được sử dụng
          tool_input: Dict input của tool
          input_data: Dữ liệu hook đầy đủ
          
        Trả về:
          True nếu điều kiện khớp
        """
        # Trích xuất giá trị field cần kiểm tra
        field_value = self._extract_field(condition.field, tool_name, tool_input, input_data)
        if field_value is None:
            return False

        # Áp dụng toán tử so sánh
        operator = condition.operator
        pattern = condition.pattern

        if operator == 'regex_match':
            return self._regex_match(pattern, field_value)
        elif operator == 'contains':
            return pattern in field_value
        elif operator == 'equals':
            return pattern == field_value
        elif operator == 'not_contains':
            return pattern not in field_value
        elif operator == 'starts_with':
            return field_value.startswith(pattern)
        elif operator == 'ends_with':
            return field_value.endswith(pattern)
        else:
            # Toán tử không xác định
            return False

    def _extract_field(self, field: str, tool_name: str,
                      tool_input: Dict[str, Any], input_data: Dict[str, Any] = None) -> Optional[str]:
        """
        Trích xuất giá trị field từ tool input hoặc hook input data.
        
        Tham số:
          field: Tên field ("command", "new_text", "file_path", "reason"...)
          tool_name: Tool đang dùng (có thể rỗng cho sự kiện Stop)
          tool_input: Dict input của tool
          input_data: Hook input đầy đủ
          
        Trả về:
          Giá trị field dạng string, hoặc None nếu không tìm thấy
        """
        # Trường trực tiếp trong tool_input
        if field in tool_input:
            value = tool_input[field]
            if isinstance(value, str):
                return value
            return str(value)

        # Cho sự kiện Stop và sự kiện không phải tool, kiểm tra input_data
        if input_data:
            if field == 'reason':
                return input_data.get('reason', '')
            elif field == 'transcript':
                # Đọc file transcript nếu có đường dẫn
                transcript_path = input_data.get('transcript_path')
                if transcript_path:
                    try:
                        with open(transcript_path, 'r') as f:
                            return f.read()
                    except FileNotFoundError:
                        print(f"Cảnh báo: Không tìm thấy file transcript: {transcript_path}", file=sys.stderr)
                        return ''
                    except PermissionError:
                        print(f"Cảnh báo: Không có quyền đọc transcript: {transcript_path}", file=sys.stderr)
                        return ''
                    except (IOError, OSError) as e:
                        print(f"Cảnh báo: Lỗi đọc transcript {transcript_path}: {e}", file=sys.stderr)
                        return ''
                    except UnicodeDecodeError as e:
                        print(f"Cảnh báo: Lỗi encoding trong transcript {transcript_path}: {e}", file=sys.stderr)
                        return ''
            elif field == 'user_prompt':
                # Cho sự kiện UserPromptSubmit
                return input_data.get('user_prompt', '')

        # Xử lý trường hợp đặc biệt theo loại tool
        if tool_name == 'Bash':
            if field == 'command':
                return tool_input.get('command', '')

        elif tool_name in ['Write', 'Edit']:
            if field == 'content':
                return tool_input.get('content') or tool_input.get('new_string', '')
            elif field == 'new_text' or field == 'new_string':
                return tool_input.get('new_string', '')
            elif field == 'old_text' or field == 'old_string':
                return tool_input.get('old_string', '')
            elif field == 'file_path':
                return tool_input.get('file_path', '')

        elif tool_name == 'MultiEdit':
            if field == 'file_path':
                return tool_input.get('file_path', '')
            elif field in ['new_text', 'content']:
                # Ghép tất cả edit lại
                edits = tool_input.get('edits', [])
                return ' '.join(e.get('new_string', '') for e in edits)

        return None

    def _regex_match(self, pattern: str, text: str) -> bool:
        """
        Kiểm tra pattern có khớp text bằng regex không.
        
        Tham số:
          pattern: Pattern regex
          text: Text cần kiểm tra
          
        Trả về:
          True nếu pattern khớp
        """
        try:
            # Dùng regex đã biên dịch từ cache (LRU cache tối đa 128 pattern)
            regex = compile_regex(pattern)
            return bool(regex.search(text))

        except re.error as e:
            print(f"Pattern regex không hợp lệ '{pattern}': {e}", file=sys.stderr)
            return False


# Để test
if __name__ == '__main__':
    from hookify.core.config_loader import Condition, Rule

    # Test đánh giá rule
    rule = Rule(
        name="test-rm",
        enabled=True,
        event="bash",
        conditions=[
            Condition(field="command", operator="regex_match", pattern=r"rm\s+-rf")
        ],
        message="Lệnh rm nguy hiểm!"
    )

    engine = RuleEngine()

    # Test input khớp
    test_input = {
        "tool_name": "Bash",
        "tool_input": {
            "command": "rm -rf /tmp/test"
        }
    }

    result = engine.evaluate_rules([rule], test_input)
    print("Kết quả khớp:", result)

    # Test input không khớp
    test_input2 = {
        "tool_name": "Bash",
        "tool_input": {
            "command": "ls -la"
        }
    }

    result2 = engine.evaluate_rules([rule], test_input2)
    print("Kết quả không khớp:", result2)
