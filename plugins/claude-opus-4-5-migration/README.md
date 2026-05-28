# Plugin Claude Opus 4.5 Migration (Di chuyển sang Opus 4.5)

<!--
  THUẬT NGỮ:
  - Migration: Di chuyển/nâng cấp - quá trình chuyển code từ phiên bản cũ sang mới
  - Model string: Chuỗi tên model (ví dụ: "claude-sonnet-4-20250514")
  - Beta header: Header HTTP đánh dấu tính năng đang thử nghiệm
  - Prompt: Câu lệnh/hướng dẫn gửi cho AI model
  
  GIẢI THÍCH:
  Anthropic phát hành nhiều phiên bản model Claude:
  - Sonnet 4.x: Model tầm trung, nhanh, rẻ
  - Opus 4.1: Model cao cấp thế hệ trước
  - Opus 4.5: Model cao cấp mới nhất
  
  Khi nâng cấp model, bạn cần thay đổi:
  - Tên model trong code (model string)
  - Các header API
  - Có thể cần điều chỉnh prompt cho phù hợp model mới
  
  Plugin này TỰ ĐỘNG làm tất cả việc đó cho bạn!
-->

Di chuyển code và prompt từ Sonnet 4.x và Opus 4.1 sang Opus 4.5.

## Tổng quan

Kỹ năng này cập nhật code và prompt của bạn để tương thích với Opus 4.5. Nó tự động hóa quá trình di chuyển, xử lý model string, beta header, và các chi tiết cấu hình khác. Nếu bạn gặp vấn đề với Opus 4.5 sau khi di chuyển, bạn có thể tiếp tục sử dụng kỹ năng này để điều chỉnh prompt.

## Cách sử dụng

```
"Di chuyển codebase của tôi sang Opus 4.5"
```

## Tìm hiểu thêm

Tham khảo [hướng dẫn prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-4-best-practices) để biết best practices khi prompt các model Claude.

## Tác giả

William Hu (whu@anthropic.com)
