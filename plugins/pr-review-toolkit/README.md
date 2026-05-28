# PR Review Toolkit (Bộ công cụ Review Pull Request)

<!--
  THUẬT NGỮ:
  - PR (Pull Request): Yêu cầu hợp nhất code - cách đề xuất thay đổi code
  - Code Review: Quá trình kiểm tra code trước khi merge
  - Test Coverage: Độ phủ test - bao nhiêu % code được test kiểm tra
  - Error Handling: Xử lý lỗi - cách code phản ứng khi có lỗi xảy ra
  - Silent Failure: Lỗi im lặng - lỗi xảy ra nhưng không ai biết (nguy hiểm!)
  - Type Design: Thiết kế kiểu dữ liệu - cách định nghĩa cấu trúc dữ liệu
  - Refactoring: Tái cấu trúc - viết lại code cho tốt hơn mà không đổi chức năng
  - Edge Case: Trường hợp biên - tình huống đặc biệt, ít xảy ra
  - Invariant: Bất biến - điều kiện luôn đúng trong suốt vòng đời đối tượng
  
  GIẢI THÍCH TỔNG QUAN:
  Plugin này có 6 AI agent, mỗi agent chuyên về một khía cạnh review:
  1. comment-analyzer: Kiểm tra comment có chính xác không
  2. pr-test-analyzer: Kiểm tra test có đủ không
  3. silent-failure-hunter: Tìm lỗi im lặng (catch rỗng, swallow error)
  4. type-design-analyzer: Đánh giá thiết kế kiểu dữ liệu
  5. code-reviewer: Review code tổng quát
  6. code-simplifier: Đề xuất đơn giản hóa code
-->

Bộ sưu tập agent chuyên biệt toàn diện cho review pull request kỹ lưỡng, bao gồm comment code, độ phủ test, xử lý lỗi, thiết kế type, chất lượng code, và đơn giản hóa code.

## Tổng quan

Plugin này gói 6 agent review chuyên gia, mỗi agent tập trung vào một khía cạnh cụ thể của chất lượng code. Dùng riêng lẻ cho review có mục tiêu hoặc kết hợp cho phân tích PR toàn diện.

## Các Agent

### 1. comment-analyzer (Phân tích Comment)
**Tập trung**: Độ chính xác và khả năng bảo trì của comment

**Phân tích:**
- Comment có đúng với code thực tế không
- Tài liệu có đầy đủ không
- Comment cũ/lỗi thời (comment rot)
- Comment gây hiểu lầm

### 2. pr-test-analyzer (Phân tích Test)
**Tập trung**: Chất lượng và độ đầy đủ của test coverage

**Phân tích:**
- Coverage hành vi vs coverage dòng
- Lỗ hổng nghiêm trọng trong test
- Chất lượng và độ bền test
- Edge case và điều kiện lỗi

### 3. silent-failure-hunter (Săn Lỗi Im lặng)
**Tập trung**: Xử lý lỗi và lỗi im lặng

<!--
  GIẢI THÍCH "SILENT FAILURE":
  Đây là loại bug NGUY HIỂM NHẤT vì:
  - Lỗi xảy ra nhưng KHÔNG AI BIẾT
  - Ví dụ: catch block rỗng → lỗi bị nuốt, app tiếp tục chạy sai
  - Ví dụ: API trả lỗi nhưng code dùng giá trị mặc định → dữ liệu sai
  
  Agent này tìm những pattern nguy hiểm như:
  - try { ... } catch(e) { } ← catch rỗng, nuốt lỗi!
  - .catch(() => null) ← Promise lỗi bị bỏ qua!
  - if (error) return defaultValue ← Lỗi bị che giấu!
-->

**Phân tích:**
- Lỗi im lặng trong catch block
- Xử lý lỗi không đầy đủ
- Hành vi fallback không phù hợp
- Thiếu log lỗi

### 4. type-design-analyzer (Phân tích Thiết kế Type)
**Tập trung**: Chất lượng thiết kế type và bất biến

**Đánh giá (thang 1-10):**
- Đóng gói type (encapsulation)
- Biểu diễn bất biến (invariant expression)
- Tính hữu ích của type
- Thực thi bất biến (invariant enforcement)

### 5. code-reviewer (Review Code Tổng quát)
**Tập trung**: Review code theo quy tắc dự án

**Phân tích:**
- Tuân thủ CLAUDE.md
- Vi phạm style
- Phát hiện bug
- Vấn đề chất lượng code

### 6. code-simplifier (Đơn giản hóa Code)
**Tập trung**: Đơn giản hóa và refactoring code

**Phân tích:**
- Độ rõ ràng và dễ đọc
- Phức tạp không cần thiết
- Code và abstraction thừa
- Code quá compact hoặc "clever"

## Cách sử dụng

### Dùng Agent riêng lẻ

Chỉ cần hỏi câu hỏi phù hợp, Claude tự kích hoạt agent đúng:

```
"Kiểm tra test có cover hết edge case không?"
→ Kích hoạt pr-test-analyzer

"Review xử lý lỗi trong API client"
→ Kích hoạt silent-failure-hunter

"Comment tôi thêm có chính xác không?"
→ Kích hoạt comment-analyzer
```

### Review PR toàn diện

```
"Tôi sẵn sàng tạo PR. Hãy:
1. Review test coverage
2. Kiểm tra lỗi im lặng
3. Xác minh comment chính xác
4. Review type mới
5. Review code tổng quát"
```

## Quy trình khuyến nghị

<!--
  GIẢI THÍCH QUY TRÌNH:
  Đây là thứ tự tối ưu để review code:
  1. Viết code → review tổng quát (bắt lỗi lớn)
  2. Sửa lỗi → kiểm tra error handling (đảm bảo lỗi được xử lý)
  3. Viết test → kiểm tra coverage (đảm bảo test đủ)
  4. Viết doc → kiểm tra comment (đảm bảo doc chính xác)
  5. Review pass → đơn giản hóa (polish code cho đẹp)
  6. Tạo PR
-->

1. Viết code → **code-reviewer**
2. Sửa vấn đề → **silent-failure-hunter** (nếu có error handling)
3. Thêm test → **pr-test-analyzer**
4. Viết tài liệu → **comment-analyzer**
5. Review pass → **code-simplifier** (đánh bóng)
6. Tạo PR

## Mẹo sử dụng

- **Cụ thể**: Nhắm agent cụ thể cho review có mục tiêu
- **Chủ động**: Chạy TRƯỚC khi tạo PR, không phải sau
- **Ưu tiên**: Sửa vấn đề nghiêm trọng trước
- **Lặp lại**: Chạy lại sau khi sửa để xác nhận
- **Không lạm dụng**: Tập trung vào code đã thay đổi

## Tác giả

Daisy (daisy@anthropic.com)

## Phiên bản

1.0.0

---

**Bắt đầu nhanh**: Chỉ cần yêu cầu review và agent phù hợp sẽ tự kích hoạt!
