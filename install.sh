#!/usr/bin/env bash
# Cài ketoan-agent cho Claude Code trên máy này. Chạy lại bao nhiêu lần cũng được.
#   bash install.sh
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="$HOME/.claude/skills"
DATA_DIR="$HOME/KeToan"

command -v python3 >/dev/null || { echo "LỖI: máy chưa có Python 3. Gõ lệnh này rồi chạy lại: xcode-select --install"; exit 1; }
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' || { echo "LỖI: Python phải từ 3.9 trở lên"; exit 1; }

if [ -e "$HOME/.ketoan" ] && [ ! -L "$HOME/.ketoan" ]; then
  echo "LỖI: $HOME/.ketoan đã là thư mục thật — đổi tên nó rồi chạy lại"; exit 1
fi
ln -sfn "$ROOT" "$HOME/.ketoan"
mkdir -p "$SKILLS_DIR" "$DATA_DIR"

echo "Cài skill:"
for d in "$ROOT"/[0-9]-*/*/; do
  [ -f "$d/SKILL.md" ] || continue
  name="$(basename "$d")"; target="$SKILLS_DIR/$name"
  if [ -e "$target" ] && [ ! -L "$target" ]; then echo "  ! $name: đã có bản khác ở $target, bỏ qua"; continue; fi
  ln -sfn "${d%/}" "$target"
  echo "  + /$name"
done

if [ -d "$SKILLS_DIR/vu-agents" ]; then
  echo "Có Vubuild: dùng /vu-agents skill để tạo thêm việc riêng."
fi

cat <<EOF

XONG. Bước tiếp theo:
  1. Trong $DATA_DIR, tạo một thư mục cho công ty (ví dụ: $DATA_DIR/CongTyABC).
  2. Mở app Claude → tab Code → chọn thư mục công ty đó.
  3. Gõ:  /ketoan setup
Hướng dẫn chi tiết: $ROOT/BAT-DAU.md
EOF
