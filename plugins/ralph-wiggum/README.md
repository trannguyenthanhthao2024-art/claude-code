# Plugin Ralph Wiggum (Vòng lặp AI tự lặp)

<!--
  THUẬT NGỮ:
  - Self-referential loop: Vòng lặp tự tham chiếu - AI xem lại kết quả trước đó của chính nó
  - Iteration: Lần lặp - mỗi lần AI chạy lại cùng một tác vụ
  - Stop hook: Móc sự kiện dừng - chặn Claude thoát để tiếp tục vòng lặp
  - Completion promise: Lời hứa hoàn thành - cụm từ đặc biệt báo hiệu tác vụ đã xong
  - Transcript: Bản ghi hội thoại - lịch sử tất cả tin nhắn trong phiên
  - Frontmatter: Metadata ở đầu file (giữa hai dấu ---)
  
  GIẢI THÍCH TỔNG QUAN:
  Hãy tưởng tượng bạn giao cho AI một bài tập:
  "Xây dựng REST API cho todo app"
  
  Bình thường: AI làm 1 lần → xong (có thể chưa hoàn hảo)
  Với Ralph: AI làm → kiểm tra → thấy lỗi → sửa → kiểm tra lại → ... 
             cho đến khi THỰC SỰ hoàn thành
  
  Giống như khi bạn viết bài luận:
  - Viết bản nháp 1 → đọc lại → sửa → bản nháp 2 → đọc lại → sửa → ...
  - Cho đến khi hài lòng
  
  Tên "Ralph Wiggum" lấy từ nhân vật trong The Simpsons,
  thể hiện triết lý: kiên trì lặp đi lặp lại cho đến khi thành công.
-->

Triển khai kỹ thuật Ralph Wiggum cho vòng lặp phát triển AI lặp đi lặp lại, tự tham chiếu trong Claude Code.

## Ralph là gì?

Ralph là phương pháp phát triển dựa trên vòng lặp AI agent liên tục. Như Geoffrey Huntley mô tả: **"Ralph là một vòng lặp Bash"** - một `while true` đơn giản liên tục đưa prompt cho AI agent, cho phép nó cải thiện công việc lặp đi lặp lại cho đến khi hoàn thành.

Kỹ thuật được đặt tên theo Ralph Wiggum từ The Simpsons, thể hiện triết lý kiên trì lặp lại bất chấp thất bại.

### Khái niệm cốt lõi

<!--
  GIẢI THÍCH KỸ THUẬT:
  
  Plugin này KHÔNG dùng vòng lặp bash bên ngoài.
  Thay vào đó, nó dùng "Stop hook" - chặn Claude thoát:
  
  1. Bạn gõ /ralph-loop "Tạo API"
  2. Claude bắt đầu làm việc
  3. Claude nghĩ đã xong → cố thoát
  4. Stop hook CHẶN việc thoát
  5. Stop hook đưa CÙNG prompt lại cho Claude
  6. Claude thấy code đã viết trước đó → tiếp tục cải thiện
  7. Lặp lại cho đến khi thực sự hoàn thành
  
  "Tự tham chiếu" nghĩa là:
  - Claude KHÔNG nhận output cũ làm input
  - Claude nhìn thấy FILE đã thay đổi và lịch sử Git
  - Mỗi lần lặp, Claude đọc code đã viết → biết cần sửa gì
-->

Plugin này triển khai Ralph sử dụng **Stop hook** chặn Claude thoát:

```bash
# Bạn chạy MỘT LẦN:
/ralph-loop "Mô tả tác vụ" --completion-promise "XONG"

# Sau đó Claude Code tự động:
# 1. Làm việc trên tác vụ
# 2. Cố thoát
# 3. Stop hook chặn thoát
# 4. Stop hook đưa CÙNG prompt lại
# 5. Lặp lại cho đến khi hoàn thành
```

Vòng lặp xảy ra **bên trong phiên hiện tại** - bạn không cần vòng lặp bash bên ngoài. Stop hook trong `hooks/stop-hook.sh` tạo vòng lặp phản hồi tự tham chiếu bằng cách chặn thoát phiên bình thường.

Điều này tạo ra **vòng lặp phản hồi tự tham chiếu** trong đó:
- Prompt không bao giờ thay đổi giữa các lần lặp
- Công việc trước đó của Claude vẫn tồn tại trong file
- Mỗi lần lặp thấy file đã sửa đổi và lịch sử Git
- Claude tự cải thiện bằng cách đọc công việc trước đó trong file

## Bắt đầu nhanh

