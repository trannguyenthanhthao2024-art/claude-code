#!/bin/bash

# ============================================================
# FILE: stop-hook.sh
# MỤC ĐÍCH: Ngăn Claude thoát phiên khi vòng lặp Ralph đang hoạt động
# CÁCH HOẠT ĐỘNG:
#   1. Kiểm tra file trạng thái (.claude/ralph-loop.local.md)
#   2. Nếu không có → cho phép thoát bình thường
#   3. Nếu có → đọc trạng thái (iteration, max, promise)
#   4. Kiểm tra điều kiện dừng (max iterations, completion promise)
#   5. Nếu chưa xong → chặn thoát, đưa cùng prompt lại
# 
# ĐÂY LÀ TRÁI TIM CỦA PLUGIN RALPH WIGGUM
# Nó tạo ra vòng lặp bằng cách CHẶN Claude thoát
# và đưa lại cùng một prompt cho lần lặp tiếp theo.
# ============================================================

# set -euo pipefail: Cài đặt bash nghiêm ngặt
# -e: Thoát ngay khi có lệnh lỗi
# -u: Báo lỗi khi dùng biến chưa khai báo
# -o pipefail: Pipe thất bại nếu bất kỳ lệnh nào trong pipe thất bại
set -euo pipefail

# Đọc input từ hook qua stdin (API stop hook nâng cao)
HOOK_INPUT=$(cat)

# Kiểm tra xem vòng lặp Ralph có đang hoạt động không
RALPH_STATE_FILE=".claude/ralph-loop.local.md"

if [[ ! -f "$RALPH_STATE_FILE" ]]; then
  # Không có vòng lặp hoạt động → cho phép thoát
  exit 0
fi

# --- PHÂN TÍCH FILE TRẠNG THÁI ---
# File trạng thái có dạng Markdown với YAML frontmatter (giữa hai dấu ---)
# Ví dụ:
# ---
# iteration: 3
# max_iterations: 20
# completion_promise: "DONE"
# ---
# Nội dung prompt ở đây...

# Trích xuất phần frontmatter (YAML giữa hai dấu ---)
FRONTMATTER=$(sed -n '/^---$/,/^---$/{ /^---$/d; p; }' "$RALPH_STATE_FILE")
# Lấy số lần lặp hiện tại
ITERATION=$(echo "$FRONTMATTER" | grep '^iteration:' | sed 's/iteration: *//')
# Lấy số lần lặp tối đa
MAX_ITERATIONS=$(echo "$FRONTMATTER" | grep '^max_iterations:' | sed 's/max_iterations: *//')
# Lấy completion promise (loại bỏ dấu ngoặc kép nếu có)
COMPLETION_PROMISE=$(echo "$FRONTMATTER" | grep '^completion_promise:' | sed 's/completion_promise: *//' | sed 's/^"\(.*\)"$/\1/')

# --- KIỂM TRA TÍNH HỢP LỆ ---
# Đảm bảo iteration là số hợp lệ (tránh lỗi khi tính toán)
if [[ ! "$ITERATION" =~ ^[0-9]+$ ]]; then
  echo "⚠️  Vòng lặp Ralph: File trạng thái bị hỏng" >&2
  echo "   File: $RALPH_STATE_FILE" >&2
  echo "   Vấn đề: Trường 'iteration' không phải số hợp lệ (nhận: '$ITERATION')" >&2
  echo "" >&2
  echo "   Thường do file trạng thái bị chỉnh sửa thủ công hoặc bị hỏng." >&2
  echo "   Vòng lặp Ralph đang dừng. Chạy /ralph-loop lại để bắt đầu mới." >&2
  rm "$RALPH_STATE_FILE"
  exit 0
fi

