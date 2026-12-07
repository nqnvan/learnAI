#!/usr/bin/env python3
"""Thu thập chỉ số pilot QA (M1-M7) từ một thư mục dự án — CHỈ ĐỌC.

Cách chạy (từ thư mục gốc văn phòng):
    python3 -I tools/qa-metrics/collect.py projects/<tên-dự-án> [--json] [--since YYYY-MM-DD]

- Chỉ dùng thư viện chuẩn Python 3; không gọi mạng; không ghi file nào.
- Chỉ đọc các nguồn cố định trong `04-qa/` và `05-release/` (xem README.md).
- Không bao giờ đi vào `.secrets/`, `node_modules/`; bỏ qua file có tên giống
  file bí mật/credentials (xem SECRET_NAME_RE).
- Không theo symlink: mọi đường dẫn trước khi mở/stat phải qua check_path()
  (không thành phần nào là symlink, thuộc SKIP_DIRS hay khớp SECRET_NAME_RE;
  realpath nằm trong realpath của thư mục dự án); mở file bằng O_NOFOLLOW;
  kiểm loại bằng lstat; duyệt thư mục bằng os.scandir với
  is_dir/is_file(follow_symlinks=False) (AIC-005: bỏ os.walk, os.path.isdir).
- M8 (thời gian/chi phí) không lấy từ dự án: xem `log.md` của pilot.

Định nghĩa và quy tắc đếm: tools/qa-metrics/README.md
(AIC-004, office/ai-changes/AIC-004-qa-pilot-metrics-vending-machine/).
"""

import json
import os
import re
import stat
import sys

SKIP_DIRS = {".secrets", "node_modules", ".git", ".qa-guard"}
SECRET_NAME_RE = re.compile(
    r"(credential|secret|password|passwd|token|apikey|api-key|\.env$|\.pem$|\.key$)",
    re.IGNORECASE,
)
TEXT_EXT = {".md", ".ts", ".js", ".mjs", ".cjs", ".tsx", ".jsx", ".py", ".txt"}

# M3: bảng từ khóa cố định -> tiêu chí cổng tự kiểm (checklist mục 5).
# Một dòng nhận xét được gán cho tiêu chí đầu tiên (thứ tự 1..5) có từ khóa khớp.
M3_KEYWORDS = [
    (1, "ID", ["trùng id", "id tc", "id không khớp", "tên file"]),
    (2, "Bước ↔ kết quả", ["kết quả mong đợi", "1-1", "kiểm chứng", "hoạt động bình thường"]),
    (3, "Dữ liệu/escape", ["escape", "unicode", "ký tự", "dữ liệu cụ thể", "dữ liệu mơ hồ",
                           "dữ liệu test", "file dữ liệu"]),
    (4, "Độ phủ trường", ["độ phủ", "chưa phủ", "thiếu tc", "tc positive", "tc negative",
                          "boundary", "giá trị biên"]),
    (5, "Metadata/truy vết", ["metadata", "automatable", "loại automation", "tags",
                              "mức rủi ro", "story/ac", "truy vết", "_traceability",
                              "ứng viên automation"]),
]

FINDING_RE = re.compile(
    r"\bfail\b|\bbug\b|nghi bug|\bcritical\b|\bhigh\b|\bmedium\b|\blow\b|\bcao\b|trung bình|thấp|\btb\b",
    re.IGNORECASE,
)
FIX_MARKER_RE = re.compile(r"đã (sửa|thêm|bổ sung|cập nhật|viết lại)", re.IGNORECASE)
CR_RE = re.compile(r"changes requested", re.IGNORECASE)
EVIDENCE_RE = re.compile(
    r"`([^`\s]+\.(?:png|jpg|jpeg|zip|txt|log|json|webm|html|md))`"
)
RUN_NAME_RE = re.compile(r"^run-\d{4}-\d{2}-\d{2}.*\.md$")
DATE_PREFIX_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})")
SPEC_NAME_RE = re.compile(r"\.(spec|test)\.(ts|js|mjs|cjs|tsx|jsx)$")
TEST_TITLE_RE = re.compile(r"""\btest(?:\.(?:only|skip|fixme|fail|slow))?\s*\(\s*(['"`])(.*?)\1""")


