# security-guidance (Hướng dẫn Bảo mật)

<!--
  THUẬT NGỮ:
  - Security Review: Kiểm tra bảo mật - tìm lỗ hổng trong code
  - Pattern: Mẫu - regex tìm code nguy hiểm
  - LLM: Large Language Model - model AI lớn
  - Diff: Sự khác biệt giữa 2 phiên bản code
  - Injection: Tiêm mã - kẻ tấn công chèn code độc vào input
  - XSS: Cross-Site Scripting - tấn công chèn script vào web
  - SSRF: Server-Side Request Forgery - giả mạo request từ server
  - IDOR: Insecure Direct Object Reference - truy cập trực tiếp đối tượng không an toàn
  - Hardcoded Secret: Bí mật ghi cứng trong code (API key, password...)
  - Deserialization: Giải tuần tự hóa - chuyển dữ liệu thành đối tượng (nguy hiểm nếu dữ liệu không tin cậy)
  
  GIẢI THÍCH TỔNG QUAN:
  Plugin này là "vệ sĩ bảo mật" cho code bạn viết.
  Nó có 3 LỚP BẢO VỆ:
  
  Lớp 1 (Nhanh): Regex pattern
  → Mỗi khi Claude ghi file, kiểm tra ngay bằng regex
  → Phát hiện: eval(), pickle.load(), innerHTML, os.system()...
  → Tốc độ: Tức thì (< 1ms)
  
  Lớp 2 (Thông minh): LLM review diff
  → Khi Claude xong một lượt, gửi diff cho AI khác review
  → Phát hiện: Logic lỗi, auth bypass, SSRF phức tạp...
  → Tốc độ: 2-5 giây
  
  Lớp 3 (Sâu): Agentic commit review
  → Khi git commit, AI đọc file liên quan để truy vết data flow
  → Phát hiện: Lỗ hổng đa file, IDOR, auth bypass xuyên module
  → Tốc độ: 10-30 giây
-->

Review bảo mật cho code do Claude tạo. Ba lớp bảo vệ:

1. **Cảnh báo pattern** — kiểm tra regex tức thì trên `Edit`/`Write` cho ~25 mẫu nguy hiểm (`yaml.load`, `torch.load(weights_only=False)`, `pickle.load` trên dữ liệu không tin cậy, `innerHTML` thô, secret hardcode...).
2. **Review diff bằng LLM** — khi Claude xong một lượt, plugin gửi diff cho LLM nhanh (Opus 4.7 mặc định) và đưa phát hiện nghiêm trọng lại cho Claude để sửa trước khi bạn thấy response.
3. **Review commit agentic** — khi `git commit`, reviewer dùng SDK đọc file liên quan (`Read`/`Grep`/`Glob`) để truy vết data flow xuyên codebase, bắt lỗ hổng đa file mà pattern matching bỏ sót (IDOR, auth bypass, SSRF xuyên file).

## Cài đặt

```
/plugin install security-guidance@claude-plugins-official
```

## Yêu cầu

- Claude Code CLI ≥ v2.1.144
- Python 3.8+ trên `PATH`
- Đường dẫn API hoạt động (subscription, API key, hoặc cấu hình 3P provider)

## Cấu hình

Tất cả cấu hình qua biến môi trường. Không cần thiết lập gì cho hành vi mặc định.

### Bật/tắt các lớp

| Biến | Mặc định | Chức năng |
|------|----------|-----------|
| `SECURITY_GUIDANCE_DISABLE=1` | tắt | Kill switch — tắt toàn bộ plugin |
| `ENABLE_PATTERN_RULES=0` | bật | Tắt lớp 1 (cảnh báo regex pattern) |
| `ENABLE_CODE_SECURITY_REVIEW=0` | bật | Tắt tất cả review LLM |
| `ENABLE_STOP_REVIEW=0` | bật | Tắt chỉ review diff khi Stop |
| `ENABLE_COMMIT_REVIEW=0` | bật | Tắt lớp 3 (review commit agentic) |

## Chính sách riêng tổ chức

Tạo file `claude-security-guidance.md` trong:
- `~/.claude/` — quy tắc toàn user
- `<project>/.claude/` — quy tắc dự án (commit vào repo)
- `<project>/.claude/...local.md` — ghi đè local (gitignore)

## Giới hạn

Đây là công cụ hỗ trợ best-effort, KHÔNG phải đảm bảo. Xem phát hiện như gợi ý, không thay thế cho review code bởi người, SAST/DAST, quét dependency, hoặc pen-testing.

## Tác giả

David Dworken (dworken@anthropic.com)
