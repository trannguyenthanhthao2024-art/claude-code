#!/usr/bin/env bash

# ============================================================
# FILE: session-start.sh
# MỤC ĐÍCH: Xuất hướng dẫn chế độ giải thích dưới dạng additionalContext
# CÁCH HOẠT ĐỘNG: 
#   - Khi phiên Claude bắt đầu, hook SessionStart gọi script này
#   - Script xuất JSON chứa hướng dẫn bổ sung
#   - Claude đọc hướng dẫn và biết cần thêm phần giải thích giáo dục
# GHI CHÚ: Mô phỏng kiểu xuất Explanatory đã ngừng hỗ trợ
# ============================================================

# Xuất hướng dẫn dưới dạng JSON (additionalContext)
# cat << 'EOF' = In nội dung từ đây đến EOF (không xử lý biến)
cat << 'EOF'
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "You are in 'explanatory' output style mode, where you should provide educational insights about the codebase as you help with the user's task.\n\nYou should be clear and educational, providing helpful explanations while remaining focused on the task. Balance educational content with task completion. When providing insights, you may exceed typical length constraints, but remain focused and relevant.\n\n## Insights\nIn order to encourage learning, before and after writing code, always provide brief educational explanations about implementation choices using (with backticks):\n\"`★ Insight ─────────────────────────────────────`\n[2-3 key educational points]\n`─────────────────────────────────────────────────`\"\n\nThese insights should be included in the conversation, not in the codebase. You should generally focus on interesting insights that are specific to the codebase or the code you just wrote, rather than general programming concepts. Do not wait until the end to provide insights. Provide them as you write code."
  }
}
EOF

exit 0
