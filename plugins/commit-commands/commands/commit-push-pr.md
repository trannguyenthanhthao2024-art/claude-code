---
allowed-tools: Bash(git checkout --branch:*), Bash(git add:*), Bash(git status:*), Bash(git push:*), Bash(git commit:*), Bash(gh pr create:*)
description: Commit, push, và mở một Pull Request
---

<!--
  GIẢI THÍCH CHO NGƯỜI MỚI:
  
  Lệnh này thực hiện QUY TRÌNH HOÀN CHỈNH từ code → PR:
  1. Tạo nhánh mới (nếu đang ở main - vì không nên commit trực tiếp vào main)
  2. Commit thay đổi
  3. Push lên GitHub
  4. Tạo Pull Request
  
  allowed-tools liệt kê TẤT CẢ lệnh Git/GitHub mà Claude được phép dùng:
  - git checkout --branch: Tạo nhánh mới
  - git add: Stage file
  - git status: Xem trạng thái
  - git push: Đẩy code lên server
  - git commit: Lưu commit
  - gh pr create: Tạo Pull Request (cần GitHub CLI)
-->

## Ngữ cảnh (Context)

- Trạng thái Git hiện tại: !`git status`
- Diff hiện tại (thay đổi staged và unstaged): !`git diff HEAD`
- Nhánh hiện tại: !`git branch --show-current`

## Nhiệm vụ của bạn

Dựa trên các thay đổi ở trên:

1. Tạo nhánh mới nếu đang ở main
2. Tạo một commit duy nhất với message phù hợp
3. Push nhánh lên origin
4. Tạo pull request bằng `gh pr create`
5. Bạn có khả năng gọi nhiều công cụ trong một phản hồi. Bạn PHẢI thực hiện tất cả các bước trên trong một tin nhắn duy nhất. Không sử dụng công cụ khác hoặc làm bất cứ điều gì khác. Không gửi bất kỳ văn bản hoặc tin nhắn nào ngoài các tool call này.