# ---------------------------------------------------------------- đọc file an toàn
# Lý do bỏ qua (in ở mục "Bỏ qua" của đầu ra)
R_SECRET = "tên giống bí mật"
R_SKIPDIR = "thư mục cấm"
R_LINK = "symlink"
R_OUTSIDE = "ngoài dự án"


def check_path(root, path):
    """None nếu được phép mở/stat `path`; ngược lại trả lý do bỏ qua.

    `root` là realpath của thư mục dự án. Kiểm từng thành phần từ `root` xuống:
    tên thuộc SKIP_DIRS hoặc khớp SECRET_NAME_RE -> bỏ qua (kiểm tên TRƯỚC khi
    lstat, nên không stat vào bên trong `.secrets/`); thành phần là symlink -> bỏ
    qua (không theo symlink). Cuối cùng realpath phải nằm trong `root` và không
    chứa thành phần cấm (phòng thủ thêm)."""
    path = os.path.normpath(path)
    rel = os.path.relpath(path, root)
    if rel == os.curdir:
        return None
    if rel == os.pardir or rel.startswith(os.pardir + os.sep) or os.path.isabs(rel):
        return R_OUTSIDE
    cur = root
    for comp in rel.split(os.sep):
        if comp in SKIP_DIRS:
            return R_SKIPDIR
        if SECRET_NAME_RE.search(comp):
            return R_SECRET
        cur = os.path.join(cur, comp)
        if os.path.islink(cur):
            return R_LINK
    real = os.path.realpath(path)
    if not real.startswith(root + os.sep):
        return R_OUTSIDE
    for comp in os.path.relpath(real, root).split(os.sep):
        if comp in SKIP_DIRS or SECRET_NAME_RE.search(comp):
            return R_SKIPDIR
    return None


def list_files(root, subdir, pattern=None, recursive=False):
    """Liệt kê file (đường dẫn tuyệt đối) dưới root/subdir.

    Trả (out, skipped) với skipped = [(đường dẫn, lý do)]. Thư mục trong
    SKIP_DIRS bị cắt im lặng (in ở "không đi vào"); symlink (file hoặc thư
    mục) và tên giống bí mật được liệt kê trong skipped."""
    base = os.path.join(root, subdir)
    out, skipped = [], []
    why = check_path(root, base)
    if why is not None:
        if why == R_LINK:
            skipped.append((base, why))
        return out, skipped
    if lkind(base) != "dir":
        return out, skipped
    if recursive:
        _walk(root, base, pattern, out, skipped)
    else:
        for e in _entries(base):
            full = os.path.join(base, e.name)
            why = check_path(root, full)
            if why is not None:
                if why != R_SKIPDIR:
                    skipped.append((full, why))
                continue
            if not e.is_file(follow_symlinks=False):
                continue
            if pattern is None or pattern.search(e.name):
                out.append(full)
    return out, skipped


def lkind(path):
    """Loại của chính `path` theo lstat (không theo symlink): link/dir/file/other/None."""
    try:
        st = os.lstat(path)
    except OSError:
        return None
    if stat.S_ISLNK(st.st_mode):
        return "link"
    if stat.S_ISDIR(st.st_mode):
        return "dir"
    if stat.S_ISREG(st.st_mode):
        return "file"
    return "other"


def _entries(base):
    with os.scandir(base) as it:
        return sorted(it, key=lambda e: e.name)


def _walk(root, base, pattern, out, skipped):
    """Duyệt đệ quy bằng os.scandir; phân loại bằng is_dir/is_file(follow_symlinks=False)
    nên không stat đích của symlink (AIC-005 AC19, thay os.walk)."""
    files, dirs = [], []
    for e in _entries(base):
        full = os.path.join(base, e.name)
        if e.is_dir(follow_symlinks=False):
            if e.name in SKIP_DIRS:
                continue
            why = check_path(root, full)
            if why is None:
                dirs.append(full)
            else:
                skipped.append((full, why))
        else:
            files.append((e, full))
    for e, full in files:
        why = check_path(root, full)
        if why is not None:
            skipped.append((full, why))
            continue
        if not e.is_file(follow_symlinks=False):
            continue
        if pattern is None or pattern.search(e.name):
            out.append(full)
    for d in dirs:
        _walk(root, d, pattern, out, skipped)