if [[ ! "$MAX_ITERATIONS" =~ ^[0-9]+$ ]]; then
  echo "⚠️  Vòng lặp Ralph: File trạng thái bị hỏng" >&2
  echo "   File: $RALPH_STATE_FILE" >&2
  echo "   Vấn đề: Trường 'max_iterations' không phải số hợp lệ (nhận: '$MAX_ITERATIONS')" >&2
  echo "" >&2
  echo "   Thường do file trạng thái bị chỉnh sửa thủ công hoặc bị hỏng." >&2
  echo "   Vòng lặp Ralph đang dừng. Chạy /ralph-loop lại để bắt đầu mới." >&2
  rm "$RALPH_STATE_FILE"
  exit 0
fi

# --- KIỂM TRA ĐIỀU KIỆN DỪNG: ĐẠT SỐ LẦN LẶP TỐI ĐA ---
if [[ $MAX_ITERATIONS -gt 0 ]] && [[ $ITERATION -ge $MAX_ITERATIONS ]]; then
  echo "🛑 Vòng lặp Ralph: Đã đạt số lần lặp tối đa ($MAX_ITERATIONS)."
  rm "$RALPH_STATE_FILE"
  exit 0
fi

# --- ĐỌC TRANSCRIPT (BẢN GHI HỘI THOẠI) ---
# Lấy đường dẫn transcript từ hook input
TRANSCRIPT_PATH=$(echo "$HOOK_INPUT" | jq -r '.transcript_path')

if [[ ! -f "$TRANSCRIPT_PATH" ]]; then
  echo "⚠️  Vòng lặp Ralph: Không tìm thấy file transcript" >&2
  echo "   Mong đợi: $TRANSCRIPT_PATH" >&2
  echo "   Đây là bất thường, có thể do lỗi nội bộ Claude Code." >&2
  echo "   Vòng lặp Ralph đang dừng." >&2
  rm "$RALPH_STATE_FILE"
  exit 0
fi

# Đọc tin nhắn assistant cuối cùng từ transcript (định dạng JSONL - mỗi dòng một JSON)
# Kiểm tra xem có tin nhắn assistant nào không
if ! grep -q '"role":"assistant"' "$TRANSCRIPT_PATH"; then
  echo "⚠️  Vòng lặp Ralph: Không tìm thấy tin nhắn assistant trong transcript" >&2
  echo "   Transcript: $TRANSCRIPT_PATH" >&2
  echo "   Đây là bất thường, có thể do lỗi định dạng transcript" >&2
  echo "   Vòng lặp Ralph đang dừng." >&2
  rm "$RALPH_STATE_FILE"
  exit 0
fi

# Trích xuất tin nhắn assistant cuối cùng
LAST_LINE=$(grep '"role":"assistant"' "$TRANSCRIPT_PATH" | tail -1)
if [[ -z "$LAST_LINE" ]]; then
  echo "⚠️  Vòng lặp Ralph: Không thể trích xuất tin nhắn assistant cuối" >&2
  echo "   Vòng lặp Ralph đang dừng." >&2
  rm "$RALPH_STATE_FILE"
  exit 0
fi

