#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
timeline.py — tính timeline thật cho VID-001 từ file giọng đọc.

- Đọc edit/*.tsv (thời lượng ƯỚC TÍNH theo kịch bản).
- Nếu có file giọng assets/vo/VO_<seg>.*: thời lượng đoạn = thời lượng file giọng + tail_pad,
  rồi co/giãn tỉ lệ mọi shot, lớp chữ, SFX, nhạc và phụ đề nằm trong đoạn đó.
- In bảng đo thời lượng / tốc độ đọc (chữ/phút) và cảnh báo nếu tổng > 12:00.
- Ghi kết quả ra <out>/ để build.sh dùng.

Chỉ dùng thư viện chuẩn + ffprobe.
"""
import argparse, csv, os, re, subprocess, sys

FPS = 30
LIMIT = 720.0  # 12:00
EXT_IMG = [".png", ".jpg", ".jpeg", ".webp"]
EXT_AUD = [".wav", ".mp3", ".m4a", ".flac", ".aac", ".ogg"]
EXT_VID = [".mp4", ".mov", ".webm", ".mkv"]


def read_tsv(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            rows.append(line.rstrip("\n").split("\t"))
    return rows


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except ValueError:
        sys.exit("Không đọc được thời lượng: %s" % path)


def resolve(assets, rel, exts):
    """rel không cần đuôi. Trả về đường dẫn tuyệt đối hoặc None."""
    base = os.path.join(assets, rel)
    if os.path.splitext(rel)[1] and os.path.isfile(base):
        return base
    stem = os.path.splitext(base)[0] if os.path.splitext(rel)[1] else base
    for e in exts:
        if os.path.isfile(stem + e):
            return stem + e
    return None


def srt_parse(path):
    txt = open(path, encoding="utf-8").read().replace("\r\n", "\n").strip()
    cues = []
    for b in re.split(r"\n\s*\n", txt):
        L = b.split("\n")
        if len(L) < 2 or "-->" not in L[1]:
            continue
        a, c = [x.strip() for x in L[1].split("-->")]
        cues.append([ts(a), ts(c), "\n".join(L[2:])])
    return cues


def ts(s):
    h, m, r = s.split(":")
    sec, ms = r.replace(".", ",").split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000.0


def srt_t(sec):
    ms = int(round(max(0, sec) * 1000))
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)


def mmss(sec):
    return "%d:%04.1f" % (int(sec // 60), sec % 60)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vid", required=True, help="thư mục VID")
    ap.add_argument("--assets", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--allow-missing", action="store_true", help="cho phép thiếu asset (bản nháp/animatic)")
    a = ap.parse_args()
    edit = os.path.join(a.vid, "edit")
    os.makedirs(a.out, exist_ok=True)
    missing, warn = [], []

    # ---- segments ----
    segs = []
    for r in read_tsv(os.path.join(edit, "segments.tsv")):
        seg, vo, est, tail = r[0], r[1], float(r[2]), float(r[3])
        chap = r[4] if len(r) > 4 and r[4] != "-" else None
        path, vodur = None, None
        if vo != "-":
            path = resolve(a.assets, "vo/" + vo, EXT_AUD)
            if path:
                vodur = probe(path)
            else:
                missing.append("vo/%s.(wav|mp3|m4a)" % vo)
        dur = (vodur + tail) if vodur is not None else est
        segs.append(dict(seg=seg, vo=path, est=est, tail=tail, vodur=vodur, dur=dur, chap=chap))
    t = te = 0.0
    S = {}
    for s in segs:
        s["start"], s["est_start"] = t, te
        s["k"] = s["dur"] / s["est"]
        t += s["dur"]; te += s["est"]
        S[s["seg"]] = s
    total = t

    def amap(seg, off):
        s = S[seg]
        return s["start"] + float(off) * s["k"]

    def emap(tt):
        """map thời điểm ước tính (tuyệt đối) sang thời điểm thật"""
        for s in segs:
            if s["est_start"] <= tt < s["est_start"] + s["est"] or s is segs[-1]:
                return s["start"] + (tt - s["est_start"]) * s["k"]

    # ---- shots ----
    rows = read_tsv(os.path.join(edit, "shots.tsv"))
    est_sum = {}
    for r in rows:
        est_sum[r[1]] = est_sum.get(r[1], 0) + float(r[2])
    for seg, v in est_sum.items():
        if abs(v - S[seg]["est"]) > 0.01:
            warn.append("Tổng shot của %s = %.2fs khác est_dur %.2fs" % (seg, v, S[seg]["est"]))
    acc = {}
    with open(os.path.join(a.out, "shots.tsv"), "w", encoding="utf-8") as f:
        for shot, seg, est, src, motion, fx in rows:
            off = acc.get(seg, 0.0)
            st, en = amap(seg, off), amap(seg, off + float(est))
            acc[seg] = off + float(est)
            frames = int(round(en * FPS)) - int(round(st * FPS))
            kind, path = "missing", "-"
            if src == "black":
                kind = "black"
            else:
                for cand in src.split("|"):
                    if cand.startswith("clips/"):
                        p = resolve(a.assets, cand, EXT_VID)
                        if p: kind, path = "clip", p; break
                    else:
                        p = resolve(a.assets, cand, EXT_IMG)
                        if p: kind, path = "img", p; break
                if kind == "missing":
                    missing.append(src.split("|")[-1] + ".png" + ("  (hoặc " + src.split("|")[0] + ".mp4)" if "|" in src else ""))
            ov = resolve(a.assets, "overlays/" + shot, [".png"]) or "-"
            f.write("\t".join([shot, str(frames), "%.3f" % (frames / FPS), kind, path, ov, motion, fx]) + "\n")

    # ---- VO placement ----
    with open(os.path.join(a.out, "vo.tsv"), "w", encoding="utf-8") as f:
        for s in segs:
            if s["vo"]:
                f.write("%.3f\t%s\n" % (s["start"], s["vo"]))

    # ---- screen overlays ----
    with open(os.path.join(a.out, "overlays.tsv"), "w", encoding="utf-8") as f:
        for oid, seg, off, dur, fn, *_ in read_tsv(os.path.join(edit, "overlays.tsv")):
            p = resolve(a.assets, "overlays/text/" + fn, [".png"])
            if not p:
                missing.append("overlays/text/" + fn)
                continue
            st = amap(seg, off); en = amap(seg, float(off) + float(dur))
            f.write("%.3f\t%.3f\t%s\n" % (st, en, p))

    # ---- music ----
    with open(os.path.join(a.out, "music.tsv"), "w", encoding="utf-8") as f:
        for mid, sf, of, st_, ot, fn, gain, *_ in read_tsv(os.path.join(edit, "music.tsv")):
            p = resolve(a.assets, "music/" + fn, EXT_AUD)
            if not p:
                warn.append("Thiếu nhạc %s (music/%s) — bản dựng sẽ không có đoạn nhạc này" % (mid, fn))
                continue
            f.write("%.3f\t%.3f\t%s\t%s\n" % (amap(sf, of), amap(st_, ot), p, gain))

    # ---- sfx ----
    with open(os.path.join(a.out, "sfx.tsv"), "w", encoding="utf-8") as f:
        for sid, seg, off, fn, gain, *_ in read_tsv(os.path.join(edit, "sfx.tsv")):
            p = resolve(a.assets, fn, EXT_AUD)
            if not p:
                warn.append("Thiếu SFX %s (%s) — bỏ qua" % (sid, fn))
                continue
            f.write("%s\t%.3f\t%s\t%s\n" % (sid, amap(seg, off), p, gain))

    # ---- subtitles ----
    srt = os.path.join(a.vid, "subtitles.srt")
    cues = srt_parse(srt)
    words = {}
    for c in cues:
        for s in segs:
            if s["est_start"] <= c[0] < s["est_start"] + s["est"]:
                txt = re.sub(r"<[^>]+>", "", c[2])
                words[s["seg"]] = words.get(s["seg"], 0) + len([w for w in txt.split() if w not in ("—", "-")])
                break
    with open(os.path.join(a.out, "subtitles.timed.srt"), "w", encoding="utf-8") as f:
        for i, (x, y, txt) in enumerate(cues, 1):
            f.write("%d\n%s --> %s\n%s\n\n" % (i, srt_t(emap(x)), srt_t(emap(y)), txt))

    with open(os.path.join(a.out, "total.txt"), "w") as f:
        f.write("%.3f\n" % total)

    # ---- report ----
    print("\n== Thời lượng theo đoạn ==")
    print("%-6s %8s %8s %8s %6s %7s" % ("Đoạn", "Ước tính", "Giọng", "Thực", "Chữ", "Chữ/ph"))
    tw, tv = 0, 0.0
    for s in segs:
        w = words.get(s["seg"], 0)
        wpm = ("%.0f" % (w / (s["vodur"] / 60))) if s["vodur"] and w else "-"
        if s["vodur"] and w:
            tw += w; tv += s["vodur"]
        print("%-6s %8.1f %8s %8.1f %6s %7s" % (s["seg"], s["est"], ("%.1f" % s["vodur"]) if s["vodur"] else "-", s["dur"], w or "-", wpm))
    print("Tổng thực: %s (ước tính %s)" % (mmss(total), mmss(sum(s["est"] for s in segs))))
    if tv:
        print("Tốc độ đọc trung bình (các đoạn đã có giọng): %.0f chữ/phút" % (tw / (tv / 60)))
    if all(s["vodur"] for s in segs if s["est"] and s["seg"] not in ("FB1", "FB23", "END")) and total > LIMIT:
        print("!! TỔNG > 12:00 — áp dụng danh sách cắt dự phòng trong CNT-001 (production.md mục 'Đo thời lượng').")
    print("\n== Mốc chương cho mô tả YouTube (theo timeline hiện tại) ==")
    chap_lines = []
    for s in segs:
        if s["chap"]:
            sec = int(s["start"])
            chap_lines.append("%d:%02d %s" % (sec // 60, sec % 60, s["chap"]))
    print("\n".join(chap_lines))
    with open(os.path.join(a.out, "chapters.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(chap_lines) + "\n")
    for w in warn:
        print("Cảnh báo:", w)
    with open(os.path.join(a.out, "missing.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(sorted(set(missing))) + ("\n" if missing else ""))
    if missing:
        print("\nThiếu %d asset bắt buộc (xem %s):" % (len(set(missing)), os.path.join(a.out, "missing.txt")))
        for m in sorted(set(missing))[:15]:
            print("  -", m)
        if len(set(missing)) > 15:
            print("  … và %d mục khác" % (len(set(missing)) - 15))
        if not a.allow_missing:
            sys.exit(2)


if __name__ == "__main__":
    main()