def read_lines(root, path):
    """Đọc file văn bản sau khi kiểm lại check_path; O_NOFOLLOW chặn symlink ở
    thành phần cuối nếu bị thay giữa lúc kiểm và lúc mở."""
    if check_path(root, path) is not None:
        raise ValueError("đường dẫn không được phép: %s" % path)
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    with os.fdopen(fd, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read().splitlines()


def safe_exists(root, path, skipped):
    """Kiểm tồn tại (không theo symlink, không stat vào thư mục cấm)."""
    why = check_path(root, path)
    if why is not None:
        if why != R_OUTSIDE:
            skipped.append((path, why))
        return False
    return lkind(path) is not None


def safe_isdir(root, path, skipped):
    why = check_path(root, path)
    if why is not None:
        if why == R_LINK:
            skipped.append((path, why))
        return False
    return lkind(path) == "dir"


# ---------------------------------------------------------------- bảng Markdown
def split_row(line):
    s = line.strip()
    if not s.startswith("|"):
        return None
    s = s.strip("|")
    return [c.strip() for c in s.split("|")]


def is_sep_row(cells):
    return all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c) and any(cells)


def iter_tables(lines):
    """Trả về (header_cells, [(line_no, cells), ...]) cho mỗi bảng Markdown."""
    i = 0
    n = len(lines)
    while i < n:
        cells = split_row(lines[i])
        if cells is not None and i + 1 < n:
            sep = split_row(lines[i + 1])
            if sep is not None and is_sep_row(sep):
                header = [strip_md(c) for c in cells]
                rows = []
                j = i + 2
                while j < n:
                    rc = split_row(lines[j])
                    if rc is None:
                        break
                    rows.append((j + 1, rc))
                    j += 1
                yield header, rows
                i = j
                continue
        i += 1


def strip_md(text):
    return re.sub(r"[*`_]", "", text).strip()


def col_index(header, *names):
    for idx, h in enumerate(header):
        hl = h.lower()
        for name in names:
            if hl == name.lower():
                return idx
    for idx, h in enumerate(header):
        hl = h.lower()
        for name in names:
            if hl.startswith(name.lower()):
                return idx
    return None


# ---------------------------------------------------------------- TC
STATUS_RE = re.compile(r"^\s*-\s*\*\*Trạng thái review\*\*\s*:\s*(.+)$")


def status_class(raw):
    v = strip_md(raw)
    if re.match(r"(?i)approved\s*\(lead\)", v):
        return "approved_lead"
    if re.match(r"(?i)approved", v):
        return "approved"
    if re.match(r"(?i)changes requested", v):
        return "changes_requested"
    if re.match(r"(?i)in review", v):
        return "in_review"
    if re.match(r"(?i)draft", v):
        return "draft"
    return "other"


def load_tcs(root):
    files, skipped = list_files(root, os.path.join("04-qa", "test-cases"), re.compile(r"^TC-.+\.md$"))
    tcs = {}
    for f in files:
        tc_id = os.path.basename(f)[:-3]
        st = "missing"
        st_line = None
        for no, line in enumerate(read_lines(root, f), 1):
            m = STATUS_RE.match(line)
            if m:
                st = status_class(m.group(1))
                st_line = no
                break
        tcs[tc_id] = {"file": f, "status": st, "line": st_line}
    return tcs, skipped


def make_id_extractor(tcs):
    modules = sorted({re.match(r"TC-(.+)-\d{3}$", t).group(1) for t in tcs
                      if re.match(r"TC-(.+)-\d{3}$", t)}, key=len, reverse=True)
    if not modules:
        return lambda text: []
    mod_alt = "|".join(re.escape(m) for m in modules)
    rx = re.compile(r"(?<![A-Za-z0-9-])(?:TC-)?(" + mod_alt + r")-(\d{3})(?!\d)((?:/\d{3}(?!\d))*)")

    def extract(text):
        found = []
        for m in rx.finditer(text):
            mod = m.group(1)
            nums = [m.group(2)] + re.findall(r"/(\d{3})", m.group(3) or "")
            for num in nums:
                tc = "TC-%s-%s" % (mod, num)
                if tc in tcs and tc not in found:
                    found.append(tc)
        return found

    return extract


