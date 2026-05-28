# 📋 KẾ HOẠCH VIỆT HÓA DỰ ÁN CLAUDE CODE

## 🎯 Mục tiêu

Chuyển dịch toàn bộ code, comment, tài liệu trong dự án `claude-code` sang tiếng Việt kèm ghi chú giải thích chi tiết, giúp người mới học lập trình có thể đọc hiểu và sử dụng làm tài liệu training cho đội nhóm.

---

## 📊 Tổng quan dự án

| Thông tin | Chi tiết |
|-----------|----------|
| Tên dự án | Claude Code (by Anthropic) |
| Mục đích | Hệ sinh thái plugin cho công cụ AI coding |
| Tổng file | ~203 file |
| Ngôn ngữ chính | Markdown (102), JSON (27), Python (21), Shell (19), YAML (17), TypeScript (5) |
| Cấu trúc | Plugin-based architecture |

---

## 📁 Cấu trúc thư mục cần dịch

```
claude-code/
├── README.md                          ← Tài liệu giới thiệu chính
├── CHANGELOG.md                       ← Nhật ký thay đổi
├── SECURITY.md                        ← Chính sách bảo mật
├── LICENSE.md                         ← Giấy phép sử dụng
│
├── plugins/                           ← 13 plugin chính (TRỌNG TÂM)
│   ├── agent-sdk-dev/                 ← Plugin phát triển Agent SDK
│   ├── claude-opus-4-5-migration/     ← Plugin di chuyển phiên bản model
│   ├── code-review/                   ← Plugin review code tự động
│   ├── commit-commands/               ← Plugin tự động hóa Git
│   ├── explanatory-output-style/      ← Plugin giải thích code
│   ├── feature-dev/                   ← Plugin phát triển tính năng
│   ├── frontend-design/               ← Plugin thiết kế giao diện
│   ├── hookify/                       ← Plugin tạo hook tùy chỉnh (phức tạp nhất)
│   ├── learning-output-style/         ← Plugin chế độ học tập
│   ├── plugin-dev/                    ← Plugin phát triển plugin
│   ├── pr-review-toolkit/             ← Plugin review Pull Request
│   ├── ralph-wiggum/                  ← Plugin vòng lặp phát triển
│   └── security-guidance/             ← Plugin hướng dẫn bảo mật
│
├── examples/                          ← Ví dụ cấu hình
│   ├── hooks/                         ← Ví dụ hook Python
│   ├── mdm/                           ← Cấu hình quản lý thiết bị
│   └── settings/                      ← Ví dụ cài đặt
│
├── scripts/                           ← Script tự động hóa GitHub
│   ├── *.ts                           ← TypeScript scripts
│   └── *.sh                           ← Shell scripts
│
├── .github/                           ← GitHub Actions & templates
│   ├── workflows/                     ← 12 workflow CI/CD
│   └── ISSUE_TEMPLATE/                ← Mẫu tạo issue
│
└── .claude/                           ← Lệnh tùy chỉnh cho repo này
    └── commands/                      ← 3 lệnh slash
```

---

## 🔢 Phân chia giai đoạn

### GIAI ĐOẠN 1: Tài liệu gốc (Ưu tiên cao nhất)
**Thời gian ước tính: 2-3 ngày**

| # | File | Mô tả | Độ khó |
|---|------|--------|--------|
| 1.1 | `README.md` | Trang chủ dự án - giới thiệu, cài đặt, hướng dẫn | ⭐ Dễ |
| 1.2 | `plugins/README.md` | Tổng quan hệ thống plugin | ⭐ Dễ |
| 1.3 | `CHANGELOG.md` | Nhật ký thay đổi phiên bản | ⭐ Dễ |
| 1.4 | `SECURITY.md` | Chính sách bảo mật | ⭐ Dễ |

**Cách thực hiện:**
- Dịch toàn bộ nội dung sang tiếng Việt
- Giữ nguyên code block, link, badge
- Thêm ghi chú `<!-- GHI CHÚ: ... -->` giải thích thuật ngữ kỹ thuật

---

### GIAI ĐOẠN 2: Plugin đơn giản (Commands & Skills dạng Markdown)
**Thời gian ước tính: 3-4 ngày**

