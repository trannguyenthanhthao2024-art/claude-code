# ❓ Câu hỏi Thường gặp (FAQ)

## Về dự án

### Q: Đây có phải mã nguồn chính của Claude Code không?
**A:** Không. Mã nguồn chính của Claude Code là closed-source (không công khai). Repository này chỉ chứa **hệ sinh thái plugin** và tài nguyên cộng đồng.

### Q: Tôi có thể chạy Claude Code từ repo này không?
**A:** Không. Bạn cần cài Claude Code riêng (xem README.md). Repo này chứa plugin mở rộng chức năng cho Claude Code đã cài.

### Q: Tại sao không có file package.json hay build system?
**A:** Vì đây không phải ứng dụng Node.js thông thường. Plugin được Claude Code tải trực tiếp từ file Markdown và Python, không cần build.

---

## Về Plugin

### Q: Plugin hoạt động như thế nào?
**A:** 
1. Claude Code đọc file `plugin.json` để biết plugin có gì
2. Khi người dùng gõ lệnh slash → Claude đọc file `.md` tương ứng
3. Nội dung file `.md` trở thành hướng dẫn cho Claude
4. Claude thực hiện theo hướng dẫn đó

### Q: Tại sao plugin dùng Markdown thay vì code?
**A:** Vì plugin Claude Code là **hướng dẫn cho AI**, không phải code thực thi. Markdown dễ đọc, dễ viết, và AI hiểu tốt. Chỉ hook mới cần code thực thi (Python/Shell).

### Q: Sự khác biệt giữa Command, Agent, Skill, và Hook?
**A:**
- **Command**: Lệnh người dùng GÕ (ví dụ: /commit)
- **Agent**: AI chuyên biệt được GỌI bởi Claude (ví dụ: code-reviewer)
- **Skill**: Hướng dẫn TỰ ĐỘNG kích hoạt khi phù hợp (ví dụ: frontend-design)
- **Hook**: Code CHẠY TỰ ĐỘNG khi sự kiện xảy ra (ví dụ: cảnh báo bảo mật)

### Q: Frontmatter là gì?
**A:** Phần metadata ở đầu file Markdown, nằm giữa hai dấu `---`:
```markdown
---
description: Mô tả lệnh
allowed-tools: Bash(git:*)
---
Nội dung chính ở đây
```
Claude Code đọc frontmatter để biết cấu hình (quyền, mô tả...).

---

## Về Code

### Q: Tại sao file Python trong hookify có dòng `sys.path.insert(0, ...)`?
**A:** Vì Python cần biết đường dẫn để import module. Khi Claude Code chạy script hook, thư mục làm việc có thể khác với thư mục plugin. Dòng này thêm đường dẫn plugin vào Python path để `from hookify.core import ...` hoạt động.

### Q: `exit(0)` trong hook có ý nghĩa gì?
**A:** 
- `exit(0)` = Hook thành công, cho phép tiếp tục
- `exit(2)` = Buộc Claude tiếp tục (dùng trong security-guidance)
- Hook LUÔN phải exit(0) trừ khi có lý do đặc biệt

### Q: JSON output của hook có format gì?
**A:**
```json
{}                                    // Cho phép, không có gì thêm
{"systemMessage": "Cảnh báo..."}     // Cảnh báo nhưng vẫn cho phép
{"hookSpecificOutput": {"permissionDecision": "deny"}}  // CHẶN
{"decision": "block", "reason": "..."} // CHẶN (cho Stop hook)
```

### Q: `!`backtick`` trong file command là gì?
**A:** Cú pháp đặc biệt của Claude Code. Khi đọc file command, Claude sẽ CHẠY lệnh trong backtick và dùng kết quả làm context.
```markdown
- Git status: !`git status`
```
→ Claude chạy `git status`, đọc output, dùng làm thông tin.

---

## Về Việt hóa

### Q: Tại sao không dịch tên biến/hàm sang tiếng Việt?
**A:** Vì:
1. Code vẫn phải CHẠY ĐƯỢC - tên biến tiếng Việt có dấu gây lỗi
2. Cộng đồng quốc tế dùng tiếng Anh cho identifier
3. Khi tìm kiếm lỗi trên Google/StackOverflow, tên tiếng Anh dễ tìm hơn

### Q: Tại sao giữ nguyên một số thuật ngữ tiếng Anh?
**A:** Một số thuật ngữ không có từ Việt tương đương chính xác hoặc đã quá phổ biến:
- "Plugin" ai cũng hiểu, dịch "phần mở rộng" lại khó hiểu hơn
- "Hook" dịch "móc sự kiện" dài và không trực quan
- Quy tắc: Giữ nguyên + thêm giải thích trong ngoặc

### Q: Tôi có thể đóng góp bản dịch không?
**A:** Có! Fork repo, dịch file bạn muốn, tạo Pull Request. Tuân theo quy tắc trong `plan.md`.

---

## Về Training đội nhóm

### Q: Nên bắt đầu đọc từ đâu?
**A:** Thứ tự khuyến nghị:
1. `HUONG-DAN-BAT-DAU.md` — Tổng quan nhanh
2. `KIEN-TRUC-DU-AN.md` — Hiểu cấu trúc
3. `TU-DIEN-THUAT-NGU.md` — Tra cứu thuật ngữ
4. `plugins/commit-commands/` — Plugin đơn giản nhất
5. `plugins/hookify/` — Plugin phức tạp (khi đã hiểu cơ bản)

### Q: Cần biết gì trước khi đọc code?
**A:** Kiến thức cơ bản:
- Git (commit, branch, push, pull request)
- Markdown (heading, code block, link)
- JSON (key-value, array, object)
- Một chút Python hoặc Shell (cho phần hook)

### Q: Mất bao lâu để hiểu toàn bộ dự án?
**A:** 
- Hiểu tổng quan: 1-2 giờ (đọc tài liệu tiếng Việt)
- Hiểu plugin đơn giản: 1 ngày
- Hiểu plugin phức tạp: 2-3 ngày
- Tự tạo plugin: 1 tuần thực hành