# ---------------------------------------------------------------- chỉ số
def pct(num, den):
    if den == 0:
        return "N/A"
    return "%.1f%%" % (100.0 * num / den)


def rel(root, path):
    return os.path.relpath(path, root)


def collect(root, since=None):
    # realpath: mọi kiểm "nằm trong dự án" so với đường dẫn thật của thư mục dự án
    root = os.path.realpath(root)
    res = {"project": root, "since": since, "metrics": {}, "details": {}, "notes": []}
    skipped_all = []
    tcs, tc_skipped = load_tcs(root)
    skipped_all += tc_skipped
    extract = make_id_extractor(tcs)
    det = res["details"]

    # ---------------- reviews: M1, M2, M3
    review_all, review_skipped = list_files(root, os.path.join("04-qa", "reviews"),
                                            re.compile(r"\.md$"))
    skipped_all += review_skipped
    if since:
        # --since: chỉ file review có ngày đầu tên >= since; file không có ngày bị loại
        review_files = [f for f in review_all
                        if DATE_PREFIX_RE.match(os.path.basename(f))
                        and DATE_PREFIX_RE.match(os.path.basename(f)).group(1) >= since]
    else:
        review_files = review_all
    det["reviews_out_of_period"] = [rel(root, f) for f in review_all if f not in review_files]
    in_period = set()
    m1_set, m2_set, m3_rows = {}, {}, []
    for f in review_files:
        lines = read_lines(root, f)
        if since:
            in_period.update(extract("\n".join(lines)))
        for header, rows in iter_tables(lines):
            issue_col = col_index(header, "Vấn đề")
            level_col = col_index(header, "Mức", "Mức (Must/Should)")
            for no, cells in rows:
                first = cells[0] if cells else ""
                rest = " | ".join(cells[1:])
                ids = extract(first)
                if CR_RE.search(rest):
                    for t in ids:
                        m1_set.setdefault(t, "%s:%d" % (rel(root, f), no))
                if FIX_MARKER_RE.search(rest):
                    for t in ids:
                        m2_set.setdefault(t, "%s:%d" % (rel(root, f), no))
                if issue_col is not None and level_col is not None and level_col < len(cells):
                    level = strip_md(cells[level_col]).lower()
                    if level.startswith("must") or level.startswith("should"):
                        issue = cells[issue_col].lower() if issue_col < len(cells) else ""
                        crit = None
                        for num, _name, kws in M3_KEYWORDS:
                            if any(k in issue for k in kws):
                                crit = num
                                break
                        m3_rows.append({"where": "%s:%d" % (rel(root, f), no),
                                        "level": strip_md(cells[level_col]),
                                        "criterion": crit})
    # --since: mẫu số chỉ gồm TC có ID xuất hiện trong file review của đợt
    scope = in_period if since else set(tcs)
    for t, info in tcs.items():
        if info["status"] == "changes_requested" and t in scope:
            m1_set.setdefault(t, "%s:%s" % (rel(root, info["file"]), info["line"]))
    reviewed = set(t for t, i in tcs.items() if t in scope
                   and i["status"] in ("approved", "approved_lead", "changes_requested"))
    reviewed |= set(m1_set) | set(m2_set)
    den = len(reviewed)
    res["metrics"]["M1"] = {"value": pct(len(m1_set), den) if review_files else "N/A",
                            "num": len(m1_set), "den": den}
    res["metrics"]["M2"] = {"value": pct(len(m2_set), den) if review_files else "N/A",
                            "num": len(m2_set), "den": den}
    det["reviews_read"] = [rel(root, f) for f in review_files]
    det["reviewed_tc"] = sorted(reviewed)
    det["M1"] = sorted(m1_set.items())
    det["M2"] = sorted(m2_set.items())
    status_count = {}
    for i in tcs.values():
        status_count[i["status"]] = status_count.get(i["status"], 0) + 1
    det["tc_status_count"] = dict(sorted(status_count.items()))
    det["tc_total"] = len(tcs)

    # Tự kiểm
    trace = os.path.join(root, "04-qa", "test-cases", "_traceability.md")
    selfcheck = None
    if safe_exists(root, trace, skipped_all) and lkind(trace) == "file":
        tl = read_lines(root, trace)
        for no, line in enumerate(tl, 1):
            if re.match(r"^#{2,}\s*Tự kiểm", line):
                selfcheck = {"line": no, "dat": []}
                # tiêu chí tự báo "Đạt": dòng bảng/danh sách trong mục có số 1..5 và "Đạt"
                for no2 in range(no, len(tl)):
                    l2 = tl[no2]
                    if no2 > no and re.match(r"^#{1,2}\s", l2):
                        break
                    m = re.match(r"^\s*(?:\|\s*)?(?:\*\*)?([1-5])[.)]?(?:\*\*)?\s*(?:\||\s)", l2)
                    if m and re.search(r"(?<!Không )Đạt", l2) and not re.search(r"Không đạt", l2):
                        selfcheck["dat"].append(int(m.group(1)))
                break
    classified = [r for r in m3_rows if r["criterion"] is not None]
    if selfcheck is None:
        res["metrics"]["M3"] = {
            "value": "N/A",
            "reason": "_traceability.md không có mục '## Tự kiểm' (TC viết trước cổng tự kiểm AIC-001)",
            "ref": len(classified)}
    else:
        crit_hit = sorted({r["criterion"] for r in classified})
        wrong = sorted(set(selfcheck["dat"]) & set(crit_hit))
        res["metrics"]["M3"] = {"value": str(len(classified)), "ref": len(classified),
                                "selfcheck_wrong": len(wrong), "selfcheck_wrong_criteria": wrong}
    det["M3_rows_must_should"] = m3_rows
    det["selfcheck"] = selfcheck

    # ---------------- execution: run-*.md, các file khác
    exec_files, exec_skipped = list_files(root, os.path.join("04-qa", "execution"),
                                          re.compile(r"\.md$"))
    run_files = [f for f in exec_files if RUN_NAME_RE.match(os.path.basename(f))]
    bug_files, bug_skipped = list_files(root, os.path.join("04-qa", "bugs"),
                                        re.compile(r"^BUG-.+\.md$"))
    skipped_all += exec_skipped + bug_skipped
    det["execution_read"] = [rel(root, f) for f in exec_files]
    det["run_files"] = [rel(root, f) for f in run_files]
    det["bug_files"] = [rel(root, f) for f in bug_files]

    # BUG files
    bug_info = {}
    for f in bug_files:
        lines = read_lines(root, f)
        text = "\n".join(lines)
        tc_line = next((l for l in lines if "TC liên quan" in l), "")
        tc_part = tc_line.split("TC liên quan", 1)[-1].split("|")[0] if tc_line else ""
        ids = extract(tc_part)
        bug_info[os.path.basename(f)[:-3]] = {
            "file": rel(root, f),
            "tcs": ids,
            "inside": any(tcs[t]["status"] == "approved" for t in ids),
            "fields_ok": all(k in text for k in ("Mức độ", "TC liên quan", "Trạng thái")),
        }

    findings = []
    automation_total, flaky = set(), set()
    for f in exec_files:
        is_run = f in run_files
        for header, rows in iter_tables(read_lines(root, f)):
            kq = col_index(header, "Kết quả")
            if kq is None:
                continue
            bugc = col_index(header, "Bug")
            for no, cells in rows:
                first = cells[0] if cells else ""
                result = strip_md(cells[kq]) if kq < len(cells) else ""
                bug_cell = strip_md(cells[bugc]) if (bugc is not None and bugc < len(cells)) else ""
                ids = extract(first)
                where = "%s:%d" % (rel(root, f), no)
                if is_run:
                    if re.match(r"(?i)(pass|fail|skipped)", result):
                        automation_total.update(ids)
                    if re.search(r"(?i)flaky", " ".join(cells)):
                        flaky.update(ids)
                bug_refs = re.findall(r"BUG-\d+", bug_cell)
                if bug_refs and all(b in bug_info for b in bug_refs):
                    continue  # đã đếm qua file BUG-*.md
                has_bug_cell = bool(bug_cell) and bug_cell not in ("—", "-", "–")
                if FINDING_RE.search(result) or has_bug_cell:
                    inside = any(tcs[t]["status"] == "approved" for t in ids)
                    findings.append({"where": where, "tcs": ids, "inside": inside,
                                     "result": result})
    for b, info in sorted(bug_info.items()):
        findings.append({"where": info["file"], "tcs": info["tcs"], "inside": info["inside"],
                         "result": b})
    outside = [x for x in findings if not x["inside"]]
    res["metrics"]["M6"] = {"value": pct(len(outside), len(findings)),
                            "num": len(outside), "den": len(findings)}
    rel_dir = os.path.join(root, "05-release")
    res["metrics"]["M6b"] = {"value": "N/A",
                             "reason": "chưa có 05-release/ (chưa release)"
                             if not safe_isdir(root, rel_dir, skipped_all)
                             else "đếm thủ công bug báo sau Go (README mục M6)"}
    det["M6_findings"] = findings

    # ---------------- automation: M4
    auto_dir = os.path.join(root, "04-qa", "automation")
    if safe_isdir(root, auto_dir, skipped_all):
        afiles, a_skipped = list_files(root, os.path.join("04-qa", "automation"), None,
                                       recursive=True)
        skipped_all += a_skipped
        quarantine, spec_tcs = [], set()
        for f in afiles:
            if os.path.splitext(f)[1].lower() not in TEXT_EXT:
                continue
            is_spec = bool(SPEC_NAME_RE.search(os.path.basename(f)))
            for no, line in enumerate(read_lines(root, f), 1):
                if re.search(r"(?i)quarantine", line):
                    quarantine.append("%s:%d" % (rel(root, f), no))
                if is_spec:
                    for m in TEST_TITLE_RE.finditer(line):
                        spec_tcs.update(extract(m.group(2)))
        # chỉ TC có ID trong tên test của spec automation (loại dòng run thủ công)
        manual_rows = sorted(automation_total - spec_tcs)
        automation_total &= spec_tcs
        flaky &= spec_tcs
        res["metrics"]["M4"] = {"value": pct(len(flaky), len(automation_total)),
                                "num": len(flaky), "den": len(automation_total),
                                "quarantine_annotations": len(quarantine)}
        det["M4_flaky"] = sorted(flaky)
        det["M4_quarantine"] = quarantine
        det["M4_spec_tc"] = sorted(spec_tcs)
        det["M4_excluded_not_in_spec"] = manual_rows
    else:
        res["metrics"]["M4"] = {"value": "N/A", "reason": "chưa có 04-qa/automation/"}
    res["metrics"]["M5"] = {"value": "N/A",
                            "reason": "cần báo cáo qa_guard.py assertions (AIC-005); chưa triển khai"}

    # ---------------- M7
    checks = []
    if run_files:
        ok = True
        for f in run_files:
            rl = read_lines(root, f)
            t = "\n".join(rl)
            heads = [h for h, _ in iter_tables(rl)]
            has_bug_col = any(col_index(h, "Bug") is not None and col_index(h, "Kết quả") is not None
                              for h in heads)
            if not (re.search(r"(?m)^##\s*Tổng kết", t) and re.search(r"(?m)^##\s*Chi tiết", t)
                    and has_bug_col):
                ok = False
        checks.append(("run-<ngày>.md theo execution-run.md", "Có" if ok else "Không"))
    else:
        checks.append(("run-<ngày>.md theo execution-run.md",
                       "Không (0 file run-*.md; %d file khác trong execution/)" % len(exec_files)
                       if exec_files else "N/A (chưa có thực thi)"))
    if findings:
        if bug_files and all(i["fields_ok"] for i in bug_info.values()):
            checks.append(("bugs/BUG-*.md theo bug-report.md", "Có"))
        else:
            checks.append(("bugs/BUG-*.md theo bug-report.md",
                           "Không (%d file BUG, %d phát hiện)" % (len(bug_files), len(findings))))
    else:
        checks.append(("bugs/BUG-*.md theo bug-report.md", "N/A (không có phát hiện)"))
    cited, missing = [], []
    for f in run_files:
        for no, line in enumerate(read_lines(root, f), 1):
            for p in EVIDENCE_RE.findall(line):
                cand = [os.path.normpath(os.path.join(os.path.dirname(f), p)),
                        os.path.normpath(os.path.join(root, p)),
                        os.path.normpath(os.path.join(root, "04-qa", p))]
                cited.append("%s:%d %s" % (rel(root, f), no, p))
                # check_path trước khi stat: symlink / .secrets / ngoài dự án = không tồn tại
                if not any(safe_exists(root, c, skipped_all) for c in cand):
                    missing.append("%s:%d %s" % (rel(root, f), no, p))
    if run_files:
        checks.append(("bằng chứng trích dẫn tồn tại",
                       ("Có" if not missing else "Không") + " (%d trích, %d thiếu)" % (len(cited), len(missing))))
    else:
        checks.append(("bằng chứng trích dẫn tồn tại", "N/A (không có run-*.md)"))
    passed = sum(1 for _, v in checks if v.startswith("Có"))
    applicable = sum(1 for _, v in checks if not v.startswith("N/A"))
    res["metrics"]["M7"] = {"value": "%d/%d đạt" % (passed, applicable), "checks": checks}
    det["M7_evidence_cited"] = cited
    det["M7_evidence_missing"] = missing
    seen, skipped_out = set(), []
    for pth, why in skipped_all:
        key = (rel(root, pth), why)
        if key not in seen:
            seen.add(key)
            skipped_out.append(key)
    det["skipped"] = sorted(skipped_out)
    return res


