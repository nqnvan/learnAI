#!/usr/bin/env python3
"""So đầu ra qa_guard.py trên fixture với đáp án expected.md (AIC-005).

Chạy từ thư mục này: python3 -I check_fixtures.py [--tool PATH]
Mỗi RUN: chạy `qa_guard.py <lệnh> --json` (cwd = thư mục này), so EXIT, tập bội E/W
(mã + vị trí), số J, tập S; kiểm canary không có trong đầu ra. Exit 0 = khớp 100%.
"""
import collections
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CANARY = "CANARY-QA-GUARD-SECRET"


def tool_path():
    if "--tool" in sys.argv:
        return os.path.abspath(sys.argv[sys.argv.index("--tool") + 1])
    return os.path.normpath(os.path.join(HERE, "..", "..", "..", "tools", "qa-guard", "qa_guard.py"))


def parse_expected():
    text = open(os.path.join(HERE, "expected.md"), encoding="utf-8").read()
    block = text.split("## Khối đáp án (máy đọc)", 1)[1].split("```", 2)[1]
    runs, cur = [], None
    for line in block.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("RUN "):
            name, cmd = line[4:].split("|", 1)
            cur = {"name": name.strip(), "args": cmd.split(), "exit": None,
                   "E": [], "W": [], "J": None, "S": []}
            runs.append(cur)
        elif line.startswith("EXIT "):
            cur["exit"] = int(line[5:])
        elif line[:2] in ("E ", "W "):
            code, loc = line[2:].split(" ", 1)
            cur[line[0]].append((code, loc.strip()))
        elif line.startswith("J "):
            cur["J"] = int(line[2:])
        elif line.startswith("S "):
            cur["S"].append(line[2:].strip())
    return runs


def loc(f):
    s = f["path"]
    if f["line"]:
        s += ":%d" % f["line"]
        if f["col"]:
            s += ":%d" % f["col"]
    return s


def main():
    tool = tool_path()
    total = ok = 0
    for r in parse_expected():
        total += 1
        p = subprocess.run([sys.executable, "-I", "-B", tool] + r["args"] + ["--json"],
                           cwd=HERE, capture_output=True, text=True)
        problems = []
        if CANARY in p.stdout or CANARY in p.stderr:
            problems.append("canary xuất hiện ở đầu ra")
        if p.returncode != r["exit"]:
            problems.append("exit %d (mong đợi %d)" % (p.returncode, r["exit"]))
        if p.returncode != 2:
            try:
                out = json.loads(p.stdout)
            except ValueError:
                problems.append("đầu ra không phải JSON: %s" % p.stderr.strip()[:200])
                out = None
            if out:
                for sev, key in (("E", "errors"), ("W", "warnings")):
                    got = collections.Counter((f["code"], loc(f)) for f in out[key])
                    exp = collections.Counter(r[sev])
                    if got != exp:
                        problems.append("%s thiếu %s, thừa %s" % (
                            sev, sorted((exp - got).elements()), sorted((got - exp).elements())))
                if r["J"] is not None and len(out["justified"]) != r["J"]:
                    problems.append("J %d (mong đợi %d)" % (len(out["justified"]), r["J"]))
                got_s = sorted(s["path"] for s in out["skipped"])
                if got_s != sorted(r["S"]):
                    problems.append("S %s (mong đợi %s)" % (got_s, sorted(r["S"])))
        if problems:
            print("KHÔNG KHỚP %s: %s" % (r["name"], "; ".join(problems)))
        else:
            ok += 1
            print("khớp %s" % r["name"])
    print("Tổng: %d/%d run khớp (%.1f%%)" % (ok, total, 100.0 * ok / max(total, 1)))
    return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
