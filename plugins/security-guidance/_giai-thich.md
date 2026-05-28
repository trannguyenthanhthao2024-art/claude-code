# 🔒 Giải thích Plugin Security Guidance cho Người mới

## Tổng quan kiến trúc

Plugin này là plugin PHỨC TẠP NHẤT trong dự án (11 file Python).
Nó hoạt động như "vệ sĩ bảo mật" tự động cho code.

## Cấu trúc file

```
security-guidance/
├── hooks/
│   ├── hooks.json                 ← Đăng ký hook (sự kiện nào → chạy gì)
│   ├── security_reminder_hook.py  ← FILE CHÍNH: Xử lý tất cả sự kiện
│   ├── _base.py                   ← Tiện ích cơ bản (logging, metrics)
│   ├── patterns.py                ← 25+ mẫu regex phát hiện code nguy hiểm
│   ├── session_state.py           ← Quản lý trạng thái phiên (lưu/đọc state)
│   ├── diffstate.py               ← Quản lý baseline Git (biết code nào mới)
│   ├── gitutil.py                 ← Tiện ích Git (diff, blame, status)
│   ├── llm.py                     ← Gọi API Claude để review code
│   ├── review_api.py              ← API cho agentic review
│   ├── extensibility.py           ← Cho phép thêm rule tùy chỉnh
│   ├── ensure_agent_sdk.py        ← Đảm bảo Agent SDK có sẵn
│   └── sg-python.sh               ← Script tìm Python trên hệ thống
└── README.md
```

## Luồng hoạt động

### Lớp 1: Pattern Matching (Mỗi khi ghi file)

```
Claude ghi file (Edit/Write)
    │
    ▼
PostToolUse hook kích hoạt
    │
    ▼
security_reminder_hook.py chạy
    │
    ▼
Đọc nội dung file mới ghi
    │
    ▼
So khớp với 25+ regex pattern trong patterns.py
    │
    ▼
Nếu khớp → Trả về cảnh báo (ví dụ: "⚠️ eval() nguy hiểm!")
Nếu không → Cho phép tiếp tục
```

### Lớp 2: LLM Diff Review (Khi Claude dừng)

```
Claude hoàn thành lượt làm việc (Stop)
    │
    ▼
Stop hook kích hoạt
    │
    ▼
Lấy baseline SHA (lưu từ UserPromptSubmit)
    │
    ▼
Chạy git diff baseline..HEAD
    │
    ▼
Gửi diff cho Claude Opus 4.7 review
    │
    ▼
Nếu có lỗ hổng nghiêm trọng:
  → Exit code 2 (buộc Claude tiếp tục sửa)
Nếu không:
  → Cho phép dừng bình thường
```

### Lớp 3: Agentic Commit Review (Khi git commit)

```
Claude chạy "git commit"
    │
    ▼
PostToolUse[Bash] hook kích hoạt
    │
    ▼
Phát hiện đây là lệnh git commit
    │
    ▼
Khởi chạy Agent SDK reviewer
    │
    ▼
Agent đọc file liên quan (Read/Grep/Glob)
    │
    ▼
Truy vết data flow xuyên codebase
    │
    ▼
Báo cáo lỗ hổng đa file (nếu có)
```

## Các mẫu bảo mật (patterns.py)

File `patterns.py` chứa 25+ mẫu regex phát hiện code nguy hiểm:

| # | Tên rule | Phát hiện gì |
|---|----------|-------------|
| 1 | github_actions_workflow | Command injection trong GitHub Actions |
| 2 | child_process_exec | exec() trong Node.js (command injection) |
| 3 | new_function_injection | new Function() với string interpolation |
| 4 | eval_injection | eval() - thực thi code tùy ý |
| 5 | react_dangerously_set_html | dangerouslySetInnerHTML (XSS) |
| 6 | document_write_xss | document.write() (XSS) |
| 7 | innerHTML_xss | innerHTML = ... (XSS) |
| 8 | pickle_deserialization | pickle.load() (thực thi code tùy ý) |
| 9 | os_system_injection | os.system() (command injection) |
| 10 | python_subprocess_shell | subprocess(shell=True) (command injection) |
| 11 | go_exec_shell_injection | exec.Command("sh"...) trong Go |
| 12 | unsafe_yaml_load | yaml.load() không an toàn |
| 13 | node_createcipher_no_iv | crypto.createCipher (mã hóa yếu) |
| 14 | aes_ecb_mode | AES ECB mode (mã hóa yếu) |
| 15 | tls_verification_disabled | Tắt xác minh TLS (MITM) |
| ... | ... | ... |

## Khái niệm quan trọng

### Git Baseline
- Khi bạn gửi prompt → plugin lưu SHA hiện tại (baseline)
- Khi Claude dừng → plugin diff từ baseline đến hiện tại
- Chỉ review code Claude VỪA VIẾT (không phải code cũ)

### Exit Code 2
- Trong Claude Code, exit(2) = "buộc tiếp tục"
- Khi review tìm lỗ hổng → exit(2) → Claude phải sửa trước khi dừng

### Rate Limiting
- Giới hạn số lần review LLM (tránh tốn tiền API)
- Mặc định: 20 review/giờ cho commit
- Mặc định: 3 lần Stop hook/lượt

## Tại sao plugin này quan trọng?

1. **Phòng ngừa**: Bắt lỗi bảo mật TRƯỚC khi code được commit
2. **Giáo dục**: Mỗi cảnh báo giải thích TẠI SAO code nguy hiểm
3. **Tự động**: Không cần nhớ kiểm tra thủ công
4. **Đa lớp**: Pattern nhanh + LLM thông minh + Agent sâu
