# Claude Code Plugins (Hệ thống Phần mở rộng)

<!--
  THUẬT NGỮ:
  - Plugin: Phần mở rộng - module bổ sung tính năng cho ứng dụng chính
  - Slash command: Lệnh bắt đầu bằng dấu "/" (ví dụ: /commit, /code-review)
  - Agent: Tác tử AI - chương trình AI chuyên biệt thực hiện một nhiệm vụ cụ thể
  - Hook: Móc sự kiện - code tự động chạy khi một sự kiện xảy ra
  - MCP Server: Model Context Protocol Server - máy chủ cung cấp công cụ bên ngoài cho AI
  - Workflow: Quy trình làm việc - chuỗi các bước thực hiện một tác vụ
  - Marketplace: Chợ ứng dụng - nơi tải và chia sẻ plugin
-->

Thư mục này chứa các plugin chính thức của Claude Code, mở rộng chức năng thông qua các lệnh tùy chỉnh, agent, và quy trình làm việc. Đây là những ví dụ về khả năng của hệ thống plugin Claude Code — còn nhiều plugin khác có sẵn trên các marketplace cộng đồng.

## Plugin của Claude Code là gì?

<!--
  GIẢI THÍCH ĐƠN GIẢN:
  Hãy tưởng tượng Claude Code như một chiếc điện thoại.
  Plugin giống như các ứng dụng (app) bạn cài thêm vào điện thoại.
  Mỗi plugin thêm một khả năng mới mà Claude Code chưa có sẵn.
  
  Ví dụ thực tế:
  - Plugin "code-review" = Thêm khả năng tự động review code
  - Plugin "commit-commands" = Thêm lệnh nhanh để commit Git
  - Plugin "security-guidance" = Thêm cảnh báo bảo mật khi viết code
-->

Plugin của Claude Code là các phần mở rộng giúp nâng cao Claude Code với các lệnh slash tùy chỉnh, agent chuyên biệt, hook, và MCP server. Plugin có thể được chia sẻ giữa các dự án và đội nhóm, cung cấp công cụ và quy trình làm việc nhất quán.

