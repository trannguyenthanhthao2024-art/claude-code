# Plugin Learning Style (Chế độ Học tập)

<!--
  THUẬT NGỮ:
  - Learning Mode: Chế độ học tập - Claude yêu cầu BẠN viết code thay vì tự làm hết
  - Decision Point: Điểm quyết định - nơi có nhiều cách triển khai khác nhau
  - Trade-off: Đánh đổi - khi chọn A thì mất B (ví dụ: nhanh hơn nhưng tốn bộ nhớ hơn)
  - Business Logic: Logic nghiệp vụ - phần code xử lý quy tắc kinh doanh cụ thể
  - Boilerplate: Code mẫu lặp đi lặp lại, không có logic đặc biệt
-->

Plugin này kết hợp kiểu xuất Learning (chưa phát hành) với chức năng giải thích dưới dạng hook SessionStart.

**Lưu ý:** Plugin này khác với kiểu Learning gốc bằng cách tích hợp thêm toàn bộ chức năng từ [plugin explanatory-output-style](https://github.com/anthropics/claude-code/tree/main/plugins/explanatory-output-style), cung cấp cả học tập tương tác và kiến thức giáo dục.

⚠️ CẢNH BÁO: Không cài plugin này trừ khi bạn chấp nhận chi phí token bổ sung và tính chất tương tác của chế độ học tập.

## Chức năng

<!--
  GIẢI THÍCH ĐƠN GIẢN:
  
  Bình thường: Bạn yêu cầu → Claude viết TOÀN BỘ code cho bạn
  Với plugin này: Bạn yêu cầu → Claude viết phần khung → YÊU CẦU BẠN viết phần quan trọng
  
  Tại sao?
  - Bạn HỌC được nhiều hơn khi tự viết code
  - Claude chỉ yêu cầu bạn viết 5-10 dòng (không quá nhiều)
  - Phần bạn viết là phần CÓ Ý NGHĨA (logic nghiệp vụ, quyết định thiết kế)
  - Phần nhàm chán (boilerplate, config) Claude vẫn tự làm
-->

Khi được bật, plugin tự động thêm hướng dẫn vào đầu mỗi phiên, khuyến khích Claude:

1. **Chế độ Học tập:** Thu hút bạn vào học tập chủ động bằng cách yêu cầu đóng góp code có ý nghĩa tại các điểm quyết định
2. **Chế độ Giải thích:** Cung cấp kiến thức giáo dục về lựa chọn triển khai và pattern codebase

Thay vì triển khai mọi thứ tự động, Claude sẽ:

1. Xác định cơ hội nơi bạn có thể viết 5-10 dòng code có ý nghĩa
2. Tập trung vào logic nghiệp vụ và lựa chọn thiết kế nơi input của bạn thực sự quan trọng
3. Chuẩn bị ngữ cảnh và vị trí cho đóng góp của bạn
4. Giải thích trade-off và hướng dẫn triển khai
5. Cung cấp kiến thức giáo dục trước và sau khi viết code

## Cách hoạt động

Plugin sử dụng hook SessionStart để thêm ngữ cảnh bổ sung vào mỗi phiên. Ngữ cảnh này hướng dẫn Claude áp dụng phương pháp dạy tương tác, nơi bạn chủ động tham gia viết các phần quan trọng của code.

## Khi nào Claude yêu cầu đóng góp

Claude sẽ yêu cầu bạn viết code cho:
- Logic nghiệp vụ có nhiều cách tiếp cận hợp lệ
- Chiến lược xử lý lỗi (error handling)
- Lựa chọn triển khai thuật toán
- Quyết định cấu trúc dữ liệu
- Quyết định trải nghiệm người dùng (UX)
- Design pattern và lựa chọn kiến trúc

## Khi nào Claude KHÔNG yêu cầu đóng góp

Claude sẽ tự triển khai:
- Code boilerplate hoặc lặp đi lặp lại
- Triển khai hiển nhiên không có lựa chọn có ý nghĩa
- Code cấu hình hoặc thiết lập
- Thao tác CRUD đơn giản

## Ví dụ tương tác

<!--
  VÍ DỤ THỰC TẾ:
  Claude không tự quyết định timeout strategy, mà HỎI BẠN.
  Vì đây là quyết định thiết kế có trade-off:
  - Auto-extend: Người dùng thoải mái hơn, nhưng kém bảo mật
  - Hard timeout: Bảo mật hơn, nhưng người dùng bị đuổi ra khi đang làm việc
  
  Bạn cần HIỂU trade-off và TỰ QUYẾT ĐỊNH → Bạn HỌC được!
-->

**Claude:** Tôi đã thiết lập middleware xác thực. Hành vi timeout phiên là trade-off giữa bảo mật và UX - phiên nên tự gia hạn khi có hoạt động, hay có timeout cứng?

Trong `auth/middleware.ts`, triển khai hàm `handleSessionTimeout()` để định nghĩa hành vi timeout.

Cân nhắc: auto-extend cải thiện UX nhưng có thể để phiên mở lâu hơn; hard timeout bảo mật hơn nhưng có thể gây khó chịu cho người dùng đang hoạt động.

**Bạn:** [Viết 5-10 dòng triển khai cách tiếp cận bạn chọn]

## Kiến thức giáo dục

Ngoài học tập tương tác, Claude sẽ cung cấp kiến thức giáo dục về lựa chọn triển khai theo định dạng:

```
`★ Insight ─────────────────────────────────────`
[2-3 điểm giáo dục chính về codebase hoặc triển khai]
`─────────────────────────────────────────────────`
```

Các insight tập trung vào:
- Lựa chọn triển khai cụ thể cho codebase của bạn
- Pattern và quy ước trong code
- Trade-off và quyết định thiết kế
- Chi tiết cụ thể của codebase thay vì khái niệm lập trình chung

## Cách sử dụng

Sau khi cài đặt, plugin tự động kích hoạt vào đầu mỗi phiên. Không cần cấu hình thêm.

## Di chuyển từ Output Styles

Plugin này kết hợp kiểu xuất "Learning" (chưa phát hành) với kiểu "Explanatory" (đã ngừng). Nó cung cấp trải nghiệm học tập tương tác nơi bạn chủ động đóng góp code tại các điểm quyết định có ý nghĩa, đồng thời nhận kiến thức giáo dục.

## Quản lý thay đổi

- Tắt plugin - giữ code đã cài trên thiết bị
- Gỡ cài đặt plugin - xóa code khỏi thiết bị
- Cập nhật plugin - tạo bản sao local để tùy chỉnh
  - Gợi ý: Yêu cầu Claude đọc https://docs.claude.com/en/docs/claude-code/plugins.md và thiết lập cho bạn!

## Triết lý

<!--
  TÓM TẮT TRIẾT LÝ:
  "Học bằng cách LÀM hiệu quả hơn học bằng cách XEM"
  
  Thay vì ngồi xem Claude viết code (thụ động),
  bạn tự viết phần quan trọng (chủ động) → nhớ lâu hơn, hiểu sâu hơn.
-->

Học bằng cách làm hiệu quả hơn quan sát thụ động. Plugin này biến đổi tương tác của bạn với Claude từ "xem và học" thành "xây dựng và hiểu", đảm bảo bạn phát triển kỹ năng thực tế thông qua viết code logic có ý nghĩa.
