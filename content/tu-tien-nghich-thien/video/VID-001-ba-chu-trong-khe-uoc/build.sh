#!/usr/bin/env bash
# =============================================================================
# build.sh — dựng VID-001 "Ba Chữ Trong Khế Ước" (YouTube 16:9, 1920x1080, 30fps)
#
# Ảnh tĩnh AI + chuyển động Ken Burns (ffmpeg zoompan) + vài clip AI tùy chọn
# + giọng đọc theo từng đoạn + nhạc nền (tự hạ khi có giọng) + SFX
# + lớp chữ dựng (PNG) + phụ đề.
#
# Cách dùng (chạy trong Terminal, ở bất kỳ đâu):
#   ./build.sh --check        chỉ đo thời lượng giọng đọc + liệt kê asset còn thiếu
#   ./build.sh --animatic     bản nháp 960x540: asset thiếu thay bằng khung xám, để duyệt nhịp
#   ./build.sh                bản thật 1920x1080 -> output/VID-001-youtube.mp4
#
# Biến môi trường tùy chọn:
#   BURN_SUBS=1   đốt phụ đề vào hình (cần ffmpeg có filter 'subtitles' / libass)
#   FORCE=1       render lại mọi shot (bỏ cache)
#   ASSETS=...    thư mục asset khác (mặc định ./assets)
#   WORK=...      thư mục tạm (mặc định ./build)
#
# Mọi lệnh ffmpeg đã chạy được ghi vào $WORK/commands.log
# -> dán phần tóm tắt vào production.md mục "Lệnh dựng đã chạy".
# =============================================================================
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ASSETS="${ASSETS:-$HERE/assets}"
WORK="${WORK:-$HERE/build}"
OUTDIR="${OUTDIR:-$HERE/output}"
MODE="full"
case "${1:-}" in
  --check) MODE="check" ;;
  --animatic|--preview) MODE="animatic" ;;
  "") ;;
  *) echo "Tham số không hợp lệ: $1"; sed -n '2,25p' "$0"; exit 1 ;;
esac

FPS=30
if [ "$MODE" = "animatic" ]; then
  W=960; H=540; CRF_SHOT=28; PRESET_SHOT=ultrafast; CRF_OUT=28; PRESET_OUT=veryfast
  OUTFILE="$OUTDIR/VID-001-animatic.mp4"
else
  W=1920; H=1080; CRF_SHOT=16; PRESET_SHOT=veryfast; CRF_OUT=18; PRESET_OUT=slow
  OUTFILE="$OUTDIR/VID-001-youtube.mp4"
fi
# Ảnh nguồn được phóng lên KB lần khung ra trước khi zoompan để chuyển động mượt
KB=2; SW=$((W*KB)); SH=$((H*KB))

LOG="$WORK/commands.log"
TL="$WORK/timeline"
mkdir -p "$WORK/shots" "$TL" "$OUTDIR"

run() { printf '%q ' "$@" >> "$LOG"; printf '\n\n' >> "$LOG"; "$@"; }
ff() { run ffmpeg -hide_banner -loglevel error -nostdin -y "$@"; }

# ---------------------------------------------------------------- 0. kiểm tra
command -v ffmpeg >/dev/null || { echo "Chưa cài ffmpeg (brew install ffmpeg)"; exit 1; }
command -v ffprobe >/dev/null || { echo "Chưa có ffprobe"; exit 1; }
command -v python3 >/dev/null || { echo "Chưa có python3"; exit 1; }
echo "# build $(date '+%Y-%m-%d %H:%M:%S') mode=$MODE $(ffmpeg -version | head -1)" >> "$LOG"

# ---------------------------------------------------------------- 1. timeline
ALLOW=""
[ "$MODE" != "full" ] && ALLOW="--allow-missing"
set +e
python3 "$HERE/tools/timeline.py" --vid "$HERE" --assets "$ASSETS" --out "$TL" $ALLOW
rc=$?
set -e
if [ "$MODE" = "check" ]; then exit 0; fi
if [ $rc -ne 0 ]; then
  echo "Dừng: còn thiếu asset. Chạy './build.sh --animatic' để dựng nháp với khung xám."; exit $rc
fi
TOTAL="$(cat "$TL/total.txt")"

