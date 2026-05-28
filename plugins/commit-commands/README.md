# Plugin Commit Commands (Lệnh Git tự động)

<!--
  THUẬT NGỮ:
  - Git: Hệ thống quản lý phiên bản mã nguồn (version control)
  - Commit: Lưu một bản chụp (snapshot) các thay đổi vào lịch sử Git
  - Push: Đẩy commit từ máy local lên server (remote)
  - Pull Request (PR): Yêu cầu hợp nhất code từ nhánh này sang nhánh khác
  - Branch: Nhánh - bản sao song song của code để phát triển tính năng riêng
  - Staged: Các file đã được đánh dấu sẵn sàng để commit
  - Unstaged: Các file đã thay đổi nhưng chưa được đánh dấu để commit
-->

Đơn giản hóa quy trình Git với các lệnh nhanh để commit, push, và tạo pull request.

## Tổng quan

Plugin Commit Commands tự động hóa các thao tác Git phổ biến, giảm việc chuyển đổi ngữ cảnh và thực thi lệnh thủ công. Thay vì chạy nhiều lệnh Git riêng lẻ, bạn chỉ cần dùng một lệnh slash duy nhất để xử lý toàn bộ quy trình.

<!--
  VÍ DỤ SO SÁNH:
  
  Cách thủ công (phải gõ nhiều lệnh):
    git add .
    git commit -m "fix login bug"
    git push origin feature-branch
    gh pr create --title "Fix login" --body "..."
  
  Với plugin này (chỉ 1 lệnh):
    /commit-push-pr
    → Claude tự động làm tất cả các bước trên!
-->

## Các lệnh

### `/commit`

Tạo một git commit với message được tự động sinh dựa trên các thay đổi staged và unstaged.

**Cách hoạt động:**

<!--
  GIẢI THÍCH TỪNG BƯỚC:
  1. Xem trạng thái Git hiện tại (file nào đã thay đổi?)
  2. Xem nội dung thay đổi (thay đổi cụ thể gì?)
  3. Đọc các commit gần đây (để bắt chước phong cách viết message)
  4. Viết commit message phù hợp
  5. Stage các file liên quan (đánh dấu file cần commit)
  6. Tạo commit (lưu vào lịch sử)
-->

1. Phân tích trạng thái Git hiện tại
2. Xem xét cả thay đổi staged và unstaged
3. Kiểm tra các commit message gần đây để bắt chước phong cách của repo
4. Soạn commit message phù hợp
5. Stage các file liên quan
6. Tạo commit

**Cách dùng:**
```bash
/commit
```

**Ví dụ quy trình:**
```bash
# Thay đổi code của bạn
# Sau đó chỉ cần chạy:
/commit

# Claude sẽ:
# - Xem xét các thay đổi của bạn
# - Stage các file
# - Tạo commit với message phù hợp
# - Hiển thị trạng thái commit
```

**Tính năng:**
- Tự động soạn commit message phù hợp phong cách repo
- Tuân theo quy ước conventional commit
- Tránh commit file chứa bí mật (.env, credentials.json)
- Ghi nhận Claude Code trong commit message

### `/commit-push-pr`

Lệnh quy trình hoàn chỉnh: commit, push, và tạo pull request trong một bước.

**Cách hoạt động:**

<!--
  GIẢI THÍCH:
  Lệnh này làm TẤT CẢ mọi thứ cần thiết để tạo một PR:
  - Nếu bạn đang ở nhánh main → tự tạo nhánh mới (vì không nên commit trực tiếp vào main)
  - Commit code → Push lên server → Tạo PR
  - Cuối cùng cho bạn link PR để review
-->

1. Tạo nhánh mới (nếu đang ở main)
2. Stage và commit thay đổi với message phù hợp
3. Push nhánh lên origin (server)
4. Tạo pull request bằng `gh pr create`
5. Cung cấp URL của PR

**Cách dùng:**
```bash
/commit-push-pr
```

**Ví dụ quy trình:**
```bash
# Thực hiện thay đổi code
# Sau đó chạy:
/commit-push-pr

# Claude sẽ:
# - Tạo nhánh feature (nếu cần)
# - Commit thay đổi
# - Push lên remote
# - Mở PR với tóm tắt và kế hoạch test
# - Cho bạn URL PR để review
```

**Tính năng:**
- Phân tích tất cả commit trong nhánh (không chỉ commit mới nhất)
- Tạo mô tả PR toàn diện với:
  - Tóm tắt thay đổi (1-3 bullet point)
  - Checklist kế hoạch test
  - Ghi nhận Claude Code
- Tự động xử lý việc tạo nhánh
- Sử dụng GitHub CLI (`gh`) để tạo PR

**Yêu cầu:**
- GitHub CLI (`gh`) phải được cài đặt và xác thực
- Repository phải có remote tên `origin`

### `/clean_gone`

Dọn dẹp các nhánh local đã bị xóa khỏi remote.