# Phân tích JSON để lấy nội dung text
LAST_OUTPUT=$(echo "$LAST_LINE" | jq -r '
  .message.content |
  map(select(.type == "text")) |
  map(.text) |
  join("\n")
' 2>&1)

# Kiểm tra jq có thành công không
if [[ $? -ne 0 ]]; then
  echo "⚠️  Vòng lặp Ralph: Không thể phân tích JSON tin nhắn assistant" >&2
  echo "   Lỗi: $LAST_OUTPUT" >&2
  echo "   Có thể do lỗi định dạng transcript" >&2
  echo "   Vòng lặp Ralph đang dừng." >&2
  rm "$RALPH_STATE_FILE"
  exit 0
fi

if [[ -z "$LAST_OUTPUT" ]]; then
  echo "⚠️  Vòng lặp Ralph: Tin nhắn assistant không chứa nội dung text" >&2
  echo "   Vòng lặp Ralph đang dừng." >&2
  rm "$RALPH_STATE_FILE"
  exit 0
fi

# --- KIỂM TRA ĐIỀU KIỆN DỪNG: COMPLETION PROMISE ---
# Tìm tag <promise>...</promise> trong output của Claude
# Nếu nội dung khớp với completion_promise → dừng vòng lặp
if [[ "$COMPLETION_PROMISE" != "null" ]] && [[ -n "$COMPLETION_PROMISE" ]]; then
  # Trích xuất text từ tag <promise> bằng Perl
  # -0777: Đọc toàn bộ input cùng lúc
  # s flag: Cho phép . khớp với newline
  # .*? là non-greedy (lấy tag ĐẦU TIÊN)
  PROMISE_TEXT=$(echo "$LAST_OUTPUT" | perl -0777 -pe 's/.*?<promise>(.*?)<\/promise>.*/$1/s; s/^\s+|\s+$//g; s/\s+/ /g' 2>/dev/null || echo "")

  # Dùng = cho so sánh chuỗi literal (không phải pattern matching)
  if [[ -n "$PROMISE_TEXT" ]] && [[ "$PROMISE_TEXT" = "$COMPLETION_PROMISE" ]]; then
    echo "✅ Vòng lặp Ralph: Phát hiện <promise>$COMPLETION_PROMISE</promise>"
    rm "$RALPH_STATE_FILE"
    exit 0
  fi
fi

# --- CHƯA HOÀN THÀNH → TIẾP TỤC VÒNG LẶP VỚI CÙNG PROMPT ---
NEXT_ITERATION=$((ITERATION + 1))

# Trích xuất prompt (mọi thứ sau dấu --- đóng frontmatter)
# Bỏ qua dòng --- đầu, bỏ qua đến dòng --- thứ hai, rồi in phần còn lại
PROMPT_TEXT=$(awk '/^---$/{i++; next} i>=2' "$RALPH_STATE_FILE")

if [[ -z "$PROMPT_TEXT" ]]; then
  echo "⚠️  Vòng lặp Ralph: File trạng thái bị hỏng hoặc không đầy đủ" >&2
  echo "   File: $RALPH_STATE_FILE" >&2
  echo "   Vấn đề: Không tìm thấy nội dung prompt" >&2
  echo "" >&2
  echo "   Thường do:" >&2
  echo "     • File trạng thái bị chỉnh sửa thủ công" >&2
  echo "     • File bị hỏng trong quá trình ghi" >&2
  echo "" >&2
  echo "   Vòng lặp Ralph đang dừng. Chạy /ralph-loop lại để bắt đầu mới." >&2
  rm "$RALPH_STATE_FILE"
  exit 0
fi

# Cập nhật số lần lặp trong frontmatter (tương thích macOS và Linux)
# Tạo file tạm, sau đó thay thế nguyên tử (atomic replace)
TEMP_FILE="${RALPH_STATE_FILE}.tmp.$$"
sed "s/^iteration: .*/iteration: $NEXT_ITERATION/" "$RALPH_STATE_FILE" > "$TEMP_FILE"
mv "$TEMP_FILE" "$RALPH_STATE_FILE"

# Xây dựng thông báo hệ thống với số lần lặp và thông tin promise
if [[ "$COMPLETION_PROMISE" != "null" ]] && [[ -n "$COMPLETION_PROMISE" ]]; then
  SYSTEM_MSG="🔄 Ralph lần lặp $NEXT_ITERATION | Để dừng: xuất <promise>$COMPLETION_PROMISE</promise> (CHỈ khi câu phát biểu là ĐÚNG - không được nói dối để thoát!)"
else
  SYSTEM_MSG="🔄 Ralph lần lặp $NEXT_ITERATION | Không có completion promise - vòng lặp chạy vô hạn"
fi

# Xuất JSON để chặn dừng và đưa prompt lại
# Trường "reason" chứa prompt sẽ được gửi lại cho Claude
jq -n \
  --arg prompt "$PROMPT_TEXT" \
  --arg msg "$SYSTEM_MSG" \
  '{
    "decision": "block",
    "reason": $prompt,
    "systemMessage": $msg
  }'

# Exit 0 = hook thực thi thành công
exit 0