# ---------------------------------------------------------------- 2. render từng shot
# Biểu thức zoompan: 'on' = số khung hiện tại, D = tổng khung - 1
kb_expr() { # $1=motion $2=D
  local m="$1" D="$2"
  local cx="iw/2-(iw/zoom/2)" cy="ih/2-(ih/zoom/2)"
  case "$m" in
    zin)  echo "z='1.0+0.12*on/$D':x='$cx':y='$cy'" ;;
    zout) echo "z='1.12-0.12*on/$D':x='$cx':y='$cy'" ;;
    pr)   echo "z='1.12':x='(iw-iw/zoom)*on/$D':y='$cy'" ;;
    pl)   echo "z='1.12':x='(iw-iw/zoom)*(1-on/$D)':y='$cy'" ;;
    pd)   echo "z='1.12':x='$cx':y='(ih-ih/zoom)*on/$D'" ;;
    pu)   echo "z='1.12':x='$cx':y='(ih-ih/zoom)*(1-on/$D)'" ;;
    st)   echo "z='1.03':x='$cx':y='$cy'" ;;
    zto:*) # zto:X:Y:Z1:Z2 — đẩy vào điểm (X,Y) theo tỉ lệ ảnh nguồn
      IFS=: read -r _ X Y Z1 Z2 <<< "$m"
      echo "z='$Z1+($Z2-$Z1)*on/$D':x='max(0,min(iw-iw/zoom,$X*iw-iw/zoom/2))':y='max(0,min(ih-ih/zoom,$Y*ih-ih/zoom/2))'" ;;
    *) echo "z='1.0':x='0':y='0'" ;;
  esac
}
fx_chain() { # $1=fx (vd 'fb+in') $2=dur -> chuỗi bắt đầu bằng ',' hoặc rỗng
  local fx="$1" dur="$2" out="" f
  [ "$fx" = "-" ] && { echo ""; return; }
  local IFS='+'
  for f in $fx; do
    case "$f" in
      fb)    out="$out,eq=saturation=0.25:contrast=1.08,vignette=angle=PI/4" ;;
      warm)  out="$out,colorbalance=rs=0.12:gs=0.04:bs=-0.12" ;;
      night) out="$out,eq=brightness=-0.08:saturation=0.75,colorbalance=rs=-0.05:bs=0.12" ;;
      in)    out="$out,fade=t=in:st=0:d=0.6" ;;
      out)   out="$out,fade=t=out:st=$(awk -v d="$dur" 'BEGIN{printf "%.3f", (d>0.7?d-0.6:0)}'):d=0.6" ;;
    esac
  done
  echo "$out"
}

