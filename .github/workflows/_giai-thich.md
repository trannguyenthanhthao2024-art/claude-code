# Giải thích GitHub Actions Workflows

<!--
  LƯU Ý: KHÔNG DỊCH các file .yml trong thư mục này!
  Chúng là cấu hình CI/CD, dịch sẽ làm hỏng chức năng.
  File này chỉ để GIẢI THÍCH cho đội nhóm.
-->

## GitHub Actions là gì?

GitHub Actions = Hệ thống tự động hóa của GitHub.
Bạn định nghĩa "workflow" (quy trình) trong file YAML.
Workflow chạy tự động khi có sự kiện (push, PR, issue mới...).

## Các workflow trong dự án này

| File | Trigger | Chức năng |
|------|---------|-----------|
| `claude.yml` | Issue mới | Claude AI tự phân loại issue |
| `claude-issue-triage.yml` | Issue mới | Phân loại issue (bug/feature/...) |
| `claude-dedupe-issues.yml` | Issue mới | Tìm issue trùng lặp |
| `auto-close-duplicates.yml` | Hàng ngày | Đóng issue trùng lặp đã xác nhận |
| `sweep.yml` | Hàng ngày | Đóng issue cũ không hoạt động |
| `issue-lifecycle-comment.yml` | Gắn nhãn | Comment thông báo khi gắn nhãn vòng đời |
| `issue-opened-dispatch.yml` | Issue mới | Kích hoạt các workflow khác |
| `lock-closed-issues.yml` | Hàng ngày | Khóa issue đã đóng lâu |
| `log-issue-events.yml` | Sự kiện issue | Ghi log sự kiện issue |
| `non-write-users-check.yml` | PR | Kiểm tra quyền người tạo PR |
| `remove-autoclose-label.yml` | Comment | Xóa nhãn autoclose khi có hoạt động |
| `backfill-duplicate-comments.yml` | Thủ công | Bổ sung comment trùng lặp cho issue cũ |

## Cấu trúc file workflow YAML

```yaml
name: Tên workflow

# Khi nào chạy (trigger)
on:
  issues:                    # Khi có sự kiện issue
    types: [opened]          # Cụ thể: khi issue mới được tạo
  schedule:                  # Chạy theo lịch
    - cron: '0 6 * * *'     # Mỗi ngày lúc 6:00 UTC
  workflow_dispatch:         # Cho phép chạy thủ công

# Các bước thực hiện
jobs:
  ten-job:
    runs-on: ubuntu-latest   # Chạy trên máy ảo Ubuntu
    steps:
      - uses: actions/checkout@v4    # Tải code repo
      - run: npm install             # Cài dependencies
      - run: bun run scripts/xxx.ts  # Chạy script
```

## Luồng xử lý issue tự động

```
Issue mới được tạo
    │
    ├─→ claude-issue-triage.yml: Claude AI phân loại
    │     → Gắn nhãn (bug, feature, needs-info...)
    │
    ├─→ claude-dedupe-issues.yml: Tìm issue trùng
    │     → Comment "Found possible duplicate: #123"
    │
    └─→ issue-opened-dispatch.yml: Kích hoạt workflow khác

3 ngày sau (nếu không phản hồi):
    │
    └─→ auto-close-duplicates.yml: Đóng issue trùng lặp

14 ngày sau (nếu không hoạt động):
    │
    └─→ sweep.yml: Gắn nhãn "stale"

14 ngày nữa:
    │
    └─→ sweep.yml: Đóng issue
```

## Khái niệm quan trọng

### Cron Expression
`'0 6 * * *'` = Chạy lúc 6:00 UTC mỗi ngày
```
┌───── phút (0-59)
│ ┌───── giờ (0-23)
│ │ ┌───── ngày trong tháng (1-31)
│ │ │ ┌───── tháng (1-12)
│ │ │ │ ┌───── ngày trong tuần (0-6, 0=Chủ nhật)
│ │ │ │ │
0 6 * * *
```

### Secrets
- `GITHUB_TOKEN`: Token tự động của GitHub Actions (có sẵn)
- `ANTHROPIC_API_KEY`: API key cho Claude AI (cần cấu hình)

### Environment Variables
Workflow truyền biến môi trường cho script:
- `GITHUB_REPOSITORY_OWNER`: Chủ repo (anthropics)
- `GITHUB_REPOSITORY_NAME`: Tên repo (claude-code)
- `GITHUB_EVENT_PATH`: Đường dẫn file JSON chứa thông tin sự kiện
