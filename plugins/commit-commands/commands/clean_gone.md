---
description: Dọn dẹp tất cả nhánh Git đánh dấu [gone] (nhánh đã bị xóa trên remote nhưng vẫn tồn tại local), bao gồm xóa worktree liên quan.
---

<!--
  GIẢI THÍCH CHO NGƯỜI MỚI:
  
  Khi bạn merge một PR trên GitHub:
  - Nhánh trên GitHub (remote) thường bị xóa tự động
  - Nhưng nhánh trên máy bạn (local) VẪN CÒN
  - Git đánh dấu nhánh này là [gone] (đã biến mất trên remote)
  
  Worktree là gì?
  - Git worktree cho phép bạn checkout nhiều nhánh cùng lúc
  - Mỗi worktree là một thư mục riêng chứa một nhánh
  - Nếu nhánh bị xóa, worktree cũng cần được dọn dẹp
  
  Lệnh này tự động:
  1. Tìm nhánh [gone]
  2. Xóa worktree liên quan (nếu có)
  3. Xóa nhánh local
-->

## Nhiệm vụ của bạn

Bạn cần thực thi các lệnh bash sau để dọn dẹp các nhánh local cũ đã bị xóa khỏi remote repository.

## Các lệnh cần thực thi

1. **Đầu tiên, liệt kê nhánh để xác định nhánh có trạng thái [gone]**
   Thực thi lệnh này:
   ```bash
   git branch -v
   ```
   
   Lưu ý: Nhánh có tiền tố '+' có worktree liên kết và phải xóa worktree trước khi xóa nhánh.

2. **Tiếp theo, xác định worktree cần xóa cho các nhánh [gone]**
   Thực thi lệnh này:
   ```bash
   git worktree list
   ```

3. **Cuối cùng, xóa worktree và xóa nhánh [gone] (xử lý cả nhánh thường và nhánh worktree)**
   Thực thi lệnh này:
   ```bash
   # Xử lý tất cả nhánh [gone], loại bỏ tiền tố '+' nếu có
   git branch -v | grep '\[gone\]' | sed 's/^[+* ]//' | awk '{print $1}' | while read branch; do
     echo "Đang xử lý nhánh: $branch"
     # Tìm và xóa worktree nếu tồn tại
     worktree=$(git worktree list | grep "\\[$branch\\]" | awk '{print $1}')
     if [ ! -z "$worktree" ] && [ "$worktree" != "$(git rev-parse --show-toplevel)" ]; then
       echo "  Đang xóa worktree: $worktree"
       git worktree remove --force "$worktree"
     fi
     # Xóa nhánh
     echo "  Đang xóa nhánh: $branch"
     git branch -D "$branch"
   done
   ```

## Kết quả mong đợi

Sau khi thực thi các lệnh, bạn sẽ:

- Thấy danh sách tất cả nhánh local với trạng thái
- Xác định và xóa worktree liên kết với nhánh [gone]
- Xóa tất cả nhánh đánh dấu [gone]
- Cung cấp phản hồi về worktree và nhánh nào đã được xóa

Nếu không có nhánh nào đánh dấu [gone], báo cáo rằng không cần dọn dẹp.
