#!/usr/bin/env python3
"""
============================================================
FILE: posttooluse.py
MỤC ĐÍCH: Hook PostToolUse - chạy SAU KHI Claude sử dụng công cụ
CÁCH HOẠT ĐỘNG:
  Giống pretooluse.py nhưng chạy SAU khi tool đã thực thi.
  Dùng để kiểm tra KẾT QUẢ của tool (ví dụ: file vừa ghi có vi phạm rule không)
  
  Khác biệt với PreToolUse:
  - PreToolUse: Chặn TRƯỚC khi tool chạy (ngăn ngừa)
  - PostToolUse: Cảnh báo SAU khi tool đã chạy (phát hiện)
============================================================
"""

import os
import sys
import json

# QUAN TRỌNG: Thêm thư mục gốc plugin vào Python path
PLUGIN_ROOT = os.environ.get('CLAUDE_PLUGIN_ROOT')
if PLUGIN_ROOT:
    parent_dir = os.path.dirname(PLUGIN_ROOT)
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)
    if PLUGIN_ROOT not in sys.path:
        sys.path.insert(0, PLUGIN_ROOT)

try:
    from hookify.core.config_loader import load_rules
    from hookify.core.rule_engine import RuleEngine
except ImportError as e:
    error_msg = {"systemMessage": f"Lỗi import Hookify: {e}"}
    print(json.dumps(error_msg), file=sys.stdout)
    sys.exit(0)


def main():
    """Điểm vào chính cho hook PostToolUse."""
    try:
        # Đọc input từ stdin
        input_data = json.load(sys.stdin)

        # Xác định loại sự kiện dựa trên tool
        tool_name = input_data.get('tool_name', '')
        event = None
        if tool_name == 'Bash':
            event = 'bash'
        elif tool_name in ['Edit', 'Write', 'MultiEdit']:
            event = 'file'

        # Tải rule
        rules = load_rules(event=event)

        # Đánh giá rule
        engine = RuleEngine()
        result = engine.evaluate_rules(rules, input_data)

        # Luôn xuất JSON
        print(json.dumps(result), file=sys.stdout)

    except Exception as e:
        error_output = {
            "systemMessage": f"Lỗi Hookify: {str(e)}"
        }
        print(json.dumps(error_output), file=sys.stdout)

    finally:
        # LUÔN exit 0
        sys.exit(0)


if __name__ == '__main__':
    main()
