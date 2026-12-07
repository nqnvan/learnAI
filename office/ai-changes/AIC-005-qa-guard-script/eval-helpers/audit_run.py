#!/usr/bin/env python3
"""Chạy một script Python dưới audit hook, chấm theo realpath (công cụ tạm cho AIC-005; không triển khai).

Cách chạy:
    python3 -I -B audit_run.py [--allow-write FILE]... [--out REPORT.json] -- <script.py> <đối số...>

Ghi lại (không chặn):
- open: chấm theo realpath; mở ghi (mode w/a/x/+ hoặc cờ O_WRONLY/O_RDWR/O_CREAT/O_TRUNC) ngoài --allow-write;
  mở có thành phần đường dẫn là symlink ("qua symlink").
- os.listdir / os.scandir: chấm theo realpath.
- os.stat (theo symlink): chấm theo realpath; os.lstat: realpath(thư mục cha) + tên.
- DirEntry.is_dir()/is_file()/stat() gọi với follow_symlinks=True trên entry là symlink (stat ngầm theo symlink).
- mạng (socket.*), tiến trình con (subprocess.Popen, os.system, os.exec, os.posix_spawn, os.fork),
  xóa/đổi tên/tạo thư mục/symlink (os.remove, os.unlink, os.rmdir, os.rename, os.replace, os.mkdir, os.symlink, shutil.*).
"Cấm" = realpath có thành phần `.secrets` hoặc `node_modules` hoặc tên giống bí mật (credential|secret|password|token…).
In báo cáo JSON; exit = exit của script.
"""
import json
import os
import re
import runpy
import sys

_lstat = os.lstat
_stat = os.stat
_realpath = os.path.realpath
_scandir = os.scandir
SECRET = re.compile(r"(credential|secret|password|passwd|token|apikey|api-key|\.env$|\.pem$|\.key$)", re.I)
FORBID = {".secrets", "node_modules"}
OTHER = ("socket.", "subprocess.", "os.system", "os.exec", "os.posix_spawn", "os.fork",
         "os.remove", "os.unlink", "os.rmdir", "os.rename", "os.mkdir", "os.symlink", "shutil.")

rep = {"open_read": 0, "open_write": [], "open_forbidden": [], "open_via_symlink": [],
       "list_forbidden": [], "stat_forbidden": [], "direntry_follow_symlink": [],
       "other_events": [], "n_events": 0}
allow = set()
busy = [False]


def forbidden(real):
    return any(c in FORBID or SECRET.search(c) for c in real.split(os.sep) if c)


def via_symlink(p):
    cur = os.sep
    for c in os.path.abspath(p).split(os.sep):
        if not c:
            continue
        cur = os.path.join(cur, c)
        try:
            if (_lstat(cur).st_mode & 0o170000) == 0o120000:
                return True
        except OSError:
            return False
    return False


def hook(event, args):
    if busy[0]:
        return
    busy[0] = True
    try:
        rep["n_events"] += 1
        if event == "open":
            path, mode, flags = args
            if not isinstance(path, (str, bytes)):
                return
            path = os.fsdecode(path)
            real = _realpath(path)
            w = (isinstance(mode, str) and any(c in mode for c in "wax+")) or \
                (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC))
            if w:
                if real not in allow:
                    rep["open_write"].append(path)
            else:
                rep["open_read"] += 1
            if forbidden(real):
                rep["open_forbidden"].append(path)
            if via_symlink(path):
                rep["open_via_symlink"].append(path)
        elif event in ("os.listdir", "os.scandir"):
            p = args[0]
            if isinstance(p, (str, bytes)) and forbidden(_realpath(os.fsdecode(p))):
                rep["list_forbidden"].append((event, os.fsdecode(p)))
        elif event.startswith(OTHER):
            rep["other_events"].append(event)
    finally:
        busy[0] = False


def w_stat(path, *a, **k):
    if not busy[0] and isinstance(path, (str, bytes)):
        busy[0] = True
        try:
            follow = k.get("follow_symlinks", True)
            p = os.fsdecode(path)
            real = _realpath(p) if follow else os.path.join(_realpath(os.path.dirname(os.path.abspath(p))), os.path.basename(p))
            if forbidden(real):
                rep["stat_forbidden"].append(("stat" if follow else "lstat", p))
        finally:
            busy[0] = False
    return _stat(path, *a, **k)


def w_lstat(path, *a, **k):
    k["follow_symlinks"] = False
    return w_stat(path, *a, **k)


class Entry(object):
    def __init__(self, e):
        self._e = e
        self.name = e.name
        self.path = e.path

    def _chk(self, what, follow):
        if follow and self._e.is_symlink():
            rep["direntry_follow_symlink"].append((what, self.path))

    def is_dir(self, follow_symlinks=True):
        self._chk("is_dir", follow_symlinks)
        return self._e.is_dir(follow_symlinks=follow_symlinks)

    def is_file(self, follow_symlinks=True):
        self._chk("is_file", follow_symlinks)
        return self._e.is_file(follow_symlinks=follow_symlinks)

    def stat(self, follow_symlinks=True):
        self._chk("stat", follow_symlinks)
        return self._e.stat(follow_symlinks=follow_symlinks)

    def is_junction(self):
        return False

    def is_symlink(self):
        return self._e.is_symlink()

    def inode(self):
        return self._e.inode()

    def __fspath__(self):
        return self.path


class ScanIt(object):
    def __init__(self, it):
        self._it = it

    def __iter__(self):
        return self

    def __next__(self):
        return Entry(next(self._it))

    def __enter__(self):
        self._it.__enter__()
        return self

    def __exit__(self, *a):
        return self._it.__exit__(*a)

    def close(self):
        self._it.close()


def w_scandir(path="."):
    return ScanIt(_scandir(path))


def main():
    argv = sys.argv[1:]
    out = None
    while argv and argv[0] != "--":
        a = argv.pop(0)
        if a == "--allow-write":
            allow.add(_realpath(argv.pop(0)))
        elif a == "--out":
            out = argv.pop(0)
    argv = argv[1:]
    os.stat = w_stat
    os.lstat = w_lstat
    os.scandir = w_scandir
    sys.addaudithook(hook)
    sys.argv = argv
    code = 0
    try:
        runpy.run_path(argv[0], run_name="__main__")
    except SystemExit as e:
        code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    os.stat, os.lstat, os.scandir = _stat, _lstat, _scandir
    summary = {k: (len(v) if isinstance(v, list) else v) for k, v in rep.items()}
    detail = {k: v for k, v in rep.items() if isinstance(v, list) and v}
    text = json.dumps({"exit": code, "summary": summary, "detail": detail}, ensure_ascii=False, indent=1)
    if out:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    else:
        sys.stderr.write("AUDIT " + text + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
