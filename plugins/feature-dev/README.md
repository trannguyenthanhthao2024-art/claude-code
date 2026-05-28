# Plugin Feature Development (Phát triển Tính năng)

<!--
  THUẬT NGỮ:
  - Feature: Tính năng - chức năng mới cần xây dựng
  - Workflow: Quy trình làm việc - chuỗi các bước thực hiện
  - Architecture: Kiến trúc - cách tổ chức và cấu trúc code
  - Codebase: Toàn bộ mã nguồn của dự án
  - Agent: Tác tử AI chuyên biệt thực hiện nhiệm vụ cụ thể
  - Trade-off: Đánh đổi - khi chọn A thì mất B
  - DRY: Don't Repeat Yourself - không lặp lại code
  - Edge case: Trường hợp biên - tình huống đặc biệt ít xảy ra
  
  GIẢI THÍCH TỔNG QUAN:
  Plugin này hướng dẫn bạn xây dựng tính năng mới qua 7 GIAI ĐOẠN:
  1. Khám phá: Hiểu yêu cầu
  2. Khám phá code: Đọc code hiện có
  3. Hỏi làm rõ: Giải quyết mọi mơ hồ
  4. Thiết kế kiến trúc: Đề xuất nhiều cách triển khai
  5. Triển khai: Viết code
  6. Review chất lượng: Kiểm tra code
  7. Tóm tắt: Ghi lại kết quả
  
  Tại sao cần 7 giai đoạn?
  → Vì nhảy thẳng vào code thường dẫn đến:
    - Code không phù hợp kiến trúc hiện có
    - Thiếu xử lý edge case
    - Phải refactor lại nhiều lần
-->

Quy trình phát triển tính năng toàn diện, có cấu trúc, với agent chuyên biệt cho khám phá codebase, thiết kế kiến trúc, và review chất lượng.

## Tổng quan

Plugin Feature Development cung cấp phương pháp 7 giai đoạn có hệ thống để xây dựng tính năng mới. Thay vì nhảy thẳng vào code, nó hướng dẫn bạn hiểu codebase, hỏi câu hỏi làm rõ, thiết kế kiến trúc, và đảm bảo chất lượng — tạo ra tính năng được thiết kế tốt hơn, tích hợp mượt mà với code hiện có.

## Triết lý

Xây dựng tính năng cần nhiều hơn việc viết code. Bạn cần:
- **Hiểu codebase** trước khi thay đổi
- **Hỏi câu hỏi** để làm rõ yêu cầu mơ hồ
- **Thiết kế cẩn thận** trước khi triển khai
- **Review chất lượng** sau khi xây dựng

## Lệnh: `/feature-dev`

Khởi chạy quy trình phát triển tính năng có hướng dẫn với 7 giai đoạn.

**Cách dùng:**
```bash
/feature-dev Thêm xác thực người dùng với OAuth
```

## Quy trình 7 Giai đoạn

### Giai đoạn 1: Khám phá
**Mục tiêu**: Hiểu cần xây dựng gì
- Làm rõ yêu cầu tính năng
- Xác định ràng buộc và yêu cầu

### Giai đoạn 2: Khám phá Codebase
**Mục tiêu**: Hiểu code hiện có và pattern
- Khởi chạy 2-3 agent `code-explorer` song song
- Mỗi agent khám phá khía cạnh khác nhau
- Trả về danh sách file quan trọng cần đọc

### Giai đoạn 3: Câu hỏi Làm rõ
**Mục tiêu**: Giải quyết mọi mơ hồ trước khi thiết kế
- Xác định edge case, xử lý lỗi, điểm tích hợp
- **Chờ câu trả lời trước khi tiếp tục**

### Giai đoạn 4: Thiết kế Kiến trúc
**Mục tiêu**: Thiết kế nhiều cách triển khai
- Khởi chạy 2-3 agent `code-architect` với focus khác nhau:
  - Thay đổi tối thiểu
  - Kiến trúc sạch
  - Cân bằng thực dụng
- Đề xuất cách tốt nhất, **hỏi bạn chọn**

### Giai đoạn 5: Triển khai
**Mục tiêu**: Xây dựng tính năng
- **Chờ phê duyệt** trước khi bắt đầu
- Triển khai theo kiến trúc đã chọn
- Tuân theo quy ước codebase

### Giai đoạn 6: Review Chất lượng
**Mục tiêu**: Đảm bảo code đơn giản, DRY, đúng chức năng
- Khởi chạy 3 agent `code-reviewer` song song
- Báo cáo vấn đề, **hỏi bạn muốn sửa hay bỏ qua**

### Giai đoạn 7: Tóm tắt
**Mục tiêu**: Ghi lại kết quả
- Tóm tắt: đã xây gì, quyết định chính, file đã sửa, bước tiếp theo

## Agent

### `code-explorer`
Phân tích sâu code hiện có bằng cách truy vết đường thực thi.

### `code-architect`
Thiết kế kiến trúc tính năng và bản thiết kế triển khai.

### `code-reviewer`
Review code tìm bug, vấn đề chất lượng, và tuân thủ quy ước dự án.

## Khi nào nên dùng

**Dùng cho:**
- Tính năng mới chạm nhiều file
- Tính năng cần quyết định kiến trúc
- Tích hợp phức tạp với code hiện có
- Tính năng có yêu cầu chưa rõ ràng

**Không dùng cho:**
- Sửa bug một dòng
- Thay đổi tầm thường
- Tác vụ đơn giản, rõ ràng
- Hotfix khẩn cấp

## Tác giả

Sid Bidasaria (sbidasaria@anthropic.com)

## Phiên bản

1.0.0
