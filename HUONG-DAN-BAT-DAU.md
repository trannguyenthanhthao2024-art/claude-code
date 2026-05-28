# 🚀 Hướng dẫn Bắt đầu cho Người mới

## Claude Code là gì?

Claude Code là **công cụ lập trình AI** chạy trong terminal (cửa sổ dòng lệnh). Bạn gõ yêu cầu bằng ngôn ngữ tự nhiên, Claude Code sẽ:
- Viết code cho bạn
- Giải thích code phức tạp
- Tự động commit, push, tạo PR
- Tìm và sửa bug
- Refactor code

## Cài đặt

### Windows
```powershell
# Mở PowerShell và chạy:
irm https://claude.ai/install.ps1 | iex
```

### MacOS/Linux
```bash
# Mở Terminal và chạy:
curl -fsSL https://claude.ai/install.sh | bash
```

## Sử dụng cơ bản

```bash
# 1. Mở terminal
# 2. Vào thư mục dự án
cd ~/my-project

# 3. Khởi động Claude Code
claude

# 4. Gõ yêu cầu bằng tiếng Anh hoặc tiếng Việt
# Ví dụ:
# "Giải thích file main.py"
# "Tạo function tính tổng mảng"
# "Sửa bug trong file auth.ts"
```

## Các lệnh Slash quan trọng

| Lệnh | Chức năng |
|-------|-----------|
| `/commit` | Tự động commit code với message phù hợp |
| `/commit-push-pr` | Commit + Push + Tạo Pull Request |
| `/code-review` | Tự động review code PR |
| `/feature-dev` | Quy trình phát triển tính năng 7 bước |
| `/bug` | Báo lỗi cho đội phát triển Claude |
| `/help` | Xem trợ giúp |

## Hệ thống Plugin

Plugin = Phần mở rộng thêm tính năng cho Claude Code.

### Cấu trúc một Plugin:
```
ten-plugin/
├── .claude-plugin/
│   └── plugin.json      ← Thông tin mô tả plugin
├── commands/            ← Các lệnh slash (/ten-lenh)
├── agents/              ← AI chuyên biệt
├── skills/              ← Kỹ năng (hướng dẫn cho AI)
├── hooks/               ← Code tự động chạy khi có sự kiện
└── README.md            ← Tài liệu hướng dẫn
```

### Giải thích từng thành phần:

**Commands (Lệnh):**
- File `.md` trong thư mục `commands/`
- Định nghĩa lệnh slash (ví dụ: `/commit`)
- Chứa hướng dẫn cho Claude biết phải làm gì

**Agents (Tác tử AI):**
- File `.md` trong thư mục `agents/`
- AI chuyên biệt cho một nhiệm vụ cụ thể
- Ví dụ: agent review code, agent khám phá codebase

**Skills (Kỹ năng):**
- File `.md` trong thư mục `skills/`
- Hướng dẫn cho Claude biết cách làm việc cụ thể
- Tự động kích hoạt khi phù hợp

**Hooks (Móc sự kiện):**
- Code (thường là Python/Shell) chạy tự động
- Kích hoạt khi sự kiện xảy ra (bắt đầu phiên, trước/sau tool, dừng...)
- Ví dụ: Cảnh báo bảo mật khi viết code nguy hiểm

## Các khái niệm quan trọng

### 1. Frontmatter
Phần metadata ở đầu file Markdown, nằm giữa hai dấu `---`:
```markdown
---
description: Mô tả lệnh
allowed-tools: Bash(git:*)
---
Nội dung chính ở đây...
```

### 2. Hook Types (Loại Hook)
| Loại | Khi nào chạy |
|------|-------------|
| SessionStart | Khi bắt đầu phiên Claude mới |
| Stop | Khi Claude cố thoát phiên |
| PreToolUse | Trước khi Claude dùng công cụ |
| PostToolUse | Sau khi Claude dùng công cụ |

### 3. CLAUDE.md
File quy tắc cho dự án. Claude đọc file này để biết:
- Quy ước code của dự án
- Lệnh build/test
- Quy tắc đặc biệt cần tuân theo

## Bước tiếp theo

1. Đọc `plugins/README.md` để hiểu hệ thống plugin
2. Xem plugin `commit-commands/` - đơn giản nhất, dễ hiểu
3. Xem plugin `explanatory-output-style/` - ví dụ hook đơn giản
4. Thử tạo plugin riêng bằng `/plugin-dev:create-plugin`

## Tài nguyên

- [Tài liệu chính thức](https://code.claude.com/docs/en/overview)
- [Discord cộng đồng](https://anthropic.com/discord)
- [Báo lỗi](https://github.com/anthropics/claude-code/issues)
