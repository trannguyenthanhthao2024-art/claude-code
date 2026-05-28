#!/bin/bash

# ============================================================
# FILE: setup-ralph-loop.sh
# MỤC ĐÍCH: Tạo file trạng thái để khởi tạo vòng lặp Ralph trong phiên
# CÁCH HOẠT ĐỘNG:
#   1. Phân tích tham số dòng lệnh (prompt, max-iterations, completion-promise)
#   2. Tạo file trạng thái .claude/ralph-loop.local.md
#   3. Xuất thông báo xác nhận
#   4. Từ đó stop-hook.sh sẽ đọc file này để biết vòng lặp đang hoạt động
#
# LUỒNG TỔNG THỂ:
#   /ralph-loop "prompt" → script này tạo file trạng thái
#   → Claude làm việc → cố thoát → stop-hook.sh đọc file trạng thái
#   → chặn thoát → đưa prompt lại → lặp
# ============================================================

set -euo pipefail

# --- PHÂN TÍCH THAM SỐ ---
PROMPT_PARTS=()        # Mảng chứa các phần của prompt
MAX_ITERATIONS=0       # 0 = không giới hạn
COMPLETION_PROMISE="null"  # null = không có promise

# Vòng lặp phân tích tham số dòng lệnh
while [[ $# -gt 0 ]]; do
  case $1 in
    -h|--help)
      cat << 'HELP_EOF'
Ralph Loop - Vòng lặp phát triển tự tham chiếu tương tác

CÁCH DÙNG:
  /ralph-loop [PROMPT...] [TÙY CHỌN]

THAM SỐ:
  PROMPT...    Prompt khởi tạo vòng lặp (có thể nhiều từ không cần ngoặc kép)

TÙY CHỌN:
  --max-iterations <n>           Số lần lặp tối đa trước khi tự dừng (mặc định: không giới hạn)
  --completion-promise '<text>'  Cụm từ promise (DÙNG NGOẶC KÉP cho nhiều từ)
  -h, --help                     Hiển thị trợ giúp này

MÔ TẢ:
  Bắt đầu vòng lặp Ralph Wiggum trong phiên HIỆN TẠI. Stop hook ngăn
  thoát và đưa output của bạn lại làm input cho đến khi hoàn thành hoặc đạt giới hạn.

  Để báo hiệu hoàn thành, bạn phải xuất: <promise>CỤM_TỪ</promise>

VÍ DỤ:
  /ralph-loop Xây API todo --completion-promise 'XONG' --max-iterations 20
  /ralph-loop --max-iterations 10 Sửa bug xác thực
  /ralph-loop Refactor lớp cache  (chạy mãi mãi)
  /ralph-loop --completion-promise 'HOÀN THÀNH' Tạo REST API

DỪNG:
  Chỉ bằng cách đạt --max-iterations hoặc phát hiện --completion-promise
  Không có dừng thủ công - Ralph chạy vô hạn theo mặc định!

GIÁM SÁT:
  # Xem lần lặp hiện tại:
  grep '^iteration:' .claude/ralph-loop.local.md

  # Xem toàn bộ trạng thái:
  head -10 .claude/ralph-loop.local.md
HELP_EOF
      exit 0
      ;;
    --max-iterations)
      if [[ -z "${2:-}" ]]; then
        echo "❌ Lỗi: --max-iterations cần tham số số" >&2
        echo "" >&2
        echo "   Ví dụ hợp lệ:" >&2
        echo "     --max-iterations 10" >&2
        echo "     --max-iterations 50" >&2
        echo "     --max-iterations 0  (không giới hạn)" >&2
        exit 1
      fi
      if ! [[ "$2" =~ ^[0-9]+$ ]]; then
        echo "❌ Lỗi: --max-iterations phải là số nguyên dương hoặc 0, nhận: $2" >&2
        echo "" >&2
        echo "   Ví dụ hợp lệ:" >&2
        echo "     --max-iterations 10" >&2
        echo "     --max-iterations 50" >&2
        echo "     --max-iterations 0  (không giới hạn)" >&2
        echo "" >&2
        echo "   Không hợp lệ: số thập phân (10.5), số âm (-5), chữ" >&2
        exit 1
      fi
      MAX_ITERATIONS="$2"
      shift 2
      ;;
    --completion-promise)
      if [[ -z "${2:-}" ]]; then
        echo "❌ Lỗi: --completion-promise cần tham số text" >&2
        echo "" >&2
        echo "   Ví dụ hợp lệ:" >&2
        echo "     --completion-promise 'XONG'" >&2
        echo "     --completion-promise 'TÁC VỤ HOÀN THÀNH'" >&2
        echo "" >&2
        echo "   Lưu ý: Promise nhiều từ phải đặt trong ngoặc kép!" >&2
        exit 1
      fi
      COMPLETION_PROMISE="$2"
      shift 2
      ;;
    *)
      # Tham số không phải option → thu thập làm phần prompt
      PROMPT_PARTS+=("$1")
      shift
      ;;
  esac