: > "$WORK/concat.txt"
n=0
while IFS=$'\t' read -r SHOT FR DUR KIND SRC OV MOTION FX; do
  n=$((n+1))
  OUTSEG="$WORK/shots/${SHOT}.f${FR}.${W}.mp4"
  echo "file '$OUTSEG'" >> "$WORK/concat.txt"
  if [ -z "${FORCE:-}" ] && [ -f "$OUTSEG" ] \
     && { [ "$SRC" = "-" ] || [ "$OUTSEG" -nt "$SRC" ]; } \
     && { [ "$OV" = "-" ] || [ "$OUTSEG" -nt "$OV" ]; }; then
    continue
  fi
  D=$((FR>1 ? FR-1 : 1))
  FXC="$(fx_chain "$FX" "$DUR")"
  ENC=(-c:v libx264 -preset "$PRESET_SHOT" -crf "$CRF_SHOT" -pix_fmt yuv420p -r "$FPS" -an)
  printf '  [%3d] %-8s %-7s %5ss %s\n' "$n" "$SHOT" "$KIND" "$DUR" "$MOTION"
  case "$KIND" in
    img)
      KBX="$(kb_expr "$MOTION" "$D")"
      BASE="scale=${SW}:${SH}:force_original_aspect_ratio=increase,crop=${SW}:${SH},setsar=1"
      ZP="zoompan=${KBX}:d=${FR}:s=${W}x${H}:fps=${FPS},setsar=1,format=yuv420p${FXC}"
      if [ "$OV" != "-" ]; then
        # lớp chữ gắn vào cảnh (vd dòng 17 trên bức Lệ chung): ghép TRƯỚC khi chuyển động
        ff -i "$SRC" -i "$OV" -filter_complex \
          "[0:v]${BASE}[b];[1:v]scale=${SW}:${SH}[o];[b][o]overlay=0:0:format=auto,${ZP}[v]" \
          -map "[v]" -frames:v "$FR" "${ENC[@]}" "$OUTSEG"
      else
        ff -i "$SRC" -filter_complex "[0:v]${BASE},${ZP}[v]" -map "[v]" -frames:v "$FR" "${ENC[@]}" "$OUTSEG"
      fi ;;
    clip)
      [ "$OV" != "-" ] && echo "    (bỏ qua overlay cảnh cho clip $SHOT)"
      ff -i "$SRC" -vf "scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},fps=${FPS},tpad=stop_mode=clone:stop_duration=${DUR},setsar=1,format=yuv420p${FXC}" \
        -frames:v "$FR" "${ENC[@]}" "$OUTSEG" ;;
    black)
      ff -f lavfi -i "color=c=black:s=${W}x${H}:r=${FPS}" -vf "format=yuv420p" -frames:v "$FR" "${ENC[@]}" "$OUTSEG" ;;
    missing)
      # khung xám (đậm/nhạt xen kẽ để thấy điểm cắt) — chỉ dùng cho animatic
      if [ $((n % 2)) -eq 0 ]; then C=0x3a3a40; else C=0x55555c; fi
      ff -f lavfi -i "color=c=${C}:s=${W}x${H}:r=${FPS}" -vf "format=yuv420p${FXC}" -frames:v "$FR" "${ENC[@]}" "$OUTSEG" ;;
  esac
done < "$TL/shots.tsv"

# ---------------------------------------------------------------- 3. nối hình
ff -f concat -safe 0 -i "$WORK/concat.txt" -c copy "$WORK/video_noaudio.mp4"

# ---------------------------------------------------------------- 4. âm thanh
AF="aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
ms() { awk -v t="$1" 'BEGIN{printf "%d", t*1000}'; }

# 4a. giọng đọc: đặt từng file VO_xx vào đúng mốc đầu đoạn
IN=(); FC=""; L=""; i=0
while IFS=$'\t' read -r ST P; do
  IN+=(-i "$P"); FC="$FC[$i:a]$AF,adelay=delays=$(ms "$ST"):all=1[v$i];"; L="$L[v$i]"; i=$((i+1))
done < "$TL/vo.tsv"
if [ $i -gt 0 ]; then
  ff "${IN[@]}" -filter_complex "${FC}${L}amix=inputs=$i:normalize=0:dropout_transition=0,apad,atrim=0:${TOTAL}[a]" -map "[a]" -c:a pcm_s16le "$WORK/vo.wav"
else
  ff -f lavfi -i "anullsrc=r=48000:cl=stereo" -t "$TOTAL" -c:a pcm_s16le "$WORK/vo.wav"
fi

# 4b. nhạc nền: mỗi cue lặp/cắt cho vừa đoạn, fade vào/ra, đặt đúng mốc
IN=(); FC=""; L=""; i=0
while IFS=$'\t' read -r ST EN P G; do
  LEN=$(awk -v a="$ST" -v b="$EN" 'BEGIN{printf "%.3f", b-a}')
  FO=$(awk -v l="$LEN" 'BEGIN{printf "%.3f", (l>2.5?l-2:0)}')
  IN+=(-stream_loop -1 -i "$P")
  FC="$FC[$i:a]$AF,atrim=0:$LEN,afade=t=in:st=0:d=1.5,afade=t=out:st=$FO:d=2,volume=${G}dB,adelay=delays=$(ms "$ST"):all=1[m$i];"
  L="$L[m$i]"; i=$((i+1))
done < "$TL/music.tsv"
if [ $i -gt 0 ]; then
  ff "${IN[@]}" -filter_complex "${FC}${L}amix=inputs=$i:normalize=0:dropout_transition=0,apad,atrim=0:${TOTAL}[a]" -map "[a]" -c:a pcm_s16le "$WORK/music.wav"
else
  ff -f lavfi -i "anullsrc=r=48000:cl=stereo" -t "$TOTAL" -c:a pcm_s16le "$WORK/music.wav"
