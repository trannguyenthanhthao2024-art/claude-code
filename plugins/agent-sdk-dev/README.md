# Plugin Agent SDK Development (Phát triển Agent SDK)

<!--
  THUẬT NGỮ:
  - SDK: Software Development Kit - Bộ công cụ phát triển phần mềm
  - Agent SDK: Bộ công cụ để tạo AI agent (chương trình AI tự hành)
  - Scaffolding: Tạo khung dự án - sinh ra cấu trúc file/thư mục ban đầu
  - Verification: Kiểm tra xác nhận - đảm bảo code đúng chuẩn
  - Best Practices: Thực hành tốt nhất - cách làm được khuyến nghị
  - Virtual Environment: Môi trường ảo Python - cách ly dependencies giữa các dự án
  - Type Checking: Kiểm tra kiểu dữ liệu - đảm bảo biến đúng kiểu
  
  GIẢI THÍCH TỔNG QUAN:
  Plugin này giúp bạn TẠO ứng dụng AI Agent từ đầu:
  1. Hỏi bạn muốn dùng ngôn ngữ gì (Python/TypeScript)
  2. Tạo toàn bộ cấu trúc dự án
  3. Cài đặt SDK phiên bản mới nhất
  4. Tạo code mẫu hoạt động được
  5. Kiểm tra xem mọi thứ đã đúng chưa
  
  Ví dụ: Bạn muốn tạo chatbot hỗ trợ khách hàng
  → Gõ /new-sdk-app customer-support-bot
  → Plugin tạo toàn bộ dự án sẵn sàng chạy!
-->

Plugin toàn diện để tạo và kiểm tra ứng dụng Claude Agent SDK bằng Python và TypeScript.

## Tổng quan

Plugin Agent SDK Development đơn giản hóa toàn bộ vòng đời xây dựng ứng dụng Agent SDK, từ tạo khung ban đầu đến kiểm tra theo best practices. Nó giúp bạn nhanh chóng bắt đầu dự án mới với phiên bản SDK mới nhất và đảm bảo ứng dụng tuân theo pattern tài liệu chính thức.

## Tính năng

### Lệnh: `/new-sdk-app`

Lệnh tương tác hướng dẫn bạn tạo ứng dụng Claude Agent SDK mới.

**Cách hoạt động:**
- Hỏi câu hỏi làm rõ về dự án (ngôn ngữ, tên, loại agent, điểm bắt đầu)
- Kiểm tra và cài phiên bản SDK mới nhất
- Tạo tất cả file dự án và cấu hình cần thiết
- Thiết lập file môi trường (.env.example, .gitignore)
- Cung cấp ví dụ hoạt động phù hợp use case
- Chạy kiểm tra kiểu (TypeScript) hoặc kiểm tra cú pháp (Python)
- Tự động xác minh thiết lập bằng agent verifier phù hợp

**Cách dùng:**
```bash
/new-sdk-app ten-du-an
```

Lệnh sẽ hỏi bạn:
1. Chọn ngôn ngữ (TypeScript hoặc Python)
2. Tên dự án (nếu chưa cung cấp)
3. Loại agent (coding, business, custom)
4. Điểm bắt đầu (tối thiểu, cơ bản, hoặc ví dụ cụ thể)
5. Công cụ ưa thích (npm/yarn/pnpm hoặc pip/poetry)

### Agent: `agent-sdk-verifier-py`

Kiểm tra kỹ lưỡng ứng dụng Python Agent SDK về thiết lập đúng và best practices.

**Kiểm tra:**
- Cài đặt SDK và phiên bản
- Thiết lập môi trường Python
- Sử dụng SDK đúng pattern
- Khởi tạo và cấu hình agent
- Môi trường và bảo mật (.env, API key)
- Xử lý lỗi và chức năng
- Tài liệu đầy đủ

### Agent: `agent-sdk-verifier-ts`

Kiểm tra kỹ lưỡng ứng dụng TypeScript Agent SDK.

**Kiểm tra bổ sung:**
- Cấu hình TypeScript (tsconfig.json)
- An toàn kiểu dữ liệu và import
- Script build và chạy

## Quy trình ví dụ

1. **Tạo dự án mới:**
```bash
/new-sdk-app code-reviewer-agent
```

2. **Trả lời câu hỏi:**
```
Ngôn ngữ: TypeScript
Loại agent: Coding agent (code review)
Điểm bắt đầu: Agent cơ bản với tính năng phổ biến
```

3. **Xác minh tự động** - Lệnh tự chạy verifier

4. **Bắt đầu phát triển:**
```bash
echo "ANTHROPIC_API_KEY=key_cua_ban" > .env
npm start
```

## Tài nguyên

- [Tổng quan Agent SDK](https://docs.claude.com/en/api/agent-sdk/overview)
- [TypeScript SDK](https://docs.claude.com/en/api/agent-sdk/typescript)
- [Python SDK](https://docs.claude.com/en/api/agent-sdk/python)

## Tác giả

Ashwin Bhat (ashwin@anthropic.com)

## Phiên bản

1.0.0
