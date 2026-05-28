#!/usr/bin/env python3
"""
============================================================
FILE: bash_command_validator_example.py
MỤC ĐÍCH: Ví dụ hook kiểm tra lệnh bash trước khi thực thi
CÁCH HOẠT ĐỘNG:
  1. Claude Code gọi script này TRƯỚC KHI chạy lệnh bash
  2. Script đọc lệnh từ stdin (JSON)
  3. Kiểm tra lệnh có vi phạm quy tắc không
  4. Nếu vi phạm → exit(2) = CHẶN lệnh + hiển thị lý do cho Claude
  5. Nếu OK → exit(0) = cho phép chạy

VÍ DỤ:
  Claude muốn chạy "grep pattern file.txt"
  → Script phát hiện dùng grep thay vì rg
  → exit(2) + thông báo "Dùng rg thay vì grep"
  → Claude sẽ sửa lại thành "rg pattern file.txt"

EXIT CODE:
  0 = Cho phép lệnh chạy
  1 = Lỗi script (hiển thị stderr cho người dùng, KHÔNG cho Claude)
  2 = CHẶN lệnh (hiển thị stderr cho Claude để nó sửa)

CẤU HÌNH HOOK (đặt trong .claude/settings.json hoặc hooks.json):
============================================================

Claude Code Hook: Bash Command Validator
=========================================
This hook runs as a PreToolUse hook for the Bash tool.
It validates bash commands against a set of rules before execution.
In this case it changes grep calls to using rg.

Read more about hooks here: https://docs.anthropic.com/en/docs/claude-code/hooks

Make sure to change your path to your actual script.

{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3 /path/to/claude-code/examples/hooks/bash_command_validator_example.py"
          }
        ]
      }
    ]
  }
}

"""

import json
import re
import sys

# Định nghĩa quy tắc kiểm tra: danh sách (regex pattern, thông báo)
# Mỗi quy tắc: nếu lệnh khớp regex → hiển thị thông báo và chặn
_VALIDATION_RULES = [
    (
        r"^grep\b(?!.*\|)",
        # Quy tắc 1: Dùng rg (ripgrep) thay vì grep vì nhanh hơn
        "Use 'rg' (ripgrep) instead of 'grep' for better performance and features",
    ),
    (
        r"^find\s+\S+\s+-name\b",
        # Quy tắc 2: Dùng rg --files thay vì find -name vì nhanh hơn
        "Use 'rg --files | rg pattern' or 'rg --files -g pattern' instead of 'find -name' for better performance",
    ),
]


def _validate_command(command: str) -> list[str]:
    """
    Kiểm tra lệnh bash có vi phạm quy tắc nào không.
    
    Tham số:
      command: Lệnh bash cần kiểm tra
      
    Trả về:
      Danh sách thông báo vi phạm (rỗng = OK)
    """
    issues = []
    for pattern, message in _VALIDATION_RULES:
        if re.search(pattern, command):
            issues.append(message)
    return issues


def main():
    """Điểm vào chính."""
    try:
        # Đọc input JSON từ stdin (Claude Code gửi thông tin tool)
        input_data = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        # Exit code 1: Hiển thị lỗi cho người dùng, KHÔNG cho Claude thấy
        sys.exit(1)

    # Chỉ xử lý tool Bash (bỏ qua các tool khác)
    tool_name = input_data.get("tool_name", "")
    if tool_name != "Bash":
        sys.exit(0)

    # Lấy lệnh bash từ input
    tool_input = input_data.get("tool_input", {})
    command = tool_input.get("command", "")

    if not command:
        sys.exit(0)

    # Kiểm tra quy tắc
    issues = _validate_command(command)
    if issues:
        for message in issues:
            print(f"• {message}", file=sys.stderr)
        # Exit code 2: CHẶN lệnh + hiển thị lý do cho Claude
        # Claude sẽ đọc thông báo và sửa lệnh
        sys.exit(2)


if __name__ == "__main__":
    main()
