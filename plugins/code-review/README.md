# Plugin Code Review (Review Code Tự động)

<!--
  THUẬT NGỮ:
  - Code Review: Quá trình kiểm tra code của người khác trước khi merge
  - Pull Request (PR): Yêu cầu hợp nhất code từ nhánh feature vào nhánh chính
  - False Positive: Cảnh báo sai - hệ thống báo lỗi nhưng thực tế không phải lỗi
  - Confidence Score: Điểm tin cậy - mức độ chắc chắn rằng vấn đề là thật
  - Agent: Tác tử AI chuyên biệt thực hiện một nhiệm vụ cụ thể
  - CLAUDE.md: File hướng dẫn/quy tắc cho dự án (giống coding standards)
  - Git Blame: Lệnh Git xem ai đã viết từng dòng code
  - Threshold: Ngưỡng - giá trị tối thiểu để được chấp nhận
  
  GIẢI THÍCH TỔNG QUAN:
  Plugin này tự động review code khi bạn tạo PR.
  Thay vì 1 người review, nó dùng 4 AI agent song song:
  - 2 agent kiểm tra tuân thủ quy tắc (CLAUDE.md)
  - 1 agent tìm bug rõ ràng
  - 1 agent phân tích lịch sử code
  
  Mỗi vấn đề được chấm điểm 0-100.
  Chỉ vấn đề ≥80 điểm mới được báo cáo → giảm cảnh báo sai.
-->

Review code tự động cho pull request sử dụng nhiều agent chuyên biệt với điểm tin cậy để lọc false positive.

## Tổng quan

Plugin Code Review tự động hóa việc review pull request bằng cách khởi chạy nhiều agent song song để kiểm tra thay đổi từ các góc độ khác nhau một cách độc lập. Nó sử dụng điểm tin cậy để lọc false positive, đảm bảo chỉ phản hồi chất lượng cao, có thể hành động được mới được đăng.

## Lệnh

### `/code-review`

Thực hiện review code tự động trên pull request sử dụng nhiều agent chuyên biệt.

**Cách hoạt động:**

<!--
  GIẢI THÍCH TỪNG BƯỚC:
  1. Kiểm tra xem PR có cần review không (bỏ qua PR đóng, draft, tầm thường)
  2. Thu thập file CLAUDE.md (quy tắc dự án)
  3. Tóm tắt thay đổi trong PR
  4. Chạy 4 agent SONG SONG (cùng lúc, không chờ nhau):
     - Agent 1+2: Kiểm tra tuân thủ CLAUDE.md
     - Agent 3: Tìm bug rõ ràng
     - Agent 4: Phân tích lịch sử code
  5. Chấm điểm tin cậy cho mỗi vấn đề (0-100)
  6. Lọc bỏ vấn đề dưới ngưỡng 80
  7. Xuất kết quả review
-->

1. Kiểm tra xem có cần review không (bỏ qua PR đóng, draft, tầm thường, hoặc đã review)
2. Thu thập file CLAUDE.md hướng dẫn liên quan từ repository
3. Tóm tắt các thay đổi trong pull request
4. Khởi chạy 4 agent song song để review độc lập:
   - **Agent #1 & #2**: Kiểm tra tuân thủ CLAUDE.md
   - **Agent #3**: Quét tìm bug rõ ràng trong thay đổi
   - **Agent #4**: Phân tích git blame/lịch sử để tìm vấn đề dựa trên ngữ cảnh
5. Chấm điểm mỗi vấn đề 0-100 về mức tin cậy
6. Lọc bỏ vấn đề dưới ngưỡng 80
7. Xuất review (ra terminal mặc định, hoặc comment PR với flag `--comment`)

**Cách dùng:**
```bash
/code-review [--comment]
```

**Tùy chọn:**
- `--comment`: Đăng review dưới dạng comment trên PR (mặc định: chỉ xuất ra terminal)

**Ví dụ:**
```bash
# Trên nhánh PR, chạy local (xuất ra terminal):
/code-review

# Đăng review dưới dạng comment PR:
/code-review --comment
```

**Tính năng:**
- Nhiều agent độc lập cho review toàn diện
- Điểm tin cậy giảm false positive (ngưỡng: 80)
- Kiểm tra tuân thủ CLAUDE.md với xác minh quy tắc cụ thể
- Phát hiện bug tập trung vào thay đổi (không phải vấn đề có sẵn)
- Phân tích ngữ cảnh lịch sử qua git blame
- Tự động bỏ qua PR đóng, draft, hoặc đã review
- Link trực tiếp đến code với SHA đầy đủ và phạm vi dòng

**Thang điểm tin cậy:**
- **0**: Không tin cậy, false positive
- **25**: Hơi tin cậy, có thể là thật
- **50**: Tin cậy vừa, thật nhưng nhỏ
- **75**: Rất tin cậy, thật và quan trọng
- **100**: Hoàn toàn chắc chắn, chắc chắn là thật

**False positive được lọc:**
- Vấn đề có sẵn không phải do PR tạo ra
- Code trông giống bug nhưng không phải
- Nitpick quá chi tiết
- Vấn đề linter sẽ bắt
- Vấn đề chất lượng chung (trừ khi trong CLAUDE.md)
- Vấn đề có lint ignore comment

## Cài đặt

Plugin này đã có sẵn trong kho mã nguồn Claude Code. Lệnh tự động khả dụng khi sử dụng Claude Code.

## Best Practices

### Sử dụng `/code-review`
- Duy trì file CLAUDE.md rõ ràng để kiểm tra tuân thủ tốt hơn
- Tin tưởng ngưỡng 80+ - false positive đã được lọc
- Chạy trên tất cả PR không tầm thường
- Xem kết quả agent như điểm khởi đầu cho review của người
- Cập nhật CLAUDE.md dựa trên pattern review lặp lại

### Khi nào nên dùng
- Tất cả PR có thay đổi có ý nghĩa
- PR chạm vào đường dẫn code quan trọng
- PR từ nhiều người đóng góp
- PR cần tuân thủ quy tắc

### Khi nào KHÔNG nên dùng
- PR đóng hoặc draft (tự động bỏ qua)
- PR tự động tầm thường (tự động bỏ qua)
- Hotfix khẩn cấp cần merge ngay
- PR đã được review (tự động bỏ qua)

## Yêu cầu

- Git repository với tích hợp GitHub
- GitHub CLI (`gh`) đã cài và xác thực
- File CLAUDE.md (tùy chọn nhưng khuyến nghị cho kiểm tra quy tắc)

## Tác giả

Boris Cherny (boris@anthropic.com)

## Phiên bản

1.0.0
