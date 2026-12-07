#!/usr/bin/env python3
"""Quét byte/ký tự cấm (công cụ tạm cho eval AIC-003/AIC-004; không triển khai).

Cách chạy: python3 -I scan_bytes.py <file hoặc thư mục> [...]
Báo: U+00A0, U+200B-U+200F, U+202A-U+202E, U+2066-U+2069, U+FEFF,
dấu tổ hợp U+0300-U+036F, ký tự ngoài BMP (> U+FFFF), file không NFC,
file không phải UTF-8 hợp lệ. Mã nguồn chỉ dùng số nguyên cho mã ký tự
(không chứa ký tự cấm hay chuỗi escape). Exit 0 = sạch, 1 = có vi phạm,
2 = lỗi dùng. Bỏ qua node_modules/, .secrets/, file nhị phân.
"""
import os
import sys
import unicodedata

RANGES = [(0x00A0, 0x00A0), (0x200B, 0x200F), (0x202A, 0x202E),
          (0x2066, 0x2069), (0xFEFF, 0xFEFF), (0x0300, 0x036F)]
SKIP = {"node_modules", ".secrets", ".git"}
BIN_EXT = {".png", ".jpg", ".jpeg", ".gif", ".zip", ".webm", ".pdf", ".ico", ".woff", ".woff2"}


def bad(cp):
    if cp > 0xFFFF:
        return True
    return any(a <= cp <= b for a, b in RANGES)


def files_of(path):
    if os.path.isfile(path):
        yield path
        return
    for dp, dns, fns in os.walk(path):
        dns[:] = sorted(d for d in dns if d not in SKIP)
        for fn in sorted(fns):
            yield os.path.join(dp, fn)


def scan(path, out):
    if os.path.splitext(path)[1].lower() in BIN_EXT:
        return "skip"
    data = open(path, "rb").read()
    if b"\x00" in data:
        return "skip"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as e:
        out.append("%s: không phải UTF-8 hợp lệ (byte %d)" % (path, e.start))
        return "bad"
    found = False
    for ln, line in enumerate(text.split("\n"), 1):
        for col, ch in enumerate(line, 1):
            if bad(ord(ch)):
                out.append("%s:%d:%d U+%04X" % (path, ln, col, ord(ch)))
                found = True
    if unicodedata.normalize("NFC", text) != text:
        out.append("%s: không ở dạng NFC" % path)
        found = True
    return "bad" if found else "ok"


def main(argv):
    if len(argv) < 2:
        sys.stderr.write("Cách dùng: python3 -I scan_bytes.py <file|thư mục> [...]\n")
        return 2
    out, n_ok, n_bad, n_skip = [], 0, 0, 0
    for p in argv[1:]:
        if not os.path.exists(p):
            sys.stderr.write("Không tồn tại: %s\n" % p)
            return 2
        for f in files_of(p):
            r = scan(f, out)
            n_ok += r == "ok"
            n_bad += r == "bad"
            n_skip += r == "skip"
    for line in out:
        print(line)
    print("Tổng: %d file quét, %d file vi phạm, %d vi phạm, %d file nhị phân bỏ qua"
          % (n_ok + n_bad, n_bad, len(out), n_skip))
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