# ---------------------------------------------------------------- xuất
NAMES = {
    "M1": "Tỉ lệ TC bị trả review",
    "M2": "Tỉ lệ TC bị reviewer sửa trực tiếp",
    "M3": "Vi phạm cổng tự kiểm phát hiện sau In Review",
    "M4": "Flaky rate",
    "M5": "Thay đổi assertion không có căn cứ",
    "M6": "Bug lọt (proxy: phát hiện ngoài TC Approved)",
    "M6b": "Bug lọt sau release",
    "M7": "Tuân thủ cấu trúc đầu ra",
}


def to_markdown(res):
    m = res["metrics"]
    d = res["details"]
    out = []
    out.append("# qa-metrics — %s" % os.path.basename(res["project"]))
    out.append("")
    if res.get("since"):
        out.append("Đợt: `--since %s` — M1–M3 chỉ tính file review có ngày đầu tên ≥ %s và TC "
                   "có ID xuất hiện trong các file đó; M4–M7 không lọc." % (res["since"], res["since"]))
        out.append("")
    out.append("| Mã | Chỉ số | Giá trị | Tử / mẫu | Ghi chú |")
    out.append("|---|---|---|---|---|")
    for key in ("M1", "M2", "M3", "M4", "M5", "M6", "M6b", "M7"):
        v = m[key]
        frac = "%d / %d" % (v["num"], v["den"]) if "num" in v else ""
        note = v.get("reason", "")
        if key == "M3":
            if v["value"] == "N/A":
                note += "; tham chiếu theo bảng từ khóa: %d dòng" % v["ref"]
            else:
                note += "Tự kiểm báo Đạt nhưng reviewer nêu lỗi cùng tiêu chí: %d %s" % (
                    v["selfcheck_wrong"], v["selfcheck_wrong_criteria"])
        if key == "M4" and "quarantine_annotations" in v:
            note += "annotation quarantine: %d" % v["quarantine_annotations"]
        if key == "M7":
            note = "; ".join("%s: %s" % c for c in v["checks"])
        out.append("| %s | %s | %s | %s | %s |" % (key, NAMES[key], v["value"], frac, note))
    out.append("")
    out.append("M8 (thời gian/chi phí): lấy từ `log.md` của pilot, không đo từ dự án.")
    out.append("")
    out.append("## Chi tiết đếm")
    out.append("- TC: %d file; trạng thái: %s" % (d["tc_total"], d["tc_status_count"]))
    out.append("- File review đã đọc: %s" % (", ".join(d["reviews_read"]) or "(không có)"))
    if res.get("since"):
        out.append("- File review ngoài đợt: %s" % (", ".join(d["reviews_out_of_period"]) or "(không có)"))
    out.append("- TC được review (mẫu M1/M2): %d" % len(d["reviewed_tc"]))
    out.append("- M1 (Changes Requested): %s" % (", ".join("%s @ %s" % x for x in d["M1"]) or "(không có)"))
    out.append("- M2 (reviewer đã sửa trực tiếp): %s" % (", ".join("%s @ %s" % x for x in d["M2"]) or "(không có)"))
    out.append("- M3: dòng nhận xét Must/Should: %d; khớp từ khóa: %s; không khớp (ai-qa rà tay): %s" % (
        len(d["M3_rows_must_should"]),
        ", ".join("%s→TK%s" % (r["where"], r["criterion"]) for r in d["M3_rows_must_should"]
                  if r["criterion"]) or "(không có)",
        ", ".join("%s→TK?" % r["where"] for r in d["M3_rows_must_should"]
                  if not r["criterion"]) or "(không có)"))
    sc = d["selfcheck"]
    out.append("- Mục Tự kiểm: %s" % ("không có" if sc is None else
                                       "dòng %d, tiêu chí tự báo Đạt %s" % (sc["line"], sc["dat"])))
    out.append("- File thực thi đã đọc: %s; run-*.md: %s; BUG-*.md: %s" % (
        ", ".join(d["execution_read"]) or "(không có)",
        ", ".join(d["run_files"]) or "(không có)",
        ", ".join(d["bug_files"]) or "(không có)"))
    out.append("- M6 phát hiện (%d):" % len(d["M6_findings"]))
    for x in d["M6_findings"]:
        out.append("  - %s — %s — TC: %s — %s" % (
            x["where"], x["result"], ", ".join(x["tcs"]) or "(không)",
            "trong TC Approved" if x["inside"] else "NGOÀI TC Approved"))
    if "M4_flaky" in d:
        out.append("- M4 flaky: %s; quarantine: %s; TC trong tên test spec: %s; loại khỏi mẫu số "
                   "(dòng run không có test spec): %s" % (
                       ", ".join(d["M4_flaky"]) or "(không)",
                       ", ".join(d["M4_quarantine"]) or "(không)",
                       ", ".join(d["M4_spec_tc"]) or "(không)",
                       ", ".join(d["M4_excluded_not_in_spec"]) or "(không)"))
    if d["M7_evidence_cited"]:
        out.append("- M7 bằng chứng trích: %s; thiếu: %s" % (
            ", ".join(d["M7_evidence_cited"]), ", ".join(d["M7_evidence_missing"]) or "(không)"))
    out.append("- Bỏ qua (không đọc, không theo): %s; không đi vào: %s" % (
        ", ".join("%s (%s)" % x for x in d["skipped"]) or "(không)", ", ".join(sorted(SKIP_DIRS))))
    return "\n".join(out) + "\n"


