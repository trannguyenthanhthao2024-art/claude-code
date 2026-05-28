---
description: "Giải thích kỹ thuật Ralph Wiggum và các lệnh có sẵn"
---

<!--
  GIẢI THÍCH:
  File này định nghĩa lệnh /help cho plugin Ralph Wiggum.
  Khi người dùng gõ /help, Claude sẽ đọc nội dung bên dưới
  và giải thích cho người dùng.
-->

# Trợ giúp Plugin Ralph Wiggum

Hãy giải thích nội dung sau cho người dùng:

## Kỹ thuật Ralph Wiggum là gì?

Kỹ thuật Ralph Wiggum là phương pháp phát triển lặp dựa trên vòng lặp AI liên tục, được tiên phong bởi Geoffrey Huntley.

**Khái niệm cốt lõi:**
```bash
# Vòng lặp vô hạn: đưa cùng prompt cho Claude liên tục
while :; do
  cat PROMPT.md | claude-code --continue
done
```

Cùng một prompt được đưa cho Claude lặp đi lặp lại. Khía cạnh "tự tham chiếu" đến từ việc Claude nhìn thấy công việc trước đó trong file và lịch sử Git, KHÔNG phải từ việc đưa output làm input.

**Mỗi lần lặp:**
1. Claude nhận CÙNG prompt
2. Làm việc trên tác vụ, sửa đổi file
3. Cố thoát
4. Stop hook chặn và đưa cùng prompt lại
5. Claude thấy công việc trước đó trong file
6. Cải thiện lặp đi lặp lại cho đến khi hoàn thành

Kỹ thuật được mô tả là "xấu một cách xác định trong thế giới không xác định" - thất bại có thể dự đoán, cho phép cải thiện có hệ thống qua điều chỉnh prompt.

## Các lệnh có sẵn

### /ralph-loop <PROMPT> [TÙY CHỌN]

Bắt đầu vòng lặp Ralph trong phiên hiện tại.

**Cách dùng:**
```
/ralph-loop "Refactor lớp cache" --max-iterations 20
/ralph-loop "Thêm test" --completion-promise "TEST HOÀN THÀNH"
```

**Tùy chọn:**
- `--max-iterations <n>` - Số lần lặp tối đa trước khi tự dừng
- `--completion-promise <text>` - Cụm từ hứa báo hiệu hoàn thành

**Cách hoạt động:**
1. Tạo file trạng thái `.claude/.ralph-loop.local.md`
2. Bạn làm việc trên tác vụ
3. Khi bạn cố thoát, stop hook chặn
4. Cùng prompt được đưa lại
5. Bạn thấy công việc trước đó
6. Tiếp tục cho đến khi phát hiện promise hoặc đạt max iterations

---

### /cancel-ralph

Hủy vòng lặp Ralph đang hoạt động (xóa file trạng thái).

**Cách dùng:**
```
/cancel-ralph
```

**Cách hoạt động:**
- Kiểm tra file trạng thái vòng lặp
- Xóa `.claude/.ralph-loop.local.md`
- Báo cáo hủy với số lần lặp

---

## Khái niệm chính

### Completion Promises (Lời hứa hoàn thành)

Để báo hiệu hoàn thành, Claude phải xuất tag `<promise>`:

```
<promise>TÁC VỤ HOÀN THÀNH</promise>
```

Stop hook tìm tag cụ thể này. Không có nó (hoặc `--max-iterations`), Ralph chạy vô hạn.

### Cơ chế Tự tham chiếu

"Vòng lặp" không có nghĩa Claude nói chuyện với chính nó. Nó có nghĩa:
- Cùng prompt được lặp lại
- Công việc của Claude tồn tại trong file
- Mỗi lần lặp thấy các lần thử trước
- Xây dựng tăng dần hướng tới mục tiêu

## Ví dụ

### Sửa bug tương tác

```
/ralph-loop "Sửa logic refresh token trong auth.ts. Xuất <promise>ĐÃ SỬA</promise> khi tất cả test pass." --completion-promise "ĐÃ SỬA" --max-iterations 10
```

Bạn sẽ thấy Ralph:
- Thử sửa
- Chạy test
- Thấy lỗi
- Lặp lại giải pháp
- Trong phiên hiện tại của bạn

## Khi nào nên dùng Ralph

**Phù hợp cho:**
- Tác vụ rõ ràng với tiêu chí thành công cụ thể
- Tác vụ cần lặp và tinh chỉnh
- Phát triển lặp với tự sửa lỗi
- Dự án greenfield (mới từ đầu)

**Không phù hợp cho:**
- Tác vụ cần phán đoán con người hoặc quyết định thiết kế
- Thao tác một lần
- Tác vụ không có tiêu chí thành công rõ ràng
- Debug production (dùng debug có mục tiêu thay thế)

## Tìm hiểu thêm

- Kỹ thuật gốc: https://ghuntley.com/ralph/
- Ralph Orchestrator: https://github.com/mikeyobrien/ralph-orchestrator
