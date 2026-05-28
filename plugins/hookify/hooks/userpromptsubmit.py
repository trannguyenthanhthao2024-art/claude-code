#!/usr/bin/env python3
"""
============================================================
FILE: userpromptsubmit.py
MỤC ĐÍCH: Hook UserPromptSubmit - chạy khi người dùng GỬI prompt
CÁCH HOẠT ĐỘNG:
  1. Người dùng gõ tin nhắn và nhấn Enter
  2. TRƯỚC KHI Claude xử lý, hook này chạy
  3. Kiểm tra nội dung prompt có vi phạm rule không
  4. Có thể thêm cảnh báo hoặc hướng dẫn bổ sung

VÍ DỤ SỬ DỤNG:
  Rule "warn-production": Cảnh báo khi prompt chứa từ "production"
  → Người dùng gõ "deploy to production"
  → Hook phát hiện → thêm cảnh báo "Cẩn thận! Đang thao tác production"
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
    """Điểm vào chính cho hook UserPromptSubmit."""
    try:
        # Đọc input từ stdin
        input_data = json.load(sys.stdin)

        # Tải các rule loại "prompt"
        rules = load_rules(event='prompt')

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