#### 2.1 - commit-commands (Git workflow)
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn sử dụng |
| `commands/commit.md` | Lệnh commit |
| `commands/commit-push-pr.md` | Lệnh commit + push + tạo PR |
| `commands/clean_gone.md` | Lệnh dọn branch |
| `.claude-plugin/plugin.json` | Manifest plugin |

#### 2.2 - explanatory-output-style
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn |
| `hooks/hooks.json` | Cấu hình hook |
| `.claude-plugin/plugin.json` | Manifest |

#### 2.3 - learning-output-style
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn |
| `hooks/hooks.json` | Cấu hình hook |
| `.claude-plugin/plugin.json` | Manifest |

#### 2.4 - frontend-design
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn |
| `skills/frontend-design.md` | Kỹ năng thiết kế |
| `.claude-plugin/plugin.json` | Manifest |

#### 2.5 - claude-opus-4-5-migration
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn di chuyển |
| `skills/claude-opus-4-5-migration.md` | Kỹ năng migration |
| `.claude-plugin/plugin.json` | Manifest |

#### 2.6 - ralph-wiggum
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn |
| `commands/ralph-loop.md` | Lệnh bắt đầu vòng lặp |
| `commands/cancel-ralph.md` | Lệnh hủy vòng lặp |
| `hooks/hooks.json` | Cấu hình hook |
| `.claude-plugin/plugin.json` | Manifest |

**Cách thực hiện:**
- Dịch README và tất cả file `.md` (commands, agents, skills)
- Dịch description trong `plugin.json` (giữ nguyên key JSON)
- Thêm comment giải thích trong JSON: `// GHI CHÚ: ...` (nếu parser hỗ trợ) hoặc thêm file `_ghi-chu.md` kèm theo

---

### GIAI ĐOẠN 3: Plugin trung bình (Có agents + commands)
**Thời gian ước tính: 4-5 ngày**

#### 3.1 - agent-sdk-dev
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn |
| `commands/new-sdk-app.md` | Lệnh tạo app mới |
| `agents/agent-sdk-verifier-py.md` | Agent kiểm tra Python |
| `agents/agent-sdk-verifier-ts.md` | Agent kiểm tra TypeScript |
| `.claude-plugin/plugin.json` | Manifest |

#### 3.2 - code-review
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn |
| `commands/code-review.md` | Lệnh review |
| `agents/*.md` | 5 agent chuyên biệt |
| `.claude-plugin/plugin.json` | Manifest |

#### 3.3 - feature-dev
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn |
| `commands/feature-dev.md` | Lệnh phát triển tính năng |
| `agents/code-explorer.md` | Agent khám phá code |
| `agents/code-architect.md` | Agent kiến trúc |
| `agents/code-reviewer.md` | Agent review |
| `.claude-plugin/plugin.json` | Manifest |

#### 3.4 - pr-review-toolkit
| File | Nội dung |
|------|----------|
| `README.md` | Hướng dẫn |
| `commands/review-pr.md` | Lệnh review PR |
| `agents/*.md` | 6 agent chuyên biệt |
| `.claude-plugin/plugin.json` | Manifest |

**Cách thực hiện:**
- Dịch toàn bộ Markdown (README, commands, agents, skills)
- Giữ nguyên cấu trúc prompt trong agent files nhưng thêm ghi chú tiếng Việt
- Thêm file `_giai-thich.md` trong mỗi plugin giải thích cách hoạt động

---

### GIAI ĐOẠN 4: Plugin phức tạp (Có code Python)
**Thời gian ước tính: 5-7 ngày**

#### 4.1 - hookify (Plugin phức tạp nhất)
| Thư mục | File cần dịch |
|---------|---------------|
| `core/` | `__init__.py`, `config_loader.py`, `rule_engine.py` |
| `hooks/` | `__init__.py`, `hooks.json`, `posttooluse.py`, `pretooluse.py`, `stop.py`, `userpromptsubmit.py` |
| `matchers/` | `__init__.py` |
| `utils/` | `__init__.py` |
| `commands/` | `hookify.md`, `list.md`, `configure.md`, `help.md` |
| `agents/` | `conversation-analyzer.md` |
| `skills/` | `writing-rules/*.md` |
| `examples/` | 4 file `.local.md` |
| Root | `README.md`, `.claude-plugin/plugin.json` |