Tìm hiểu thêm tại [tài liệu chính thức về plugin](https://docs.claude.com/en/docs/claude-code/plugins).

## Các Plugin trong Thư mục này

<!--
  HƯỚNG DẪN ĐỌC BẢNG:
  - Name: Tên plugin (click vào để xem chi tiết)
  - Description: Mô tả chức năng
  - Contents: Nội dung bên trong (lệnh, agent, hook...)
  
  Ký hiệu:
  - /tên-lệnh = Lệnh slash (gõ trong Claude Code để kích hoạt)
  - Agent = AI chuyên biệt xử lý một nhiệm vụ
  - Hook = Code tự động chạy khi sự kiện xảy ra
  - Skill = Kỹ năng - hướng dẫn cho AI biết cách làm việc cụ thể
-->

| Tên | Mô tả | Nội dung |
|-----|--------|----------|
| [agent-sdk-dev](./agent-sdk-dev/) | Bộ công cụ phát triển Agent SDK | **Lệnh:** `/new-sdk-app` - Thiết lập tương tác cho dự án Agent SDK mới<br>**Agent:** `agent-sdk-verifier-py`, `agent-sdk-verifier-ts` - Kiểm tra ứng dụng SDK theo best practices |
| [claude-opus-4-5-migration](./claude-opus-4-5-migration/) | Di chuyển code và prompt từ Sonnet 4.x và Opus 4.1 sang Opus 4.5 | **Kỹ năng:** `claude-opus-4-5-migration` - Tự động di chuyển model string, beta header, và điều chỉnh prompt |
| [code-review](./code-review/) | Review code PR tự động sử dụng nhiều agent chuyên biệt với điểm tin cậy để lọc false positive | **Lệnh:** `/code-review` - Quy trình review PR tự động<br>**Agent:** 5 agent Sonnet song song cho kiểm tra CLAUDE.md, phát hiện bug, ngữ cảnh lịch sử, lịch sử PR, và comment code |
| [commit-commands](./commit-commands/) | Tự động hóa quy trình Git: commit, push, và tạo pull request | **Lệnh:** `/commit`, `/commit-push-pr`, `/clean_gone` - Thao tác Git nhanh gọn |
| [explanatory-output-style](./explanatory-output-style/) | Thêm giải thích về lựa chọn triển khai và mẫu codebase (mô phỏng kiểu output Explanatory đã ngừng) | **Hook:** SessionStart - Thêm ngữ cảnh giáo dục khi bắt đầu phiên làm việc |
| [feature-dev](./feature-dev/) | Quy trình phát triển tính năng toàn diện với 7 giai đoạn có cấu trúc | **Lệnh:** `/feature-dev` - Quy trình phát triển tính năng có hướng dẫn<br>**Agent:** `code-explorer`, `code-architect`, `code-reviewer` - Phân tích codebase, thiết kế kiến trúc, và review chất lượng |
| [frontend-design](./frontend-design/) | Tạo giao diện frontend chất lượng cao, tránh kiểu thiết kế AI generic | **Kỹ năng:** `frontend-design` - Tự động kích hoạt khi làm frontend, hướng dẫn về thiết kế táo bạo, typography, animation |
| [hookify](./hookify/) | Dễ dàng tạo hook tùy chỉnh để ngăn hành vi không mong muốn bằng cách phân tích mẫu hội thoại | **Lệnh:** `/hookify`, `/hookify:list`, `/hookify:configure`, `/hookify:help`<br>**Agent:** `conversation-analyzer` - Phân tích hội thoại tìm hành vi có vấn đề<br>**Kỹ năng:** `writing-rules` - Hướng dẫn cú pháp viết rule |
| [learning-output-style](./learning-output-style/) | Chế độ học tập tương tác, yêu cầu đóng góp code có ý nghĩa tại các điểm quyết định | **Hook:** SessionStart - Khuyến khích người dùng viết code (5-10 dòng) tại điểm quyết định kèm giải thích |
| [plugin-dev](./plugin-dev/) | Bộ công cụ toàn diện để phát triển plugin Claude Code với 7 kỹ năng chuyên gia | **Lệnh:** `/plugin-dev:create-plugin` - Quy trình 8 giai đoạn để xây dựng plugin<br>**Agent:** `agent-creator`, `plugin-validator`, `skill-reviewer`<br>**Kỹ năng:** Phát triển hook, tích hợp MCP, cấu trúc plugin, cài đặt, lệnh, agent, và kỹ năng |
| [pr-review-toolkit](./pr-review-toolkit/) | Bộ agent review PR chuyên về comment, test, xử lý lỗi, thiết kế type, chất lượng code | **Lệnh:** `/pr-review-toolkit:review-pr` - Chạy với các khía cạnh review tùy chọn (comments, tests, errors, types, code, simplify, all)<br>**Agent:** `comment-analyzer`, `pr-test-analyzer`, `silent-failure-hunter`, `type-design-analyzer`, `code-reviewer`, `code-simplifier` |
| [ralph-wiggum](./ralph-wiggum/) | Vòng lặp AI tự tham chiếu cho phát triển lặp đi lặp lại. Claude làm cùng một tác vụ nhiều lần đến khi hoàn thành | **Lệnh:** `/ralph-loop`, `/cancel-ralph` - Bắt đầu/dừng vòng lặp tự động<br>**Hook:** Stop - Chặn thoát để tiếp tục lặp |
| [security-guidance](./security-guidance/) | Hook nhắc nhở bảo mật, cảnh báo vấn đề bảo mật khi chỉnh sửa file | **Hook:** PreToolUse - Giám sát 9 mẫu bảo mật bao gồm command injection, XSS, eval, HTML nguy hiểm, pickle deserialization, và os.system |

## Cài đặt

<!--
  HƯỚNG DẪN TỪNG BƯỚC CHO NGƯỜI MỚI:
  1. Trước tiên bạn cần cài Claude Code (công cụ chính)
  2. Sau đó mở terminal trong thư mục dự án
  3. Chạy lệnh "claude" để khởi động
  4. Dùng lệnh /plugin để cài thêm plugin
  
  Lưu ý: Các plugin trong thư mục này đã có sẵn, không cần cài riêng.
-->

Các plugin này đã được bao gồm trong kho mã nguồn Claude Code. Để sử dụng chúng trong dự án của bạn:

1. Cài đặt Claude Code toàn cục (global):
```bash
npm install -g @anthropic-ai/claude-code
```

2. Mở terminal, vào thư mục dự án và chạy Claude Code:
```bash
claude
```

3. Sử dụng lệnh `/plugin` để cài plugin từ marketplace, hoặc cấu hình trong file `.claude/settings.json` của dự án.

Để biết chi tiết về cài đặt và cấu hình plugin, xem [tài liệu chính thức](https://docs.claude.com/en/docs/claude-code/plugins).

## Cấu trúc Plugin

<!--
  GIẢI THÍCH CẤU TRÚC:
  Mỗi plugin là một thư mục với cấu trúc cố định.
  Giống như mỗi ứng dụng Android cần có file AndroidManifest.xml,
  mỗi plugin Claude Code cần có file plugin.json.
  
  Các thư mục con là TÙY CHỌN - không bắt buộc phải có tất cả.
  Plugin đơn giản có thể chỉ cần plugin.json + 1 file command.
-->

Mỗi plugin tuân theo cấu trúc plugin chuẩn của Claude Code:

```
ten-plugin/
├── .claude-plugin/
│   └── plugin.json          # Metadata plugin (thông tin mô tả plugin)
├── commands/                # Các lệnh slash (tùy chọn)
├── agents/                  # Các agent chuyên biệt (tùy chọn)
├── skills/                  # Các kỹ năng của Agent (tùy chọn)
├── hooks/                   # Bộ xử lý sự kiện (tùy chọn)
├── .mcp.json                # Cấu hình công cụ bên ngoài (tùy chọn)
└── README.md                # Tài liệu hướng dẫn plugin
```

## Đóng góp

Khi thêm plugin mới vào thư mục này:

1. Tuân theo cấu trúc plugin chuẩn
2. Bao gồm file README.md đầy đủ
3. Thêm metadata plugin trong `.claude-plugin/plugin.json`
4. Ghi tài liệu cho tất cả lệnh và agent
5. Cung cấp ví dụ sử dụng

## Tìm hiểu thêm

- [Tài liệu Claude Code](https://docs.claude.com/en/docs/claude-code/overview)
- [Tài liệu Hệ thống Plugin](https://docs.claude.com/en/docs/claude-code/plugins)
- [Tài liệu Agent SDK](https://docs.claude.com/en/api/agent-sdk/overview)
