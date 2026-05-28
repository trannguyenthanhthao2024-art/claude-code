---
description: "Hủy vòng lặp Ralph Wiggum đang hoạt động"
allowed-tools: ["Bash(test -f .claude/ralph-loop.local.md:*)", "Bash(rm .claude/ralph-loop.local.md)", "Read(.claude/ralph-loop.local.md)"]
hide-from-slash-command-tool: "true"
---

<!--
  GIẢI THÍCH CHO NGƯỜI MỚI:
  
  Lệnh /cancel-ralph dùng để DỪNG vòng lặp Ralph đang chạy.
  
  Cách hoạt động:
  1. Kiểm tra file trạng thái có tồn tại không
  2. Nếu không → báo "Không có vòng lặp nào đang chạy"
  3. Nếu có → đọc số lần lặp hiện tại → xóa file → báo đã hủy
  
  File trạng thái: .claude/ralph-loop.local.md
  - Chứa thông tin về vòng lặp (số lần lặp, prompt, cài đặt)
  - Khi file này bị xóa, Stop hook sẽ không chặn thoát nữa
-->

# Hủy Ralph

Để hủy vòng lặp Ralph:

1. Kiểm tra xem `.claude/ralph-loop.local.md` có tồn tại không bằng Bash: `test -f .claude/ralph-loop.local.md && echo "EXISTS" || echo "NOT_FOUND"`

2. **Nếu NOT_FOUND**: Nói "Không tìm thấy vòng lặp Ralph đang hoạt động."

3. **Nếu EXISTS**:
   - Đọc `.claude/ralph-loop.local.md` để lấy số lần lặp hiện tại từ trường `iteration:`
   - Xóa file bằng Bash: `rm .claude/ralph-loop.local.md`
   - Báo cáo: "Đã hủy vòng lặp Ralph (đang ở lần lặp N)" với N là giá trị iteration