#### 4.2 - security-guidance
| Thư mục | File cần dịch |
|---------|---------------|
| `hooks/` | `_base.py`, `diffstate.py`, `ensure_agent_sdk.py`, `extensibility.py`, `gitutil.py`, `hooks.json`, `llm.py`, `patterns.py`, `review_api.py`, `security_reminder_hook.py`, `session_state.py`, `sg-python.sh` |
| Root | `README.md`, `.claude-plugin/plugin.json` |

#### 4.3 - plugin-dev
| Thư mục | File cần dịch |
|---------|---------------|
| `commands/` | `create-plugin.md` |
| `agents/` | `agent-creator.md`, `plugin-validator.md`, `skill-reviewer.md` |
| `skills/` | 7 file skill |
| Root | `README.md`, `.claude-plugin/plugin.json` |

**Cách thực hiện cho code Python:**
- Dịch tất cả docstring sang tiếng Việt
- Thêm comment tiếng Việt giải thích từng block logic
- Giữ nguyên tên biến, hàm, class (tiếng Anh) nhưng thêm comment giải thích
- Thêm header comment ở đầu mỗi file giải thích mục đích file

**Ví dụ:**
```python
# ============================================================
# FILE: rule_engine.py
# MỤC ĐÍCH: Xử lý và đánh giá các quy tắc (rules) do người dùng định nghĩa
# CÁCH HOẠT ĐỘNG: Đọc file cấu hình → Parse rules → Kiểm tra điều kiện → Trả kết quả
# ============================================================

class RuleEngine:
    """
    Bộ máy xử lý quy tắc (Rule Engine).
    
    Lớp này chịu trách nhiệm:
    - Tải các quy tắc từ file cấu hình
    - Đánh giá xem một hành động có vi phạm quy tắc không
    - Trả về cảnh báo hoặc chặn hành động nếu cần
    """
    
    def evaluate(self, context):
        """
        Đánh giá ngữ cảnh (context) dựa trên các quy tắc đã tải.
        
        Tham số:
            context: Thông tin về hành động đang được thực hiện
            
        Trả về:
            Kết quả đánh giá (cho phép/cảnh báo/chặn)
        """
        pass
```

---

### GIAI ĐOẠN 5: Scripts tự động hóa
**Thời gian ước tính: 2-3 ngày**

| File | Ngôn ngữ | Mô tả |
|------|-----------|--------|
| `scripts/auto-close-duplicates.ts` | TypeScript | Tự động đóng issue trùng lặp |
| `scripts/backfill-duplicate-comments.ts` | TypeScript | Thêm comment vào issue trùng |
| `scripts/comment-on-duplicates.sh` | Shell | Comment trên issue trùng |
| `scripts/edit-issue-labels.sh` | Shell | Chỉnh sửa nhãn issue |
| `scripts/gh.sh` | Shell | Tiện ích GitHub CLI |
| `scripts/issue-lifecycle.ts` | TypeScript | Quản lý vòng đời issue |
| `scripts/lifecycle-comment.ts` | TypeScript | Comment vòng đời |
| `scripts/sweep.ts` | TypeScript | Dọn dẹp issue cũ |

**Cách thực hiện cho TypeScript/Shell:**
- Thêm comment tiếng Việt giải thích từng function
- Dịch tất cả string message (nếu không ảnh hưởng logic)
- Thêm header giải thích mục đích script

---

### GIAI ĐOẠN 6: Cấu hình & CI/CD
**Thời gian ước tính: 2-3 ngày**

| Thư mục | Nội dung |
|---------|----------|
| `examples/hooks/` | Ví dụ hook Python |
| `examples/mdm/` | Cấu hình quản lý thiết bị doanh nghiệp |
| `examples/settings/` | Ví dụ cài đặt (lax, strict, sandbox) |
| `.github/workflows/` | 12 file GitHub Actions |
| `.github/ISSUE_TEMPLATE/` | 5 mẫu issue |
| `.devcontainer/` | Cấu hình Dev Container |

**Cách thực hiện:**
- Thêm comment tiếng Việt trong YAML workflows
- Dịch nội dung issue templates
- Thêm file `_huong-dan.md` giải thích cách CI/CD hoạt động

---