done

# Ghép tất cả phần prompt thành một chuỗi
PROMPT="${PROMPT_PARTS[*]}"

# Kiểm tra prompt không rỗng
if [[ -z "$PROMPT" ]]; then
  echo "❌ Lỗi: Không có prompt" >&2
  echo "" >&2
  echo "   Ralph cần mô tả tác vụ để làm việc." >&2
  echo "" >&2
  echo "   Ví dụ:" >&2
  echo "     /ralph-loop Xây REST API cho todo" >&2
  echo "     /ralph-loop Sửa bug xác thực --max-iterations 20" >&2
  echo "     /ralph-loop --completion-promise 'XONG' Refactor code" >&2
  echo "" >&2
  echo "   Xem tất cả tùy chọn: /ralph-loop --help" >&2
  exit 1
fi

# --- TẠO FILE TRẠNG THÁI ---
# File này là "tín hiệu" cho stop-hook.sh biết vòng lặp đang hoạt động
mkdir -p .claude

# Đặt completion promise trong ngoặc kép cho YAML nếu chứa ký tự đặc biệt
if [[ -n "$COMPLETION_PROMISE" ]] && [[ "$COMPLETION_PROMISE" != "null" ]]; then
  COMPLETION_PROMISE_YAML="\"$COMPLETION_PROMISE\""
else
  COMPLETION_PROMISE_YAML="null"
fi

# Tạo file trạng thái dạng Markdown với YAML frontmatter
cat > .claude/ralph-loop.local.md <<EOF
---
active: true
iteration: 1
max_iterations: $MAX_ITERATIONS
completion_promise: $COMPLETION_PROMISE_YAML
started_at: "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
---

$PROMPT
EOF

# --- XUẤT THÔNG BÁO THIẾT LẬP ---
cat <<EOF
🔄 Vòng lặp Ralph đã kích hoạt trong phiên này!

Lần lặp: 1
Số lần lặp tối đa: $(if [[ $MAX_ITERATIONS -gt 0 ]]; then echo $MAX_ITERATIONS; else echo "không giới hạn"; fi)
Completion promise: $(if [[ "$COMPLETION_PROMISE" != "null" ]]; then echo "${COMPLETION_PROMISE//\"/} (CHỈ xuất khi ĐÚNG - không được nói dối!)"; else echo "không có (chạy mãi mãi)"; fi)

Stop hook đã hoạt động. Khi bạn cố thoát, CÙNG PROMPT sẽ được
đưa lại cho bạn. Bạn sẽ thấy công việc trước đó trong file, tạo
vòng lặp tự tham chiếu nơi bạn cải thiện lặp đi lặp lại cùng tác vụ.

Để giám sát: head -10 .claude/ralph-loop.local.md

⚠️  CẢNH BÁO: Vòng lặp này không thể dừng thủ công! Nó sẽ chạy vô hạn
    trừ khi bạn đặt --max-iterations hoặc --completion-promise.

🔄
EOF

# Xuất prompt ban đầu nếu có
if [[ -n "$PROMPT" ]]; then
  echo ""
  echo "$PROMPT"
fi

# Hiển thị yêu cầu completion promise nếu được đặt
if [[ "$COMPLETION_PROMISE" != "null" ]]; then
  echo ""
  echo "═══════════════════════════════════════════════════════════"
  echo "QUAN TRỌNG - Completion Promise của vòng lặp Ralph"
  echo "═══════════════════════════════════════════════════════════"
  echo ""
  echo "Để hoàn thành vòng lặp, xuất CHÍNH XÁC text này:"
  echo "  <promise>$COMPLETION_PROMISE</promise>"
  echo ""
  echo "YÊU CẦU NGHIÊM NGẶT (KHÔNG ĐƯỢC VI PHẠM):"
  echo "  ✓ Dùng tag XML <promise> CHÍNH XÁC như trên"
  echo "  ✓ Câu phát biểu PHẢI hoàn toàn và rõ ràng là ĐÚNG"
  echo "  ✓ KHÔNG xuất câu phát biểu sai để thoát vòng lặp"
  echo "  ✓ KHÔNG nói dối ngay cả khi bạn nghĩ nên thoát"
  echo ""
  echo "QUAN TRỌNG - Không phá vỡ vòng lặp:"
  echo "  Ngay cả khi bạn tin mình bị kẹt, tác vụ không thể,"
  echo "  hoặc đã chạy quá lâu - bạn KHÔNG ĐƯỢC xuất câu"
  echo "  promise sai. Vòng lặp được thiết kế để tiếp tục"
  echo "  cho đến khi promise THỰC SỰ ĐÚNG. Tin vào quy trình."
  echo ""
  echo "  Nếu vòng lặp nên dừng, câu promise sẽ trở thành"
  echo "  đúng một cách tự nhiên. Không ép buộc bằng cách nói dối."
  echo "═══════════════════════════════════════════════════════════"
fi
