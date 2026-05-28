# 🗺️ Hướng dẫn Sử dụng Hệ thống Tài liệu này

> Bạn vừa mở dự án và không biết bắt đầu từ đâu? File này là bản đồ cho bạn.

---

## 📍 Bạn muốn làm gì? → Vào đây

### 🆕 "Tôi mới vào, chưa biết gì"

| Bước | Vào file | Bạn sẽ học được |
|------|----------|-----------------|
| 1 | `HUONG-DAN-BAT-DAU.md` | Claude Code là gì, cài đặt, dùng cơ bản |
| 2 | `KIEN-TRUC-DU-AN.md` | Dự án này tổ chức thế nào, file nào ở đâu |
| 3 | `TU-DIEN-THUAT-NGU.md` | Tra cứu khi gặp từ tiếng Anh không hiểu |

---

### 🔍 "Tôi muốn hiểu plugin hoạt động thế nào"

| Bước | Vào file/thư mục | Bạn sẽ học được |
|------|------------------|-----------------|
| 1 | `plugins/README.md` | Tổng quan hệ thống plugin, danh sách 13 plugin |
| 2 | `plugins/commit-commands/README.md` | Ví dụ plugin ĐƠN GIẢN NHẤT |
| 3 | `plugins/commit-commands/commands/commit.md` | Cách viết lệnh slash |
| 4 | `plugins/explanatory-output-style/` | Ví dụ hook đơn giản (SessionStart) |
| 5 | `plugins/hookify/` | Plugin PHỨC TẠP NHẤT (có Python) |

---

### 🔌 "Tôi muốn tự tạo plugin"

| Bước | Vào file | Bạn sẽ học được |
|------|----------|-----------------|
| 1 | `CACH-TAO-PLUGIN.md` | Hướng dẫn từng bước tạo plugin từ đầu |
| 2 | `plugins/commit-commands/` | Xem ví dụ plugin chỉ có command |
| 3 | `plugins/frontend-design/` | Xem ví dụ plugin chỉ có skill |
| 4 | `plugins/ralph-wiggum/` | Xem ví dụ plugin có hook + command + script |
| 5 | `plugins/plugin-dev/README.md` | Dùng lệnh `/plugin-dev:create-plugin` để AI tạo giúp |

---

### 🐍 "Tôi muốn hiểu code Python trong dự án"

| Bước | Vào file | Bạn sẽ học được |
|------|----------|-----------------|
| 1 | `plugins/hookify/core/config_loader.py` | Cách đọc file cấu hình, parse YAML |
| 2 | `plugins/hookify/core/rule_engine.py` | Cách đánh giá quy tắc, regex matching |
| 3 | `plugins/hookify/hooks/pretooluse.py` | Cách hook nhận input và trả output |
| 4 | `plugins/security-guidance/_giai-thich.md` | Kiến trúc plugin bảo mật phức tạp |
| 5 | `examples/hooks/bash_command_validator_example.py` | Ví dụ hook đơn giản nhất |

---

### 🔒 "Tôi muốn hiểu về bảo mật code"

| Bước | Vào file | Bạn sẽ học được |
|------|----------|-----------------|
| 1 | `plugins/security-guidance/README.md` | 3 lớp bảo vệ hoạt động thế nào |
| 2 | `plugins/security-guidance/_giai-thich.md` | Giải thích chi tiết kiến trúc |
| 3 | `plugins/security-guidance/hooks/patterns.py` | 25+ mẫu code nguy hiểm |

---

### 🤖 "Tôi muốn hiểu AI agent trong dự án"

| Bước | Vào file | Bạn sẽ học được |
|------|----------|-----------------|
| 1 | `plugins/feature-dev/README.md` | Quy trình 7 giai đoạn với 3 agent |
| 2 | `plugins/code-review/README.md` | 4 agent review code song song |
| 3 | `plugins/pr-review-toolkit/README.md` | 6 agent chuyên biệt |
| 4 | `plugins/agent-sdk-dev/README.md` | Cách tạo ứng dụng AI agent |

---

### 🔄 "Tôi muốn hiểu CI/CD và tự động hóa"

| Bước | Vào file | Bạn sẽ học được |
|------|----------|-----------------|
| 1 | `.github/workflows/_giai-thich.md` | Tổng quan 12 workflow, luồng xử lý issue |
| 2 | `scripts/issue-lifecycle.ts` | Quy tắc vòng đời issue (khi nào đóng) |
| 3 | `scripts/sweep.ts` | Cách quét và đóng issue cũ |
| 4 | `scripts/auto-close-duplicates.ts` | Cách phát hiện và đóng issue trùng |
| 5 | `.github/ISSUE_TEMPLATE/_giai-thich.md` | Cách tạo form issue template |

---

### 🔁 "Tôi muốn hiểu kỹ thuật Ralph (vòng lặp AI)"

| Bước | Vào file | Bạn sẽ học được |
|------|----------|-----------------|
| 1 | `plugins/ralph-wiggum/README.md` | Triết lý và cách dùng |
| 2 | `plugins/ralph-wiggum/hooks/stop-hook.sh` | Cách chặn Claude thoát |
| 3 | `plugins/ralph-wiggum/scripts/setup-ralph-loop.sh` | Cách khởi tạo vòng lặp |

---

### ❓ "Tôi có câu hỏi cụ thể"

→ Vào `FAQ-TIENG-VIET.md` — Câu hỏi thường gặp với câu trả lời chi tiết.