fi

# 4c. SFX + tiếng vọng flashback (id ECHO* -> thêm aecho)
IN=(); FC=""; L=""; i=0
while IFS=$'\t' read -r ID ST P G; do
  EXTRA=""; case "$ID" in ECHO*) EXTRA=",aecho=0.8:0.7:90|180:0.35|0.2" ;; esac
  IN+=(-i "$P"); FC="$FC[$i:a]$AF${EXTRA},volume=${G}dB,adelay=delays=$(ms "$ST"):all=1[s$i];"; L="$L[s$i]"; i=$((i+1))
done < "$TL/sfx.tsv"
if [ $i -gt 0 ]; then
  ff "${IN[@]}" -filter_complex "${FC}${L}amix=inputs=$i:normalize=0:dropout_transition=0,apad,atrim=0:${TOTAL}[a]" -map "[a]" -c:a pcm_s16le "$WORK/sfx.wav"
else
  ff -f lavfi -i "anullsrc=r=48000:cl=stereo" -t "$TOTAL" -c:a pcm_s16le "$WORK/sfx.wav"
fi

# 4d. trộn: nhạc tự hạ (ducking) khi có giọng; chuẩn hóa -14 LUFS cho YouTube
ff -i "$WORK/vo.wav" -i "$WORK/music.wav" -i "$WORK/sfx.wav" -filter_complex \
  "[0:a]asplit=2[vo][sc];[1:a][sc]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=500[duck];[vo][duck][2:a]amix=inputs=3:normalize=0:dropout_transition=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" \
  -map "[a]" -c:a pcm_s16le "$WORK/mix.wav"

# ---------------------------------------------------------------- 5. lớp chữ + phụ đề + xuất
IN=(-i "$WORK/video_noaudio.mp4" -i "$WORK/mix.wav"); FC=""; PREV="0:v"; i=2; k=0
while IFS=$'\t' read -r ST EN P; do
  # PNG lặp đúng bằng thời lượng hiện, mờ vào/ra 0.3s, dời tới mốc ST
  LEN=$(awk -v a="$ST" -v b="$EN" 'BEGIN{printf "%.3f", b-a}')
  FO=$(awk -v l="$LEN" 'BEGIN{printf "%.3f", (l>0.7?l-0.3:0)}')
  IN+=(-loop 1 -framerate "$FPS" -t "$LEN" -i "$P")
  FC="$FC[$i:v]scale=${W}:${H},format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=$FO:d=0.3:alpha=1,setpts=PTS-STARTPTS+$ST/TB[o$k];"
  FC="$FC[$PREV][o$k]overlay=0:0:eof_action=pass[t$k];"
  PREV="t$k"; i=$((i+1)); k=$((k+1))
done < "$TL/overlays.tsv"
SUBF=""
if [ "${BURN_SUBS:-0}" = "1" ]; then
  if ffmpeg -hide_banner -filters 2>/dev/null | grep -qE '^ *[A-Z.|]+ +subtitles '; then
    SRTESC="$(printf '%s' "$TL/subtitles.timed.srt" | sed "s/'/\\\\'/g; s/:/\\\\:/g")"
    SUBF=",subtitles=filename='${SRTESC}':force_style='FontName=Be Vietnam Pro,FontSize=20,Outline=2,Shadow=0,MarginV=36'"
  else
    echo "!! ffmpeg này không có filter 'subtitles' (thiếu libass) -> KHÔNG đốt phụ đề. Tải file .srt lên YouTube làm phụ đề CC."
  fi
fi
FC="${FC}[$PREV]null${SUBF}[vout]"
ff "${IN[@]}" -filter_complex "$FC" -map "[vout]" -map 1:a \
  -c:v libx264 -preset "$PRESET_OUT" -crf "$CRF_OUT" -pix_fmt yuv420p -r "$FPS" \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t "$TOTAL" "$OUTFILE"

cp "$TL/subtitles.timed.srt" "${OUTFILE%.mp4}.vi.srt"
echo
echo "Xong: $OUTFILE ($(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$OUTFILE") giây)"
echo "Phụ đề đã căn theo giọng thật: ${OUTFILE%.mp4}.vi.srt"
echo "Nhật ký lệnh: $LOG"