<!--
  GIẢI THÍCH:
  Khi bạn merge PR trên GitHub, nhánh remote thường bị xóa tự động.
  Nhưng nhánh local trên máy bạn vẫn còn → tích tụ nhiều nhánh "chết".
  Lệnh này tìm và xóa những nhánh "chết" đó.
  
  [gone] = Trạng thái Git đánh dấu nhánh đã bị xóa trên remote
-->

**Cách hoạt động:**
1. Liệt kê tất cả nhánh local để xác định trạng thái [gone]
2. Xác định và xóa worktree liên kết với nhánh [gone]
3. Xóa tất cả nhánh được đánh dấu [gone]
4. Báo cáo kết quả

**Cách dùng:**
```bash
/clean_gone
```

**Ví dụ quy trình:**
```bash
# Sau khi PR được merge và nhánh remote bị xóa
/clean_gone

# Claude sẽ:
# - Tìm tất cả nhánh đánh dấu [gone]
# - Xóa worktree liên quan
# - Xóa các nhánh local cũ
# - Báo cáo những gì đã được dọn dẹp
```

**Tính năng:**
- Xử lý cả nhánh thường và nhánh worktree
- An toàn xóa worktree trước khi xóa nhánh
- Hiển thị phản hồi rõ ràng về những gì đã xóa
- Báo cáo nếu không cần dọn dẹp

**Khi nào nên dùng:**
- Sau khi merge và xóa nhánh remote
- Khi danh sách nhánh local quá nhiều nhánh cũ
- Trong quá trình bảo trì repository định kỳ

## Cài đặt

Plugin này đã có sẵn trong kho mã nguồn Claude Code. Các lệnh tự động khả dụng khi sử dụng Claude Code.

## Best Practices (Thực hành tốt nhất)

### Sử dụng `/commit`
- Xem lại thay đổi staged trước khi commit
- Để Claude phân tích thay đổi và bắt chước phong cách commit của repo
- Tin tưởng message tự động, nhưng kiểm tra lại tính chính xác
- Dùng cho các commit thường ngày trong quá trình phát triển

### Sử dụng `/commit-push-pr`
- Dùng khi bạn sẵn sàng tạo PR
- Đảm bảo tất cả thay đổi đã hoàn chỉnh và được test
- Claude sẽ phân tích toàn bộ lịch sử nhánh cho mô tả PR
- Review mô tả PR và chỉnh sửa nếu cần
- Dùng khi muốn giảm thiểu chuyển đổi ngữ cảnh

### Sử dụng `/clean_gone`
- Chạy định kỳ để giữ danh sách nhánh sạch sẽ
- Đặc biệt hữu ích sau khi merge nhiều PR
- An toàn khi chạy - chỉ xóa nhánh đã bị xóa trên remote
- Giúp duy trì repository local gọn gàng

## Tích hợp Quy trình làm việc

### Quy trình commit nhanh:
```bash
# Viết code
/commit
# Tiếp tục phát triển
```

### Quy trình nhánh feature:
```bash
# Phát triển feature qua nhiều commit
/commit  # Commit đầu tiên
# Thêm thay đổi
/commit  # Commit thứ hai
# Sẵn sàng tạo PR
/commit-push-pr
```

### Quy trình bảo trì:
```bash
# Sau khi nhiều PR được merge
/clean_gone
# Workspace sạch sẽ, sẵn sàng cho feature tiếp theo
```

## Yêu cầu hệ thống

- Git phải được cài đặt và cấu hình
- Cho `/commit-push-pr`: GitHub CLI (`gh`) phải được cài và xác thực
- Repository phải là git repository có remote

## Xử lý sự cố

### `/commit` tạo commit rỗng

**Vấn đề**: Không có thay đổi để commit

**Giải pháp**:
- Đảm bảo bạn có thay đổi unstaged hoặc staged
- Chạy `git status` để xác nhận có thay đổi

### `/commit-push-pr` không tạo được PR

**Vấn đề**: Lệnh `gh pr create` thất bại

**Giải pháp**:
- Cài GitHub CLI: `brew install gh` (macOS) hoặc xem [hướng dẫn cài GitHub CLI](https://cli.github.com/)
- Xác thực: `gh auth login`
- Đảm bảo repository có GitHub remote

### `/clean_gone` không tìm thấy nhánh

**Vấn đề**: Không có nhánh nào đánh dấu [gone]

**Giải pháp**:
- Chạy `git fetch --prune` để cập nhật remote tracking
- Nhánh phải bị xóa khỏi remote mới hiển thị [gone]

## Mẹo sử dụng

- **Kết hợp các công cụ**: Dùng `/commit` trong quá trình phát triển, rồi `/commit-push-pr` khi sẵn sàng
- **Để Claude soạn message**: Phân tích commit message học từ phong cách repo của bạn
- **Dọn dẹp định kỳ**: Chạy `/clean_gone` hàng tuần để giữ danh sách nhánh sạch
- **Review trước khi push**: Luôn xem lại commit message và thay đổi trước khi push

## Tác giả

Anthropic (support@anthropic.com)

## Phiên bản

1.0.0