### GIAI ĐOẠN 7: Tài liệu bổ sung cho người mới
**Thời gian ước tính: 2-3 ngày**

Tạo thêm các file hướng dẫn mới:

| File mới | Nội dung |
|----------|----------|
| `HUONG-DAN-BAT-DAU.md` | Hướng dẫn bắt đầu cho người mới |
| `TU-DIEN-THUAT-NGU.md` | Từ điển thuật ngữ Anh-Việt |
| `KIEN-TRUC-DU-AN.md` | Giải thích kiến trúc tổng thể |
| `CACH-TAO-PLUGIN.md` | Hướng dẫn từng bước tạo plugin |
| `FAQ-TIENG-VIET.md` | Câu hỏi thường gặp |

---

## 📐 Quy tắc dịch thuật

### Nguyên tắc chung
1. **Giữ nguyên tên biến, hàm, class** — Không dịch identifier
2. **Dịch toàn bộ comment và docstring** — Sang tiếng Việt tự nhiên
3. **Giữ nguyên cấu trúc code** — Không thay đổi logic
4. **Thêm ghi chú giải thích** — Cho người mới hiểu WHY, không chỉ WHAT
5. **Giữ nguyên link và reference** — Không dịch URL

### Quy ước comment
```python
# --- GIẢI THÍCH: [giải thích tại sao đoạn code này tồn tại] ---
# VÍ DỤ: [ví dụ cụ thể để minh họa]
# LƯU Ý: [điều cần chú ý khi sửa đổi]
# XEM THÊM: [link hoặc file liên quan]
```

### Quy ước cho Markdown
```markdown
<!-- 
  THUẬT NGỮ:
  - Hook: Móc nối sự kiện - code chạy tự động khi có sự kiện xảy ra
  - Plugin: Phần mở rộng - module bổ sung tính năng cho ứng dụng chính
  - Agent: Tác tử AI - chương trình AI thực hiện nhiệm vụ cụ thể
-->
```

### Bảng thuật ngữ chuẩn

| Tiếng Anh | Tiếng Việt | Ghi chú |
|------------|------------|---------|
| Plugin | Plugin (Phần mở rộng) | Giữ nguyên + giải thích |
| Hook | Hook (Móc sự kiện) | Giữ nguyên + giải thích |
| Agent | Agent (Tác tử AI) | Giữ nguyên + giải thích |
| Command | Lệnh | Dịch hoàn toàn |
| Skill | Kỹ năng | Dịch hoàn toàn |
| Workflow | Quy trình làm việc | Dịch hoàn toàn |
| Repository | Kho mã nguồn | Dịch hoàn toàn |
| Pull Request (PR) | Yêu cầu hợp nhất code | Dịch + giữ viết tắt |
| Commit | Commit (Lưu thay đổi) | Giữ nguyên + giải thích |
| Branch | Nhánh | Dịch hoàn toàn |
| Merge | Hợp nhất | Dịch hoàn toàn |
| Deploy | Triển khai | Dịch hoàn toàn |
| CI/CD | CI/CD (Tích hợp/Triển khai liên tục) | Giữ nguyên + giải thích |
| Manifest | Manifest (File khai báo) | Giữ nguyên + giải thích |
| Prompt | Prompt (Câu lệnh cho AI) | Giữ nguyên + giải thích |
| Context | Ngữ cảnh | Dịch hoàn toàn |
| Pattern | Mẫu | Dịch hoàn toàn |
| Regex | Biểu thức chính quy | Dịch hoàn toàn |
| Callback | Hàm gọi lại | Dịch hoàn toàn |
| Middleware | Phần mềm trung gian | Dịch hoàn toàn |
| Parser | Bộ phân tích cú pháp | Dịch hoàn toàn |
| Token | Token (Đơn vị xử lý) | Giữ nguyên + giải thích |
| API | API (Giao diện lập trình) | Giữ nguyên + giải thích |
| SDK | SDK (Bộ công cụ phát triển) | Giữ nguyên + giải thích |

---

## ⏱️ Timeline tổng thể

