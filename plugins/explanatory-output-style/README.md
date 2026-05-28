# Plugin Explanatory Output Style (Kiểu xuất giải thích)

<!--
  THUẬT NGỮ:
  - Output Style: Kiểu xuất - cách Claude trình bày kết quả
  - SessionStart Hook: Móc sự kiện khởi đầu phiên - code chạy khi bắt đầu phiên làm việc mới
  - Token: Đơn vị xử lý của AI (mỗi từ ≈ 1-2 token, token càng nhiều → chi phí càng cao)
  - Deprecated: Đã ngừng hỗ trợ - tính năng cũ không còn được duy trì
-->

Plugin này tái tạo kiểu xuất Explanatory (đã ngừng hỗ trợ) dưới dạng hook SessionStart.

⚠️ CẢNH BÁO: Không cài plugin này trừ khi bạn chấp nhận chi phí token bổ sung từ các hướng dẫn và output thêm của plugin.

## Chức năng

<!--
  GIẢI THÍCH ĐƠN GIẢN:
  Bình thường Claude chỉ viết code và trả lời ngắn gọn.
  Với plugin này, Claude sẽ THÊM phần giải thích giáo dục:
  - Tại sao chọn cách triển khai này?
  - Có pattern (mẫu) nào đáng chú ý?
  - Trade-off (đánh đổi) là gì?
  
  Rất hữu ích cho người đang HỌC lập trình!
-->

Khi được bật, plugin này tự động thêm hướng dẫn vào đầu mỗi phiên làm việc, khuyến khích Claude:

1. Cung cấp kiến thức giáo dục về lựa chọn triển khai
2. Giải thích các pattern và quyết định trong codebase
3. Cân bằng giữa hoàn thành tác vụ và cơ hội học tập

## Cách hoạt động

<!--
  GIẢI THÍCH KỸ THUẬT:
  
  Hook SessionStart = Code chạy MỖI KHI bạn bắt đầu phiên Claude mới
  
  Luồng hoạt động:
  1. Bạn mở Claude Code (bắt đầu phiên mới)
  2. Hook SessionStart kích hoạt
  3. Script session-start.sh chạy
  4. Script trả về JSON chứa hướng dẫn bổ sung
  5. Claude nhận hướng dẫn → biết cần giải thích thêm
  6. Từ đó Claude sẽ thêm phần "★ Insight" trong câu trả lời
-->

Plugin sử dụng hook SessionStart để thêm ngữ cảnh bổ sung vào mỗi phiên. Ngữ cảnh này hướng dẫn Claude cung cấp giải thích giáo dục ngắn gọn trước và sau khi viết code, được định dạng như:

```
`★ Insight ─────────────────────────────────────`
[2-3 điểm giáo dục chính]
`─────────────────────────────────────────────────`
```

## Cách sử dụng

Sau khi cài đặt, plugin tự động kích hoạt vào đầu mỗi phiên. Không cần cấu hình thêm.

Các insight tập trung vào:

- Lựa chọn triển khai cụ thể cho codebase của bạn
- Pattern và quy ước trong code của bạn
- Trade-off và quyết định thiết kế
- Chi tiết cụ thể của codebase thay vì khái niệm lập trình chung

## Di chuyển từ Output Styles

Plugin này thay thế cài đặt kiểu xuất "Explanatory" đã ngừng hỗ trợ. Nếu trước đây bạn dùng:

```json
{
  "outputStyle": "Explanatory"
}
```

Bạn có thể đạt được hành vi tương tự bằng cách cài plugin này thay thế.

Nói chung, pattern hook SessionStart này tương đương với CLAUDE.md, nhưng linh hoạt hơn và cho phép phân phối qua plugin.

Lưu ý: Các output style liên quan đến tác vụ ngoài phát triển phần mềm nên được biểu diễn dưới dạng [subagent](https://docs.claude.com/en/docs/claude-code/sub-agents), không phải hook SessionStart. Subagent thay đổi system prompt trong khi hook SessionStart thêm vào system prompt mặc định.

## Quản lý thay đổi

- Tắt plugin - giữ code đã cài trên thiết bị
- Gỡ cài đặt plugin - xóa code khỏi thiết bị
- Cập nhật plugin - tạo bản sao local để tùy chỉnh
  - Gợi ý: Yêu cầu Claude đọc https://docs.claude.com/en/docs/claude-code/plugins.md và thiết lập cho bạn!
