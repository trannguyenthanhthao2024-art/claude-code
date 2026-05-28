---
description: "Bắt đầu vòng lặp Ralph Wiggum trong phiên hiện tại"
argument-hint: "PROMPT [--max-iterations N] [--completion-promise TEXT]"
allowed-tools: ["Bash(${CLAUDE_PLUGIN_ROOT}/scripts/setup-ralph-loop.sh:*)"]
hide-from-slash-command-tool: "true"
---

<!--
  GIẢI THÍCH CHO NGƯỜI MỚI:
  
  File này định nghĩa lệnh /ralph-loop
  
  Frontmatter:
  - description: Mô tả lệnh
  - argument-hint: Gợi ý cách dùng (PROMPT là bắt buộc, [] là tùy chọn)
  - allowed-tools: Chỉ cho phép chạy script setup-ralph-loop.sh
  - hide-from-slash-command-tool: Ẩn khỏi danh sách lệnh slash
  
  Khi người dùng gõ /ralph-loop "Tạo API" --max-iterations 20:
  1. Claude đọc file này
  2. Chạy script setup-ralph-loop.sh với tham số người dùng cung cấp
  3. Script tạo file trạng thái .claude/ralph-loop.local.md
  4. Từ đó Stop hook sẽ chặn Claude thoát và lặp lại prompt
-->

# Lệnh Ralph Loop

Thực thi script thiết lập để khởi tạo vòng lặp Ralph:

```!
"${CLAUDE_PLUGIN_ROOT}/scripts/setup-ralph-loop.sh" $ARGUMENTS
```

Hãy làm việc trên tác vụ. Khi bạn cố thoát, vòng lặp Ralph sẽ đưa CÙNG PROMPT lại cho bạn cho lần lặp tiếp theo. Bạn sẽ thấy công việc trước đó trong file và lịch sử Git, cho phép bạn lặp và cải thiện.

QUY TẮC QUAN TRỌNG: Nếu completion promise được đặt, bạn CHỈ được xuất nó khi câu phát biểu hoàn toàn và rõ ràng là ĐÚNG. Không xuất lời hứa sai để thoát vòng lặp, ngay cả khi bạn nghĩ mình bị kẹt hoặc nên thoát vì lý do khác. Vòng lặp được thiết kế để tiếp tục cho đến khi hoàn thành thực sự.