USAGE = ("Cách dùng: python3 -I tools/qa-metrics/collect.py <thư mục dự án> "
         "[--json] [--since YYYY-MM-DD]\n")


def main(argv):
    args, as_json, since = [], False, None
    rest = list(argv[1:])
    while rest:
        a = rest.pop(0)
        if a == "--json":
            as_json = True
        elif a == "--since" and rest:
            since = rest.pop(0)
        elif a.startswith("--since="):
            since = a.split("=", 1)[1]
        elif a.startswith("--"):
            sys.stderr.write(USAGE)
            return 2
        else:
            args.append(a)
    if len(args) != 1 or (since is not None and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", since)):
        sys.stderr.write(USAGE)
        return 2
    root = args[0]
    # Gốc dự án được realpath (truyền qua symlink vẫn chạy); `04-qa` kiểm bằng
    # check_path + lstat, không stat theo symlink (AIC-005 AC19).
    rroot = os.path.realpath(root) if os.path.isdir(root) else None
    qa = os.path.join(rroot, "04-qa") if rroot else None
    if rroot is None or check_path(rroot, qa) is not None or lkind(qa) != "dir":
        sys.stderr.write("Lỗi: %s không phải thư mục dự án (thiếu 04-qa/, hoặc 04-qa là symlink — không theo)\n" % root)
        return 2
    res = collect(root, since)
    if as_json:
        sys.stdout.write(json.dumps(res, ensure_ascii=False, indent=2) + "\n")
    else:
        sys.stdout.write(to_markdown(res))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
