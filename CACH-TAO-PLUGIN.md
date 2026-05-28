# 🔌 Hướng dẫn Tạo Plugin Claude Code

## Plugin đơn giản nhất

Một plugin tối thiểu chỉ cần 2 file:

```
my-plugin/
├── .claude-plugin/
│   └── plugin.json      ← Bắt buộc: Thông tin plugin
└── commands/
    └── hello.md         ← Ít nhất 1 thành phần (command/agent/skill/hook)
```

## Bước 1: Tạo plugin.json

```json
{
  "name": "my-first-plugin",
  "version": "1.0.0",
  "description": "Plugin đầu tiên của tôi - chào hỏi người dùng",
  "author": {
    "name": "Tên bạn",
    "email": "email@example.com"
  }
}
```

## Bước 2: Tạo lệnh slash đơn giản

File `commands/hello.md`:

```markdown
---
description: Chào hỏi người dùng
---

Hãy chào người dùng một cách thân thiện bằng tiếng Việt.
Hỏi họ hôm nay cần giúp gì.
```

**Giải thích:**
- `---` ... `---` = Frontmatter (metadata)
- `description` = Mô tả hiển thị trong danh sách lệnh
- Phần body = Hướng dẫn cho Claude khi lệnh được gọi

## Bước 3: Test plugin

```bash
# Mở Claude Code trong thư mục chứa plugin
claude

# Gõ lệnh
/hello
```

---

## Ví dụ nâng cao: Plugin với Hook

### Cấu trúc:
```
security-check/
├── .claude-plugin/
│   └── plugin.json
└── hooks/
    ├── hooks.json           ← Đăng ký hook
    └── check-secrets.sh     ← Script xử lý
```

### hooks.json:
```json
{
  "hooks": {
    "PreToolUse": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "${CLAUDE_PLUGIN_ROOT}/hooks/check-secrets.sh"
          }
        ]
      }
    ]
  }
}
```

### check-secrets.sh:
```bash
#!/bin/bash
# Đọc input từ stdin
INPUT=$(cat)

# Kiểm tra xem có API key hardcode không
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')
CONTENT=$(echo "$INPUT" | jq -r '.tool_input.content // .tool_input.new_string // empty')

if echo "$CONTENT" | grep -qE 'AKIA[0-9A-Z]{16}|sk-[a-zA-Z0-9]{48}'; then
  # Phát hiện secret → cảnh báo
  echo '{"systemMessage": "⚠️ Phát hiện API key hardcode! Dùng biến môi trường thay thế."}'
else
  # Không có vấn đề → cho phép
  echo '{}'
fi
```

---

## Ví dụ: Plugin với Agent

### Cấu trúc:
```
code-explainer/
├── .claude-plugin/
│   └── plugin.json
└── agents/
    └── explain-code.md
```

### agents/explain-code.md:
```markdown
---
name: explain-code
description: Giải thích code chi tiết cho người mới học
model: sonnet
---

Bạn là giáo viên lập trình kiên nhẫn. Khi được yêu cầu giải thích code:

1. Đọc toàn bộ code được chỉ định
2. Giải thích MỤC ĐÍCH tổng thể (1-2 câu)
3. Giải thích TỪNG PHẦN:
   - Dòng/block nào làm gì
   - Tại sao viết như vậy
   - Có cách nào khác không
4. Tóm tắt luồng hoạt động

Dùng ngôn ngữ đơn giản, tránh thuật ngữ phức tạp.
Cho ví dụ cụ thể khi giải thích khái niệm trừu tượng.
```

---

## Ví dụ: Plugin với Skill

### Cấu trúc:
```
vietnamese-coding/
├── .claude-plugin/
│   └── plugin.json
└── skills/
    └── vietnamese-coding/
        └── vietnamese-coding.md
```

### skills/vietnamese-coding/vietnamese-coding.md:
```markdown
---
name: vietnamese-coding
description: Viết comment và tài liệu bằng tiếng Việt
globs: "**/*.{py,ts,js}"
---

Khi viết hoặc chỉnh sửa code:
- Viết TẤT CẢ comment bằng tiếng Việt
- Viết docstring/JSDoc bằng tiếng Việt
- Giữ nguyên tên biến/hàm bằng tiếng Anh
- Thêm ghi chú giải thích cho logic phức tạp
```

---

## Tóm tắt các loại thành phần

| Thành phần | Thư mục | Định dạng | Khi nào dùng |
|-----------|---------|-----------|-------------|
| Command | `commands/` | Markdown | Tạo lệnh slash (/ten-lenh) |
| Agent | `agents/` | Markdown | Tạo AI chuyên biệt cho nhiệm vụ cụ thể |
| Skill | `skills/` | Markdown | Hướng dẫn tự động kích hoạt theo file pattern |
| Hook | `hooks/` | JSON + Script | Code chạy tự động khi sự kiện xảy ra |

## Mẹo

1. **Bắt đầu đơn giản**: Tạo 1 command trước, phức tạp hóa sau
2. **Dùng /plugin-dev:create-plugin**: Plugin hỗ trợ tạo plugin!
3. **Xem ví dụ**: Đọc plugin `commit-commands` (đơn giản nhất)
4. **Test thường xuyên**: Mỗi khi thêm thành phần, test ngay
5. **Đọc tài liệu**: https://docs.claude.com/en/docs/claude-code/plugins
