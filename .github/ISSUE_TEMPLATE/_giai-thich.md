# Giải thích Issue Templates

<!--
  LƯU Ý: KHÔNG DỊCH các file .yml trong thư mục này!
  Chúng là cấu hình GitHub, dịch sẽ làm hỏng chức năng.
  File này chỉ để GIẢI THÍCH cho đội nhóm.
-->

## Các file template

| File | Mục đích |
|------|----------|
| `config.yml` | Cấu hình chung: tắt blank issue, thêm link hữu ích |
| `bug_report.yml` | Mẫu báo lỗi: yêu cầu mô tả, bước tái tạo, phiên bản |
| `feature_request.yml` | Mẫu yêu cầu tính năng mới |
| `documentation.yml` | Mẫu báo lỗi tài liệu |
| `model_behavior.yml` | Mẫu báo hành vi model AI không đúng |

## Cách hoạt động

Khi ai đó tạo issue mới trên GitHub:
1. GitHub hiển thị danh sách template để chọn
2. Người dùng chọn loại (bug, feature, doc...)
3. GitHub hiển thị form với các trường đã định nghĩa
4. Người dùng điền thông tin
5. Issue được tạo với format chuẩn

## Cấu trúc file YAML template

```yaml
name: "Tên hiển thị"           # Tên template
description: "Mô tả"          # Mô tả ngắn
title: "[PREFIX] "             # Tiền tố tiêu đề tự động
labels: [bug]                  # Nhãn tự động gắn
body:                          # Các trường trong form
  - type: markdown             # Text tĩnh (hướng dẫn)
  - type: textarea             # Ô nhập text dài
  - type: input                # Ô nhập text ngắn
  - type: dropdown             # Danh sách chọn
  - type: checkboxes           # Checkbox xác nhận
```

## Tại sao cần template?

1. **Thống nhất format**: Mọi bug report có cùng cấu trúc
2. **Đủ thông tin**: Bắt buộc điền phiên bản, OS, bước tái tạo
3. **Dễ phân loại**: Tự động gắn nhãn (bug, feature...)
4. **Tiết kiệm thời gian**: Không cần hỏi lại thông tin cơ bản