| Giai đoạn | Thời gian | Số file | Ưu tiên |
|-----------|-----------|---------|---------|
| GĐ 1: Tài liệu gốc | 2-3 ngày | ~4 file | 🔴 Cao |
| GĐ 2: Plugin đơn giản | 3-4 ngày | ~25 file | 🔴 Cao |
| GĐ 3: Plugin trung bình | 4-5 ngày | ~30 file | 🟡 Trung bình |
| GĐ 4: Plugin phức tạp (Python) | 5-7 ngày | ~35 file | 🟡 Trung bình |
| GĐ 5: Scripts | 2-3 ngày | ~8 file | 🟢 Thấp |
| GĐ 6: CI/CD & Config | 2-3 ngày | ~25 file | 🟢 Thấp |
| GĐ 7: Tài liệu bổ sung | 2-3 ngày | 5 file mới | 🔴 Cao |
| **TỔNG** | **~20-28 ngày** | **~130+ file** | |

---

## ✅ Checklist theo dõi tiến độ

### Giai đoạn 1
- [x] `README.md`
- [x] `plugins/README.md`
- [ ] `CHANGELOG.md`
- [x] `SECURITY.md`

### Giai đoạn 2
- [x] `plugins/commit-commands/` (toàn bộ)
- [x] `plugins/explanatory-output-style/` (toàn bộ)
- [x] `plugins/learning-output-style/` (toàn bộ)
- [x] `plugins/frontend-design/` (toàn bộ)
- [x] `plugins/claude-opus-4-5-migration/` (toàn bộ)
- [x] `plugins/ralph-wiggum/` (toàn bộ)

### Giai đoạn 3
- [x] `plugins/agent-sdk-dev/` (README + plugin.json)
- [x] `plugins/code-review/` (README + plugin.json)
- [x] `plugins/feature-dev/` (README + plugin.json)
- [x] `plugins/pr-review-toolkit/` (README + plugin.json)

### Giai đoạn 4
- [x] `plugins/hookify/` (core Python + hooks + plugin.json)
- [x] `plugins/security-guidance/` (README + plugin.json + _giai-thich.md)
- [x] `plugins/plugin-dev/` (README)

### Giai đoạn 5
- [x] `scripts/auto-close-duplicates.ts`
- [x] `scripts/backfill-duplicate-comments.ts`
- [x] `scripts/comment-on-duplicates.sh`
- [x] `scripts/edit-issue-labels.sh`
- [x] `scripts/gh.sh`
- [x] `scripts/issue-lifecycle.ts`
- [x] `scripts/lifecycle-comment.ts`
- [x] `scripts/sweep.ts`

### Giai đoạn 6
- [x] `examples/` (hooks example đã dịch)
- [x] `.github/workflows/` (thêm _giai-thich.md giải thích toàn bộ)
- [x] `.github/ISSUE_TEMPLATE/` (thêm _giai-thich.md)
- [ ] `.devcontainer/` (ưu tiên thấp)

### Giai đoạn 7
- [x] `HUONG-DAN-BAT-DAU.md`
- [x] `TU-DIEN-THUAT-NGU.md`
- [x] `KIEN-TRUC-DU-AN.md`
- [x] `CACH-TAO-PLUGIN.md`
- [x] `FAQ-TIENG-VIET.md`

---

## 🛠️ Công cụ & Phương pháp thực hiện

### Quy trình cho mỗi file:
1. **Đọc** — Hiểu nội dung gốc
2. **Dịch** — Chuyển sang tiếng Việt (giữ nguyên code logic)
3. **Ghi chú** — Thêm giải thích cho người mới
4. **Kiểm tra** — Đảm bảo code vẫn chạy đúng (nếu là code thực thi)
5. **Đánh dấu** — Tick checklist

### Lưu ý quan trọng:
- **KHÔNG thay đổi logic code** — Chỉ thêm comment/dịch string
- **KHÔNG đổi tên file** — Giữ nguyên cấu trúc thư mục
- **KHÔNG dịch tên biến/hàm** — Chỉ dịch comment và docstring
- **Backup trước khi dịch** — Tạo branch riêng `feature/viet-hoa`
- **Test sau khi dịch** — Đảm bảo hook Python vẫn chạy được

---

## 🚀 Bắt đầu

```bash
# Tạo branch làm việc
git checkout -b feature/viet-hoa

# Bắt đầu từ Giai đoạn 1
# Mở file README.md và bắt đầu dịch
```

**Sẵn sàng bắt đầu? Hãy yêu cầu thực hiện từng giai đoạn một.**
