#!/usr/bin/env python3
"""
============================================================
FILE: stop.py
MỤC ĐÍCH: Hook Stop - chạy khi Claude muốn DỪNG/THOÁT phiên
CÁCH HOẠT ĐỘNG:
  1. Claude Code gọi script này khi agent muốn dừng
  2. Script đọc các rule loại "stop" từ file cấu hình
  3. Đánh giá xem có nên chặn việc dừng không
  4. Trả về:
     - {} = cho phép dừng bình thường
     - {"decision": "block", ...} = CHẶN dừng, tiếp tục làm việc

VÍ DỤ SỬ DỤNG:
  Rule "require-tests-stop": Chặn Claude dừng nếu chưa viết test
  → Claude cố dừng → hook kiểm tra → thấy chưa có test → chặn dừng
  → Claude phải viết test trước khi được phép dừng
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
    """Điểm vào chính cho hook Stop."""
    try:
        # Đọc input từ stdin
        input_data = json.load(sys.stdin)

        # Tải các rule loại "stop"
        rules = load_rules(event='stop')

        # Đánh giá rule
        engine = RuleEngine()
        result = engine.evaluate_rules(rules, input_data)

        # Luôn xuất JSON
        print(json.dumps(result), file=sys.stdout)

    except Exception as e:
        # Khi có lỗi → cho phép dừng bình thường
        error_output = {
            "systemMessage": f"Lỗi Hookify: {str(e)}"
        }
        print(json.dumps(error_output), file=sys.stdout)

    finally:
        # LUÔN exit 0
        sys.exit(0)


if __name__ == '__main__':
    main()