→ Vào `TU-DIEN-THUAT-NGU.md` — Nếu gặp thuật ngữ không hiểu.

---

## 📂 Bản đồ thư mục nhanh

```
claude-code/
│
│── 📖 TÀI LIỆU TIẾNG VIỆT (đọc đầu tiên)
│   ├── HUONG-DAN-BAT-DAU.md        ← Bắt đầu từ đây
│   ├── HUONG-DAN-SU-DUNG-HE-THONG.md  ← File này (bản đồ)
│   ├── KIEN-TRUC-DU-AN.md          ← Hiểu cấu trúc
│   ├── TU-DIEN-THUAT-NGU.md        ← Tra cứu thuật ngữ
│   ├── CACH-TAO-PLUGIN.md          ← Hướng dẫn tạo plugin
│   ├── FAQ-TIENG-VIET.md           ← Câu hỏi thường gặp
│   └── plan.md                     ← Kế hoạch việt hóa (cho người quản lý)
│
│── 📄 TÀI LIỆU DỰ ÁN
│   ├── README.md                   ← Giới thiệu dự án (đã dịch)
│   └── SECURITY.md                 ← Chính sách bảo mật (đã dịch)
│
│── 🔌 PLUGINS (nội dung chính)
│   ├── README.md                   ← Tổng quan hệ thống plugin
│   │
│   ├── 🟢 ĐƠN GIẢN (chỉ Markdown, dễ đọc)
│   │   ├── commit-commands/        ← Git tự động (commit, push, PR)
│   │   ├── frontend-design/        ← Thiết kế giao diện đẹp
│   │   ├── claude-opus-4-5-migration/ ← Nâng cấp model
│   │   ├── explanatory-output-style/  ← Chế độ giải thích
│   │   ├── learning-output-style/     ← Chế độ học tập
│   │   └── ralph-wiggum/           ← Vòng lặp AI (có Shell script)
│   │
│   ├── 🟡 TRUNG BÌNH (có Agent)
│   │   ├── code-review/            ← Review code tự động
│   │   ├── feature-dev/            ← Phát triển tính năng 7 bước
│   │   ├── agent-sdk-dev/          ← Tạo ứng dụng AI agent
│   │   └── pr-review-toolkit/      ← 6 agent review PR
│   │
│   └── 🔴 PHỨC TẠP (có code Python)
│       ├── hookify/                ← Tạo hook tùy chỉnh (rule engine)
│       ├── security-guidance/      ← Bảo mật 3 lớp (11 file Python)
│       └── plugin-dev/             ← Phát triển plugin (7 skill)
│
│── 📝 SCRIPTS (tự động hóa GitHub)
│   ├── *.ts                        ← TypeScript: quản lý issue
│   └── *.sh                        ← Shell: tiện ích GitHub CLI
│
│── ⚙️ CẤU HÌNH
│   ├── .github/workflows/          ← 12 GitHub Actions (có _giai-thich.md)
│   ├── .github/ISSUE_TEMPLATE/     ← Mẫu tạo issue (có _giai-thich.md)
│   └── examples/                   ← Ví dụ cấu hình
│
└── 🔧 KHÁC
    ├── .claude/commands/            ← Lệnh nội bộ cho repo này
    └── .devcontainer/               ← Cấu hình Dev Container
```

---

## 🎯 Lộ trình học theo vai trò

### Cho Developer mới (1-2 tuần)

```
Tuần 1:
  Ngày 1-2: HUONG-DAN-BAT-DAU.md + KIEN-TRUC-DU-AN.md
  Ngày 3-4: plugins/commit-commands/ (đọc toàn bộ, hiểu cách plugin hoạt động)
  Ngày 5:   plugins/explanatory-output-style/ (hiểu hook đơn giản)

Tuần 2:
  Ngày 1-2: CACH-TAO-PLUGIN.md + thử tạo plugin đơn giản
  Ngày 3-4: plugins/feature-dev/ (hiểu agent và quy trình phức tạp)
  Ngày 5:   plugins/hookify/core/ (hiểu Python hook nếu cần)
```

### Cho Team Lead (1 ngày)

```
1. HUONG-DAN-SU-DUNG-HE-THONG.md (file này) — 10 phút
2. KIEN-TRUC-DU-AN.md — 15 phút
3. plugins/README.md — 10 phút
4. plan.md — 10 phút (xem tiến độ việt hóa)
```

### Cho DevOps/CI-CD (nửa ngày)

```
1. .github/workflows/_giai-thich.md — 15 phút
2. scripts/issue-lifecycle.ts — 10 phút
3. scripts/sweep.ts — 15 phút
4. .github/ISSUE_TEMPLATE/_giai-thich.md — 10 phút
```

---

## 💡 Mẹo đọc code hiệu quả

1. **Luôn đọc README.md trước** — Mỗi plugin đều có, giải thích mục đích và cách dùng
2. **Đọc plugin.json tiếp** — Biết plugin có gì (command, agent, hook...)
3. **Đọc file đơn giản trước** — `commit-commands` trước `hookify`
4. **Tra TU-DIEN-THUAT-NGU.md** — Khi gặp từ không hiểu
5. **Xem comment `<!-- -->` trong Markdown** — Chứa giải thích chi tiết cho người mới
6. **Xem header comment trong Python** — Mỗi file có block giải thích ở đầu
7. **Không cần đọc hết** — Tập trung vào phần liên quan đến công việc của bạn
