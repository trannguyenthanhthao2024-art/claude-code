# 🏗️ Kiến trúc Dự án Claude Code

## Tổng quan

Dự án này **KHÔNG** chứa mã nguồn chính của Claude Code (phần đó là closed-source). Thay vào đó, đây là **hệ sinh thái plugin** và **tài nguyên cộng đồng**.

```
┌─────────────────────────────────────────────────────────┐
│                    Claude Code CLI                        │
│              (Binary đã biên dịch, closed-source)         │
│                                                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐              │
│  │ Terminal  │  │   IDE    │  │  GitHub  │              │
│  │ Interface │  │Extension │  │   Bot    │              │
│  └──────────┘  └──────────┘  └──────────┘              │
└─────────────────────────┬───────────────────────────────┘
                          │
                          │ Tải và sử dụng
                          ▼
┌─────────────────────────────────────────────────────────┐
│              Repository này (Open Source)                 │
│                                                          │
│  ┌─────────────────────────────────────────────────┐    │
│  │                 13 Plugins                        │    │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐          │    │
│  │  │Commands │ │ Agents  │ │  Hooks  │          │    │
│  │  │  (.md)  │ │  (.md)  │ │(.py/.sh)│          │    │
│  │  └─────────┘ └─────────┘ └─────────┘          │    │
│  └─────────────────────────────────────────────────┘    │
│                                                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐              │
│  │ Examples │  │ Scripts  │  │  CI/CD   │              │
│  │(configs) │  │(GitHub)  │  │(Actions) │              │
│  └──────────┘  └──────────┘  └──────────┘              │
└─────────────────────────────────────────────────────────┘
```

## Cấu trúc thư mục chi tiết

```
claude-code/
│
├── 📄 README.md              ← Trang chủ dự án
├── 📄 SECURITY.md            ← Chính sách bảo mật
├── 📄 CHANGELOG.md           ← Nhật ký thay đổi phiên bản
├── 📄 LICENSE.md             ← Giấy phép sử dụng
│
├── 📁 plugins/               ← TRỌNG TÂM: 13 plugin chính thức
│   ├── 📁 commit-commands/       ← Tự động hóa Git
│   ├── 📁 code-review/          ← Review code tự động
│   ├── 📁 feature-dev/          ← Quy trình phát triển tính năng
│   ├── 📁 hookify/              ← Tạo hook tùy chỉnh (phức tạp nhất)
│   ├── 📁 security-guidance/    ← Cảnh báo bảo mật
│   ├── 📁 plugin-dev/           ← Phát triển plugin
│   ├── 📁 pr-review-toolkit/    ← Review PR chuyên sâu
│   ├── 📁 agent-sdk-dev/        ← Phát triển Agent SDK
│   ├── 📁 ralph-wiggum/         ← Vòng lặp AI
│   ├── 📁 frontend-design/      ← Thiết kế giao diện
│   ├── 📁 explanatory-output-style/  ← Chế độ giải thích
│   ├── 📁 learning-output-style/     ← Chế độ học tập
│   └── 📁 claude-opus-4-5-migration/ ← Di chuyển model
│
├── 📁 examples/              ← Ví dụ cấu hình
│   ├── 📁 hooks/                 ← Ví dụ hook Python
│   ├── 📁 mdm/                   ← Cấu hình quản lý thiết bị doanh nghiệp
│   └── 📁 settings/              ← Ví dụ cài đặt (lax, strict, sandbox)
│
├── 📁 scripts/               ← Script tự động hóa GitHub
│   ├── *.ts                      ← TypeScript (quản lý issue)
│   └── *.sh                      ← Shell (tiện ích)
│
├── 📁 .github/               ← GitHub Actions & Templates
│   ├── 📁 workflows/            ← 12 workflow CI/CD
│   └── 📁 ISSUE_TEMPLATE/       ← 5 mẫu tạo issue
│
├── 📁 .claude/               ← Lệnh tùy chỉnh cho repo này
│   └── 📁 commands/             ← 3 lệnh slash nội bộ
│
└── 📁 .devcontainer/         ← Cấu hình Dev Container
```

## Kiến trúc Plugin

### Mỗi plugin là một đơn vị độc lập:

```
plugin-name/
│
├── .claude-plugin/
│   └── plugin.json           ← MANIFEST: Tên, mô tả, phiên bản, tác giả
│                                (Giống package.json cho npm package)
│
├── commands/                 ← LỆNH SLASH
│   └── ten-lenh.md           ← Mỗi file = 1 lệnh (ví dụ: /commit)
│                                Frontmatter: allowed-tools, description
│                                Body: Hướng dẫn cho Claude
│
├── agents/                   ← AGENT CHUYÊN BIỆT
│   └── ten-agent.md          ← Mỗi file = 1 agent
│                                Frontmatter: name, description, model
│                                Body: System prompt cho agent
│
├── skills/                   ← KỸ NĂNG
│   └── ten-skill/            ← Thư mục chứa file kỹ năng
│       └── ten-skill.md      ← Hướng dẫn tự động kích hoạt
│
├── hooks/                    ← MÓC SỰ KIỆN
│   ├── hooks.json            ← Đăng ký hook (loại sự kiện + lệnh chạy)
│   └── handler.py/.sh        ← Code xử lý khi sự kiện xảy ra
│
└── README.md                 ← Tài liệu hướng dẫn
```

## Luồng hoạt động

### Khi người dùng gõ lệnh slash:

```
Người dùng gõ: /commit
        │
        ▼
┌─────────────────────┐
│ Claude Code đọc     │
│ commands/commit.md  │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│ Chạy lệnh trong     │
│ frontmatter (!`...`) │
│ để lấy context      │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│ Claude thực hiện    │
│ nhiệm vụ theo      │
│ hướng dẫn trong    │
│ body của file      │
└─────────────────────┘
```

### Khi hook kích hoạt:

```
Sự kiện xảy ra (ví dụ: SessionStart)
        │
        ▼
┌─────────────────────┐
│ Claude Code đọc     │
│ hooks/hooks.json    │
│ Tìm hook phù hợp   │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│ Chạy script handler │
│ (Python hoặc Shell) │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│ Script trả về JSON  │
│ với hướng dẫn bổ    │
│ sung cho Claude     │
└─────────────────────┘
```

## Ngôn ngữ sử dụng

| Ngôn ngữ | Mục đích | Số file |
|-----------|----------|---------|
| Markdown | Định nghĩa commands, agents, skills, tài liệu | ~102 |
| JSON | Manifest plugin, cấu hình hook, settings | ~27 |
| Python | Handler cho hook (xử lý sự kiện) | ~21 |
| Shell/Bash | Script tiện ích, handler đơn giản | ~19 |
| YAML | GitHub Actions workflows | ~17 |
| TypeScript | Script quản lý issue GitHub | ~5 |

## Độ phức tạp các Plugin

### Đơn giản (chỉ Markdown):
- `commit-commands` - 3 file command
- `frontend-design` - 1 file skill
- `claude-opus-4-5-migration` - 1 file skill

### Trung bình (Markdown + JSON):
- `code-review` - 1 command phức tạp
- `feature-dev` - 1 command + 3 agents
- `pr-review-toolkit` - 1 command + 6 agents

### Phức tạp (có code Python/Shell):
- `hookify` - Python engine + matchers + hooks
- `security-guidance` - 11 file Python
- `ralph-wiggum` - Shell scripts + hooks

## Điểm khác biệt với dự án thông thường

| Dự án thông thường | Dự án này |
|-------------------|-----------|
| Có package.json, build system | Không có build system |
| Code chạy trực tiếp | Plugin được Claude Code tải |
| Entry point rõ ràng (main.ts) | Entry point là plugin.json |
| Test với Jest/Mocha | Không có test framework |
| Deploy lên server | Cài vào Claude Code |

## Cách đọc code hiệu quả

1. **Bắt đầu từ plugin.json** → Hiểu plugin làm gì
2. **Đọc README.md** → Hiểu cách sử dụng
3. **Đọc commands/*.md** → Hiểu lệnh slash hoạt động thế nào
4. **Đọc agents/*.md** → Hiểu agent được hướng dẫn ra sao
5. **Đọc hooks/** → Hiểu sự kiện được xử lý thế nào
