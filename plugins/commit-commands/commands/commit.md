---
allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*)
description: Tạo một git commit
---

<!--
  GIẢI THÍCH CHO NGƯỜI MỚI:
  
  File này là một "command definition" - định nghĩa lệnh slash /commit
  
  Phần "---" ở trên gọi là "frontmatter" (metadata):
  - allowed-tools: Các công cụ (lệnh bash) mà Claude được phép sử dụng
    + git add: Thêm file vào staging area
    + git status: Xem trạng thái hiện tại
    + git commit: Tạo commit
  - description: Mô tả ngắn về lệnh
  
  Phần "!`lệnh`" là cú pháp đặc biệt:
  - Khi Claude đọc file này, nó sẽ CHẠY lệnh trong backtick
  - Kết quả được dùng làm ngữ cảnh (context) cho Claude
  
  Ví dụ: !`git status` → Claude chạy "git status" và đọc kết quả
-->

## Ngữ cảnh (Context)

- Trạng thái Git hiện tại: !`git status`
- Diff hiện tại (thay đổi staged và unstaged): !`git diff HEAD`
- Nhánh hiện tại: !`git branch --show-current`
- Các commit gần đây: !`git log --oneline -10`

## Nhiệm vụ của bạn

Dựa trên các thay đổi ở trên, tạo một git commit duy nhất.

Bạn có khả năng gọi nhiều công cụ trong một phản hồi. Stage và tạo commit sử dụng một message duy nhất. Không sử dụng công cụ khác hoặc làm bất cứ điều gì khác. Không gửi bất kỳ văn bản hoặc tin nhắn nào ngoài các tool call này.
