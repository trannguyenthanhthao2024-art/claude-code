# Claude Code

<!--
  THUẬT NGỮ QUAN TRỌNG:
  - Agentic coding tool: Công cụ lập trình có khả năng tự hành động (AI tự thực hiện tác vụ)
  - Terminal: Cửa sổ dòng lệnh (nơi gõ lệnh trực tiếp)
  - Codebase: Toàn bộ mã nguồn của dự án
  - Natural language: Ngôn ngữ tự nhiên (tiếng người, không phải code)
  - IDE: Môi trường phát triển tích hợp (ví dụ: VS Code, IntelliJ)
-->

![](https://img.shields.io/badge/Node.js-18%2B-brightgreen?style=flat-square) [![npm]](https://www.npmjs.com/package/@anthropic-ai/claude-code)

[npm]: https://img.shields.io/npm/v/@anthropic-ai/claude-code.svg?style=flat-square

Claude Code là một công cụ lập trình tự hành (agentic coding tool) chạy ngay trong terminal của bạn. Nó hiểu toàn bộ mã nguồn dự án và giúp bạn code nhanh hơn bằng cách thực hiện các tác vụ thường ngày, giải thích code phức tạp, và xử lý quy trình Git — tất cả thông qua lệnh bằng ngôn ngữ tự nhiên. Bạn có thể dùng nó trong terminal, IDE, hoặc tag @claude trên GitHub.

**Tìm hiểu thêm tại [tài liệu chính thức](https://code.claude.com/docs/en/overview)**.

<img src="./demo.gif" />

## Bắt đầu sử dụng

<!-- 
  GHI CHÚ CHO NGƯỜI MỚI:
  Bạn cần cài đặt Claude Code trước khi sử dụng.
  Chọn cách cài phù hợp với hệ điều hành của bạn.
  Sau khi cài xong, chỉ cần mở terminal, vào thư mục dự án và gõ "claude".
-->

> [!NOTE]
> Cài đặt qua npm đã bị ngừng hỗ trợ (deprecated). Hãy sử dụng một trong các phương pháp được khuyến nghị bên dưới.

Để xem thêm các tùy chọn cài đặt, cách gỡ cài đặt, và xử lý sự cố, xem [tài liệu hướng dẫn cài đặt](https://code.claude.com/docs/en/setup).

1. Cài đặt Claude Code:

    **MacOS/Linux (Khuyến nghị):**
    ```bash
    # Tải và chạy script cài đặt tự động
    curl -fsSL https://claude.ai/install.sh | bash
    ```

    **Homebrew (MacOS/Linux):**
    ```bash
    # Cài qua trình quản lý gói Homebrew
    brew install --cask claude-code
    ```

    **Windows (Khuyến nghị):**
    ```powershell
    # Tải và chạy script cài đặt cho Windows
    irm https://claude.ai/install.ps1 | iex
    ```

    **WinGet (Windows):**
    ```powershell
    # Cài qua trình quản lý gói WinGet của Windows
    winget install Anthropic.ClaudeCode
    ```

    **NPM (Đã ngừng hỗ trợ):**
    ```bash
    # Cách cũ - không khuyến khích dùng nữa
    npm install -g @anthropic-ai/claude-code
    ```

2. Mở terminal, di chuyển đến thư mục dự án của bạn và chạy lệnh `claude`.

<!--
  VÍ DỤ:
  cd ~/my-project    ← Vào thư mục dự án
  claude             ← Khởi động Claude Code
  
  Sau đó bạn có thể gõ yêu cầu bằng tiếng Anh hoặc tiếng Việt, ví dụ:
  "Giải thích file main.py cho tôi"
  "Tạo function tính tổng mảng"
  "Commit code với message 'fix login bug'"
-->

## Plugins (Phần mở rộng)

<!--
  GHI CHÚ:
  Plugin = Phần mở rộng, giống như extension trong VS Code.
  Mỗi plugin thêm một tính năng mới cho Claude Code.
  Ví dụ: plugin code-review giúp tự động review code khi tạo Pull Request.
-->

Kho mã nguồn này bao gồm nhiều plugin cho Claude Code, mở rộng chức năng với các lệnh tùy chỉnh và agent chuyên biệt. Xem [thư mục plugins](./plugins/README.md) để biết chi tiết về các plugin có sẵn.

## Báo lỗi

Chúng tôi hoan nghênh phản hồi của bạn. Sử dụng lệnh `/bug` để báo lỗi trực tiếp trong Claude Code, hoặc tạo [GitHub issue](https://github.com/anthropics/claude-code/issues).

## Kết nối trên Discord

Tham gia [Discord Claude Developers](https://anthropic.com/discord) để kết nối với các lập trình viên khác đang sử dụng Claude Code. Nhận trợ giúp, chia sẻ phản hồi, và thảo luận về dự án của bạn với cộng đồng.

## Thu thập, sử dụng và lưu trữ dữ liệu

<!--
  GHI CHÚ CHO NGƯỜI MỚI:
  Phần này giải thích Claude Code thu thập những dữ liệu gì từ bạn.
  Đây là thông tin quan trọng về quyền riêng tư (privacy).
  Tóm tắt: Họ thu thập dữ liệu sử dụng và phản hồi, KHÔNG dùng để huấn luyện model.
-->

Khi bạn sử dụng Claude Code, chúng tôi thu thập phản hồi, bao gồm dữ liệu sử dụng (như việc chấp nhận hoặc từ chối code), dữ liệu hội thoại liên quan, và phản hồi người dùng gửi qua lệnh `/bug`.

### Cách chúng tôi sử dụng dữ liệu của bạn

Xem [chính sách sử dụng dữ liệu](https://code.claude.com/docs/en/data-usage) của chúng tôi.

### Biện pháp bảo vệ quyền riêng tư

Chúng tôi đã triển khai nhiều biện pháp bảo vệ dữ liệu của bạn, bao gồm thời gian lưu trữ giới hạn cho thông tin nhạy cảm, hạn chế quyền truy cập vào dữ liệu phiên làm việc, và chính sách rõ ràng không sử dụng phản hồi để huấn luyện model AI.

Để biết đầy đủ chi tiết, vui lòng xem [Điều khoản Dịch vụ Thương mại](https://www.anthropic.com/legal/commercial-terms) và [Chính sách Quyền riêng tư](https://www.anthropic.com/legal/privacy).
