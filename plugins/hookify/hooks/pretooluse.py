#!/usr/bin/env python3
"""
============================================================
FILE: pretooluse.py
MỤC ĐÍCH: Hook PreToolUse - chạy TRƯỚC KHI Claude sử dụng bất kỳ công cụ nào
CÁCH HOẠT ĐỘNG:
  1. Claude Code gọi script này trước mỗi tool call
  2. Script đọc input JSON từ stdin (chứa tool_name, tool_input)
  3. Tải các rule từ file .claude/hookify.*.local.md
  4. Đánh giá rule xem có vi phạm không
  5. Trả về JSON:
     - Rỗng {} = cho phép tiếp tục
     - Có systemMessage = cảnh báo nhưng vẫn cho phép
     - Có permissionDecision: "deny" = CHẶN tool call

VÍ DỤ:
  Nếu có rule "cấm rm -rf" và Claude cố chạy "rm -rf /":
  → Script phát hiện vi phạm → trả về deny → Claude bị chặn

LƯU Ý QUAN TRỌNG:
  - LUÔN exit 0 (không bao giờ crash) để không chặn Claude vì lỗi hook
  - Nếu có lỗi bất kỳ → cho phép tiếp tục + log lỗi
============================================================
"""

import os
import sys
import json

# QUAN TRỌNG: Thêm thư mục gốc plugin vào Python path để import được
# Cần thêm thư mục CHA của plugin để Python tìm thấy package "hookify"
PLUGIN_ROOT = os.environ.get('CLAUDE_PLUGIN_ROOT')
if PLUGIN_ROOT:
    # Thêm thư mục cha (để import hookify.core.xxx hoạt động)
    parent_dir = os.path.dirname(PLUGIN_ROOT)
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)

    # Thêm PLUGIN_ROOT cho các script khác
    if PLUGIN_ROOT not in sys.path:
        sys.path.insert(0, PLUGIN_ROOT)

try:
    from hookify.core.config_loader import load_rules
    from hookify.core.rule_engine import RuleEngine
except ImportError as e:
    # Nếu import thất bại → cho phép tiếp tục, log lỗi
    error_msg = {"systemMessage": f"Lỗi import Hookify: {e}"}
    print(json.dumps(error_msg), file=sys.stdout)
    sys.exit(0)


def main():
    """Điểm vào chính cho hook PreToolUse."""
    try:
        # Đọc input JSON từ stdin (Claude Code gửi thông tin tool sắp dùng)
        input_data = json.load(sys.stdin)

        # Xác định loại sự kiện để lọc rule phù hợp
        # PreToolUse: dùng tool_name để phân biệt "bash" vs "file"
        tool_name = input_data.get('tool_name', '')

        event = None
        if tool_name == 'Bash':
            event = 'bash'  # Lệnh shell
        elif tool_name in ['Edit', 'Write', 'MultiEdit']:
            event = 'file'  # Chỉnh sửa file

        # Tải các rule từ file cấu hình
        rules = load_rules(event=event)

        # Đánh giá rule
        engine = RuleEngine()
        result = engine.evaluate_rules(rules, input_data)

        # Luôn xuất JSON (kể cả rỗng = cho phép)
        print(json.dumps(result), file=sys.stdout)

    except Exception as e:
        # Khi có lỗi BẤT KỲ → cho phép tiếp tục, log lỗi
        error_output = {
            "systemMessage": f"Lỗi Hookify: {str(e)}"
        }
        print(json.dumps(error_output), file=sys.stdout)

    finally:
        # LUÔN exit 0 - không bao giờ chặn thao tác vì lỗi hook
        sys.exit(0)


if __name__ == '__main__':
    main()
