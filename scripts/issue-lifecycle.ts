// Cấu trúc dữ liệu vòng đời issue - quy định khi nào đóng issue tự động
// Single source of truth for issue lifecycle labels, timeouts, and messages.
// (Nguồn duy nhất cho nhãn vòng đời, thời gian chờ, và thông báo)

export const lifecycle = [
  {
    label: "invalid",       // Nhãn: Không hợp lệ
    days: 3,                // Đóng sau 3 ngày
    reason: "this doesn't appear to be about Claude Code",  // Lý do đóng
    nudge: "This doesn't appear to be about [Claude Code](https://github.com/anthropics/claude-code). For general Anthropic support, visit [support.anthropic.com](https://support.anthropic.com).",
    // Thông báo: "Đây không phải về Claude Code. Hỗ trợ chung xem support.anthropic.com"
  },
  {
    label: "needs-repro",   // Nhãn: Cần bước tái tạo lỗi
    days: 7,                // Đóng sau 7 ngày
    reason: "we still need reproduction steps to investigate",
    nudge: "We weren't able to reproduce this. Could you provide steps to trigger the issue — what you ran, what happened, and what you expected?",
    // Thông báo: "Không tái tạo được. Cung cấp bước tái tạo: chạy gì, xảy ra gì, mong đợi gì?"
  },
  {
    label: "needs-info",    // Nhãn: Cần thêm thông tin
    days: 7,                // Đóng sau 7 ngày
    reason: "we still need a bit more information to move forward",
    nudge: "We need more information to continue investigating. Can you make sure to include your Claude Code version (`claude --version`), OS, and any error messages or logs?",
    // Thông báo: "Cần thêm thông tin: phiên bản Claude Code, OS, log lỗi"
  },
  {
    label: "stale",         // Nhãn: Cũ/Không hoạt động
    days: 14,               // Đóng sau 14 ngày
    reason: "inactive for too long",
    nudge: "This issue has been automatically marked as stale due to inactivity.",
    // Thông báo: "Issue tự động đánh dấu cũ do không hoạt động"
  },
  {
    label: "autoclose",     // Nhãn: Tự động đóng
    days: 14,               // Đóng sau 14 ngày
    reason: "inactive for too long",
    nudge: "This issue has been marked for automatic closure.",
    // Thông báo: "Issue được đánh dấu để tự động đóng"
  },
] as const;

export type LifecycleLabel = (typeof lifecycle)[number]["label"];

// Ngưỡng upvote: Issue có ≥10 👍 sẽ KHÔNG bị đóng tự động
// (Nhiều người quan tâm = vấn đề quan trọng)
export const STALE_UPVOTE_THRESHOLD = 10;