```bash
/ralph-loop "Xây dựng REST API cho todo. Yêu cầu: thao tác CRUD, validation input, test. Xuất <promise>HOÀN THÀNH</promise> khi xong." --completion-promise "HOÀN THÀNH" --max-iterations 50
```

Claude sẽ:
- Triển khai API lặp đi lặp lại
- Chạy test và thấy lỗi
- Sửa bug dựa trên output test
- Lặp cho đến khi đáp ứng tất cả yêu cầu
- Xuất completion promise khi xong

## Các lệnh

### /ralph-loop

Bắt đầu vòng lặp Ralph trong phiên hiện tại.

**Cách dùng:**
```bash
/ralph-loop "<prompt>" --max-iterations <n> --completion-promise "<text>"
```

**Tùy chọn:**
- `--max-iterations <n>` - Dừng sau N lần lặp (mặc định: không giới hạn)
- `--completion-promise <text>` - Cụm từ báo hiệu hoàn thành

### /cancel-ralph

Hủy vòng lặp Ralph đang hoạt động.

**Cách dùng:**
```bash
/cancel-ralph
```

## Best Practices viết Prompt

### 1. Tiêu chí hoàn thành rõ ràng

❌ Xấu: "Xây API todo và làm cho tốt."

✅ Tốt:
```markdown
Xây dựng REST API cho todo.

Khi hoàn thành:
- Tất cả endpoint CRUD hoạt động
- Validation input đã triển khai
- Test pass (coverage > 80%)
- README với tài liệu API
- Xuất: <promise>HOÀN THÀNH</promise>
```

### 2. Mục tiêu tăng dần

❌ Xấu: "Tạo nền tảng thương mại điện tử hoàn chỉnh."

✅ Tốt:
```markdown
Giai đoạn 1: Xác thực người dùng (JWT, test)
Giai đoạn 2: Danh mục sản phẩm (list/search, test)
Giai đoạn 3: Giỏ hàng (thêm/xóa, test)

Xuất <promise>HOÀN THÀNH</promise> khi tất cả giai đoạn xong.
```

### 3. Tự sửa lỗi

❌ Xấu: "Viết code cho tính năng X."

✅ Tốt:
```markdown
Triển khai tính năng X theo TDD:
1. Viết test thất bại
2. Triển khai tính năng
3. Chạy test
4. Nếu có test fail, debug và sửa
5. Refactor nếu cần
6. Lặp lại cho đến khi tất cả xanh
7. Xuất: <promise>HOÀN THÀNH</promise>
```

### 4. Cơ chế thoát an toàn

Luôn dùng `--max-iterations` làm lưới an toàn để ngăn vòng lặp vô hạn:

```bash
# Khuyến nghị: Luôn đặt giới hạn lần lặp hợp lý
/ralph-loop "Thử triển khai tính năng X" --max-iterations 20
```

## Triết lý

### 1. Lặp > Hoàn hảo
Không cần hoàn hảo ngay lần đầu. Để vòng lặp tinh chỉnh công việc.

### 2. Thất bại là Dữ liệu
Thất bại có thể dự đoán và mang thông tin. Dùng chúng để điều chỉnh prompt.

### 3. Kỹ năng Người vận hành quan trọng
Thành công phụ thuộc vào viết prompt tốt, không chỉ có model tốt.

### 4. Kiên trì chiến thắng
Tiếp tục thử cho đến khi thành công. Vòng lặp xử lý logic retry tự động.

## Khi nào nên dùng Ralph

**Phù hợp cho:**
- Tác vụ rõ ràng với tiêu chí thành công cụ thể
- Tác vụ cần lặp và tinh chỉnh (ví dụ: làm test pass)
- Dự án greenfield (mới từ đầu) khi bạn có thể rời đi
- Tác vụ có kiểm tra tự động (test, linter)

**Không phù hợp cho:**
- Tác vụ cần phán đoán con người hoặc quyết định thiết kế
- Thao tác một lần
- Tác vụ không có tiêu chí thành công rõ ràng
- Debug production (dùng debug có mục tiêu thay thế)

## Kết quả thực tế

- Tạo thành công 6 repository qua đêm trong hackathon Y Combinator
- Một hợp đồng $50k hoàn thành với $297 chi phí API
- Tạo toàn bộ ngôn ngữ lập trình ("cursed") trong 3 tháng

## Tìm hiểu thêm

- Kỹ thuật gốc: https://ghuntley.com/ralph/
- Ralph Orchestrator: https://github.com/mikeyobrien/ralph-orchestrator

## Trợ giúp

Chạy `/help` trong Claude Code để xem tham chiếu lệnh chi tiết và ví dụ.
