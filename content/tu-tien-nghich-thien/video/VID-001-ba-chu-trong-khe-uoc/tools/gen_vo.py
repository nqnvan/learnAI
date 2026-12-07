#!/usr/bin/env python3
"""Tạo giọng đọc VO_* cho VID-001 bằng VieNeu-TTS v3 Turbo (chạy local, Apache 2.0).

Đọc lời từ production.md mục 7.3 (khối **`VO_xxx`** + ```text). Ký hiệu ngắt: ' / ' 0,3s, ' // ' 0,8s, ' /// ' 1,2s,
xuống dòng 0,5s. Dấu '—' đầu lời thoại không đọc.
Chạy: tools/media/.venv-tts/bin/python tools/gen_vo.py [--voice "Thái Sơn"] [--only VO_C01] [--out assets/vo] [--force]
"""
import argparse, re, sys, time
from pathlib import Path
import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent.parent
PROD = ROOT / "production.md"
PAUSE = {"///": 1.2, "//": 0.8, "/": 0.3}
LINE_PAUSE = 0.5


def parse_blocks():
    text = PROD.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^\*\*`(VO_[A-Z0-9]+)`.*?\n+```text\n(.*?)\n```", text, re.S | re.M):
        out[m.group(1)] = m.group(2)
    return out


def chunks(block):
    """-> list of (text, pause_after_seconds)"""
    res = []
    lines = [l.strip() for l in block.splitlines() if l.strip()]
    for li, line in enumerate(lines):
        line = re.sub(r"^[—–-]\s*", "", line)
        parts = re.split(r"\s+(///|//|/)(?:\s+|$)", line)
        # parts: text, sep, text, sep, ...
        for i in range(0, len(parts), 2):
            t = parts[i].strip()
            sep = parts[i + 1] if i + 1 < len(parts) else None
            pause = PAUSE[sep] if sep else (LINE_PAUSE if li < len(lines) - 1 else 0.0)
            if t:
                res.append((t, pause))
            elif res:
                res[-1] = (res[-1][0], max(res[-1][1], pause))
    return res


def trim(a, sr, thr=0.01, keep=0.05):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s = max(0, idx[0] - int(keep * sr)); e = min(len(a), idx[-1] + int(keep * sr))
    return a[s:e]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="Thái Sơn")
    ap.add_argument("--only", default="")
    ap.add_argument("--out", default=str(ROOT / "assets" / "vo"))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--tempo", type=float, default=0.9, help="ffmpeg atempo sau khi tạo (giữ cao độ); 0.9 ≈ 168 chữ/phút")
    a = ap.parse_args()

    blocks = parse_blocks()
    names = a.only.split(",") if a.only else list(blocks)
    outdir = Path(a.out); outdir.mkdir(parents=True, exist_ok=True)
    from vieneu import Vieneu
    tts = Vieneu()
    sr = tts.sample_rate
    for name in names:
        dst = outdir / f"{name}.wav"
        if dst.exists() and not a.force:
            print(f"{name}: đã có, bỏ qua"); continue
        t0 = time.time(); pieces = []
        for text, pause in chunks(blocks[name]):
            audio = np.asarray(tts.infer(text, voice=a.voice), dtype=np.float32).reshape(-1)
            pieces.append(trim(audio, sr))
            if pause:
                pieces.append(np.zeros(int(pause * sr), dtype=np.float32))
        wav = np.concatenate(pieces)
        peak = np.max(np.abs(wav)) or 1.0
        wav = wav / peak * 0.89
        sf.write(dst, wav, sr, subtype="PCM_16")
        if abs(a.tempo - 1.0) > 1e-3:
            import subprocess
            tmp = dst.with_suffix(".tmp.wav")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(dst), "-af", f"atempo={a.tempo}", str(tmp)], check=True)
            tmp.replace(dst)
            wav = sf.read(dst)[0]
        print(f"{name}: {len(wav)/sr:.1f}s, tạo trong {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    sys.exit(main())
