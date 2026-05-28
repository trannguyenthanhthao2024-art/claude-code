# Plugin Development Toolkit (Bộ công cụ Phát triển Plugin)

<!--
  THUẬT NGỮ:
  - Toolkit: Bộ công cụ - tập hợp công cụ cho một mục đích
  - Skill: Kỹ năng - hướng dẫn chuyên biệt cho Claude
  - MCP: Model Context Protocol - giao thức kết nối AI với công cụ bên ngoài
  - Manifest: File khai báo - mô tả thông tin plugin (plugin.json)
  - Marketplace: Chợ ứng dụng - nơi phân phối plugin
  - Progressive Disclosure: Tiết lộ dần - hiển thị thông tin từ đơn giản đến phức tạp
  - Frontmatter: Metadata ở đầu file Markdown (giữa ---)
  
  GIẢI THÍCH TỔNG QUAN:
  Plugin này giúp bạn TẠO PLUGIN MỚI cho Claude Code.
  Nó giống như "plugin để tạo plugin" - meta!
  
  Có 7 kỹ năng chuyên biệt hướng dẫn từng khía cạnh:
  1. Cách tạo hook
  2. Cách tích hợp MCP
  3. Cách tổ chức cấu trúc plugin
  4. Cách cấu hình settings
  5. Cách tạo lệnh slash
  6. Cách tạo agent
  7. Cách tạo skill
  
  Và 1 lệnh /plugin-dev:create-plugin hướng dẫn qua 8 giai đoạn
  để tạo plugin hoàn chỉnh từ đầu.
-->

Bộ công cụ toàn diện để phát triển plugin Claude Code với hướng dẫn chuyên gia về hook, tích hợp MCP, cấu trúc plugin, và phát hành marketplace.

## Tổng quan

Bộ công cụ plugin-dev cung cấp 7 kỹ năng chuyên biệt giúp bạn xây dựng plugin Claude Code chất lượng cao:

1. **Hook Development** - API hook nâng cao và tự động hóa dựa trên sự kiện
2. **MCP Integration** - Tích hợp server Model Context Protocol
3. **Plugin Structure** - Tổ chức plugin và cấu hình manifest
4. **Plugin Settings** - Mẫu cấu hình dùng file .claude/plugin-name.local.md
5. **Command Development** - Tạo lệnh slash với frontmatter và tham số
6. **Agent Development** - Tạo agent tự hành với hỗ trợ AI
7. **Skill Development** - Tạo skill với progressive disclosure và trigger mạnh

## Lệnh Quy trình có Hướng dẫn

### /plugin-dev:create-plugin

Lệnh quy trình end-to-end toàn diện để tạo plugin từ đầu.

**Quy trình 8 Giai đoạn:**
1. **Khám phá** - Hiểu mục đích và yêu cầu plugin
2. **Lập kế hoạch Component** - Xác định skill, command, agent, hook, MCP cần thiết
3. **Thiết kế Chi tiết** - Chỉ định từng component và giải quyết mơ hồ
4. **Tạo Cấu trúc** - Thiết lập thư mục và manifest
5. **Triển khai Component** - Tạo từng component với hỗ trợ AI
6. **Xác nhận** - Chạy plugin-validator và kiểm tra component
7. **Test** - Xác minh plugin hoạt động trong Claude Code
8. **Tài liệu** - Hoàn thiện README và chuẩn bị phân phối

**Cách dùng:**
```bash
/plugin-dev:create-plugin [mô tả tùy chọn]

# Ví dụ:
/plugin-dev:create-plugin
/plugin-dev:create-plugin Plugin quản lý database migration
```

## Agent

### agent-creator
Tạo agent mới với hỗ trợ AI - sinh system prompt và cấu hình.

### plugin-validator
Kiểm tra plugin có đúng cấu trúc và best practices không.

### skill-reviewer
Review skill đã viết, đề xuất cải thiện.

## Cấu trúc Skills

```
skills/
├── hook-development/      ← Hướng dẫn tạo hook (sự kiện, handler)
├── mcp-integration/       ← Hướng dẫn tích hợp MCP server
├── plugin-structure/      ← Hướng dẫn tổ chức thư mục plugin
├── plugin-settings/       ← Hướng dẫn cấu hình settings
├── command-development/   ← Hướng dẫn tạo lệnh slash
├── agent-development/     ← Hướng dẫn tạo agent
└── skill-development/     ← Hướng dẫn tạo skill
```

## Khi nào nên dùng

- Khi bạn muốn tạo plugin mới cho Claude Code
- Khi cần hướng dẫn về cấu trúc plugin đúng chuẩn
- Khi muốn tạo hook, command, agent, hoặc skill
- Khi cần validate plugin trước khi phát hành

## Tác giả

Daisy Hollman (daisy@anthropic.com)

## Phiên bản

0.1.0
