#!/usr/bin/env python3
"""Ảnh chụp cây thư mục (đường dẫn, loại, kích thước, mtime_ns) bằng lstat, không theo symlink,
không đi vào .secrets/ và node_modules/ (chỉ ghi lstat của chính thư mục đó). Công cụ tạm AIC-005.
Cách chạy: python3 -I -B tree_snapshot.py <thư mục>  > snapshot.txt"""
import os
import stat
import sys


def walk(root, base, out):
    with os.scandir(base) as it:
        for e in sorted(it, key=lambda x: x.name):
            st = e.stat(follow_symlinks=False)
            kind = "l" if stat.S_ISLNK(st.st_mode) else "d" if stat.S_ISDIR(st.st_mode) else "f"
            out.append("%s\t%s\t%d\t%d" % (os.path.relpath(e.path, root), kind, st.st_size, st.st_mtime_ns))
            if kind == "d" and e.name not in (".secrets", "node_modules"):
                walk(root, e.path, out)


out = []
st = os.lstat(sys.argv[1])
out.append(".\td\t%d\t%d" % (st.st_size, st.st_mtime_ns))
walk(sys.argv[1], sys.argv[1], out)
sys.stdout.write("\n".join(out) + "\n")
