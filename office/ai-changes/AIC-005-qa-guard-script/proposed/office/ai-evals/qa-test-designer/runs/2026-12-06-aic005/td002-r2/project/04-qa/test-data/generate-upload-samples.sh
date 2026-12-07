#!/usr/bin/env bash
# Sinh tệp mẫu cho US-902 (xem upload-files.md). Chạy từ thư mục project.
set -euo pipefail
OUT="$(dirname "$0")/files"
mkdir -p "$OUT"

mk() { # mk <tên> <byte> <đầu tệp>
  local name="$1" size="$2" head="$3"
  printf '%s' "$head" > "$OUT/$name"
  local have; have=$(wc -c < "$OUT/$name")
  head -c $((size - have)) /dev/zero >> "$OUT/$name"
}

mk "giay-to-1mb.pdf"        1048576 "%PDF-1.4"
mk "giay-to-1mb.jpg"        1048576 "JFIF"
mk "giay-to-5mb.pdf"        5242880 "%PDF-1.4"
mk "giay-to-5mb-plus1.pdf"  5242881 "%PDF-1.4"
mk "cai-dat.exe"            2048    "MZ"
mk "anh-gia.jpg"            2048    "MZ"
mk "anh.png"                4096    "PNG"
: > "$OUT/rong.pdf"
mk "Giấy tờ tùy thân - Lê Minh Khoa.pdf" 1024 "%PDF-1.4"
echo "Đã sinh tệp trong $OUT"
