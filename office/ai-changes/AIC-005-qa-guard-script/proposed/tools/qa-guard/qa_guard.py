#!/usr/bin/env python3
"""qa-guard — kiểm rule QA bằng máy (AIC-005). Chỉ thư viện chuẩn Python 3.

Cách chạy (từ thư mục gốc văn phòng, luôn dùng `python3 -I`):
    python3 -I tools/qa-guard/qa_guard.py bytes <file|thư mục> [...] [--json]
    python3 -I tools/qa-guard/qa_guard.py tc <thư mục dự án> [--legacy FILE] [--list-ids] [--json]
    python3 -I tools/qa-guard/qa_guard.py assertions <thư mục dự án> [--accept] [--snapshot FILE] [--expect-sha256 HEX] [--json]

Exit code: 0 = đạt, 1 = có vi phạm (mức Lỗi), 2 = lỗi dùng/đầu vào.

An toàn:
- Chỉ đọc. Ngoại lệ duy nhất: `assertions --accept` ghi đúng 1 file ảnh chụp
  (mặc định `04-qa/automation/.qa-guard/assertions.json`, tạo thư mục
  `.qa-guard/` nếu chưa có; hoặc đường dẫn `--snapshot`).
- Không gọi mạng, không chạy tiến trình con.
- Không theo symlink: mọi đường dẫn trước khi mở/stat/liệt kê phải qua
  check_path() (không thành phần nào là symlink, thuộc FORBIDDEN_DIRS hay khớp
  SECRET_NAME_RE; realpath nằm trong gốc). Duyệt thư mục bằng os.scandir với
  is_dir/is_file(follow_symlinks=False); mở file bằng O_NOFOLLOW.
- Không bao giờ đi vào `.secrets/`, `node_modules/`, `.git/`; bỏ qua tên giống
  file bí mật/credentials.

Mã nguồn chỉ dùng số nguyên cho mã ký tự cần phát hiện (không chứa ký tự cấm
hay chuỗi escape của chúng). Mô tả mã rule: tools/qa-guard/README.md.
"""

import datetime
import difflib
import hashlib
import json
import os
import re
import stat
import sys
import unicodedata

SCRIPT_DIR = os.path.dirname(os.path.realpath(__file__))

FORBIDDEN_DIRS = {".secrets", "node_modules", ".git"}
WALK_PRUNE = FORBIDDEN_DIRS | {".qa-guard"}
SECRET_NAME_RE = re.compile(
    r"(credential|secret|password|passwd|token|apikey|api-key|\.env$|\.pem$|\.key$)",
    re.IGNORECASE,
)
BIN_EXT = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".ico", ".pdf", ".zip",
           ".gz", ".tgz", ".7z", ".webm", ".mp4", ".mov", ".mp3", ".wav", ".woff",
           ".woff2", ".ttf", ".otf", ".exe", ".dll", ".so", ".dylib", ".class", ".pyc"}
MAX_BYTES = 5 * 1024 * 1024

# Nhóm ký tự (mã số nguyên, không dán ký tự)
INVISIBLE_RANGES = [(0x00A0, 0x00A0), (0x200B, 0x200F), (0x202A, 0x202E),
                    (0x2066, 0x2069), (0xFEFF, 0xFEFF)]
COMBINING_RANGE = (0x0300, 0x036F)

ERR = "Lỗi"
WARN = "Cảnh báo"

RULES = {
    "B01": "ký tự vô hình / điều khiển hướng",
    "B02": "dấu tổ hợp (dấu hiệu chuỗi NFD)",
    "B03": "file không ở dạng NFC",
    "B04": "không phải UTF-8 hợp lệ",
    "B05": "ký tự ngoài BMP hoặc chữ phải-sang-trái",
    "B06": "chuỗi escape có gạch chéo trong TC/test-data (quy ước là {U+XXXX})",
    "T01": "tên file không đúng dạng ID TC-<MODULE>-XXX",
    "T02": "thiếu tiêu đề hoặc ID ở tiêu đề khác tên file",
    "T03": "ID TC trùng",
    "T04": "thiếu Story/AC",
    "T05": "thiếu trường metadata",
    "T06": "giá trị metadata không hợp lệ",
    "T07": "Automatable không nhất quán với Ứng viên automation",
    "T08": "Loại automation N/A không nhất quán với Automatable",
    "T09": "Mức rủi ro Cao nhưng Ưu tiên không phải P1 (P2 cần lý do)",
    "T10": "Loại Boundary/Security thiếu tag tương ứng",
    "T11": "file test-data được tham chiếu không tồn tại",
    "A00": "chưa có baseline",
    "A01": "đổi assertion không có căn cứ",
    "A02": "xóa assertion không có căn cứ",
    "A03": "test trong ảnh chụp không còn",
    "A04": "thêm assertion",
    "A05": "test mới chưa có trong ảnh chụp",
    "A06": "đổi đối tượng bên trong expect(...)",
    "A07": "dòng 'Đổi assertion' không hợp lệ",
    "A08": "tên test không có ID TC",
    "A09": "thay đổi assertion có căn cứ — qa-lead xác nhận",
    "A10": "test chuyển skip/fixme/fail/only hoặc describe bị bỏ qua",
    "A11": "luồng điều khiển/can thiệp trang mới quanh assertion",
    "A12": "ảnh chụp khác sha256 đã ghi",
}

R_SECRET = "tên giống bí mật"
R_SKIPDIR = "thư mục cấm"
R_LINK = "symlink"
R_OUTSIDE = "ngoài phạm vi"


class UsageError(Exception):
    pass


# ------------------------------------------------------------ đường dẫn an toàn
def forbidden_name(comp):
    return comp in FORBIDDEN_DIRS or bool(SECRET_NAME_RE.search(comp))


def check_path(root, path):
    """None nếu được phép mở/stat `path`; ngược lại trả lý do bỏ qua.

    Chép từ tools/qa-metrics/collect.py (AIC-004), dùng FORBIDDEN_DIRS.
    `root` là realpath của gốc. Kiểm từng thành phần từ `root` xuống: tên cấm
    -> bỏ (kiểm tên TRƯỚC khi lstat, nên không stat vào bên trong `.secrets/`);
    thành phần là symlink -> bỏ. Cuối cùng realpath phải nằm trong `root`."""
    path = os.path.normpath(path)
    rel = os.path.relpath(path, root)
    if rel == os.curdir:
        return None
    if rel == os.pardir or rel.startswith(os.pardir + os.sep) or os.path.isabs(rel):
        return R_OUTSIDE
    cur = root
    for comp in rel.split(os.sep):
        if comp in FORBIDDEN_DIRS:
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
        if forbidden_name(comp):
            return R_SKIPDIR
    return None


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


def walk_files(root, base, skipped, prune=WALK_PRUNE):
    """Liệt kê file thường dưới `base` (đã qua check_path), không theo symlink.

    Dùng os.scandir + is_dir/is_file(follow_symlinks=False). Thư mục trong
    `prune` bị cắt im lặng; symlink và tên giống bí mật ghi vào `skipped`."""
    out = []
    try:
        with os.scandir(base) as it:
            entries = sorted(it, key=lambda e: e.name)
    except OSError as e:
        skipped.append((base, "không liệt kê được: %s" % e.__class__.__name__))
        return out
    for e in entries:
        full = os.path.join(base, e.name)
        if e.name in prune:
            continue
        if SECRET_NAME_RE.search(e.name):
            skipped.append((full, R_SECRET))
            continue
        if e.is_symlink():
            skipped.append((full, R_LINK))
            continue
        why = check_path(root, full)
        if why is not None:
            skipped.append((full, why))
            continue
        if e.is_dir(follow_symlinks=False):
            out.extend(walk_files(root, full, skipped, prune))
        elif e.is_file(follow_symlinks=False):
            out.append(full)
    return out


def read_bytes(root, path, limit=MAX_BYTES):
    """Đọc tối đa limit+1 byte sau khi kiểm lại check_path; O_NOFOLLOW."""
    if check_path(root, path) is not None:
        raise ValueError("đường dẫn không được phép: %s" % path)
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    with os.fdopen(fd, "rb") as fh:
        return fh.read(limit + 1)


def read_text(root, path):
    data = read_bytes(root, path)
    return data.decode("utf-8", errors="replace")


def read_outside_file(path):
    """Đọc file ngoài dự án (danh sách TC cũ, ảnh chụp --snapshot): không theo symlink."""
    for comp in os.path.abspath(path).split(os.sep):
        if comp and forbidden_name(comp):
            raise UsageError("đường dẫn bị cấm (tên giống bí mật/thư mục cấm): %s" % path)
    k = lkind(path)
    if k == "link":
        raise UsageError("không theo symlink: %s" % path)
    if k != "file":
        raise UsageError("không phải file thường (thiết bị/FIFO/thư mục): %s" % path)
    fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
    with os.fdopen(fd, "rb") as fh:
        return fh.read(MAX_BYTES + 1).decode("utf-8", errors="replace")


# ------------------------------------------------------------ kết quả
class Report(object):
    def __init__(self, command, target):
        self.command = command
        self.target = target
        self.findings = []
        self.skipped = []
        self.notes = []
        self.justified = []
        self.stats = {}

    def add(self, code, sev, path, line, col, msg):
        self.findings.append({"code": code, "sev": sev, "path": path, "line": line,
                              "col": col, "msg": msg})

    def errors(self):
        return [f for f in self.findings if f["sev"] == ERR]

    def warnings(self):
        return [f for f in self.findings if f["sev"] == WARN]

    def exit_code(self):
        return 1 if self.errors() else 0


def loc(f):
    s = f["path"]
    if f["line"]:
        s += ":%d" % f["line"]
        if f["col"]:
            s += ":%d" % f["col"]
    return s


def sort_key(f):
    return (f["path"], f["line"] or 0, f["col"] or 0, f["code"])


def render(rep, as_json):
    errs = sorted(rep.errors(), key=sort_key)
    warns = sorted(rep.warnings(), key=sort_key)
    code = 0 if getattr(rep, "accepted", False) else rep.exit_code()
    if as_json:
        obj = {"command": rep.command, "target": rep.target, "exit": code,
               "accepted": bool(getattr(rep, "accepted", False)),
               "errors": errs, "warnings": warns, "justified": rep.justified,
               "notes": rep.notes, "stats": rep.stats,
               "skipped": [{"path": p, "reason": r} for p, r in sorted(set(rep.skipped))]}
        return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    out = ["# qa-guard %s — %s" % (rep.command, rep.target), ""]
    if getattr(rep, "accepted", False):
        out.append("- Kết quả: **Đã chấp nhận ảnh chụp mới** — so với ảnh chụp cũ: %d lỗi, %d cảnh báo "
                   "(exit 0; các mục dưới đây là khác biệt đã được chấp nhận)" % (len(errs), len(warns)))
    else:
        verdict = "**Đạt**" if code == 0 else "**Có vi phạm**"
        out.append("- Kết quả: %s — %d lỗi, %d cảnh báo (exit %d)" % (verdict, len(errs), len(warns), code))
    if rep.command == "assertions" and warns and code == 0 and not getattr(rep, "accepted", False):
        review = sorted(set(f["code"] for f in warns) & set(REVIEW_CODES))
        if review:
            out.append("- **Cần qa-lead xác nhận trước khi chấp nhận PASS**: có %s (feature-flow bước 5)"
                       % ", ".join(review))
    for k in sorted(rep.stats):
        out.append("- %s: %s" % (k, rep.stats[k]))
    for n in rep.notes:
        out.append("- %s" % n)
    out.append("")
    out.append("## Lỗi")
    if not errs:
        out.append("(không)")
    for f in errs:
        out.append("- `%s` **%s** %s" % (loc(f), f["code"], f["msg"]))
    out.append("")
    out.append("## Cảnh báo")
    if not warns:
        out.append("(không)")
    for f in warns:
        out.append("- `%s` **%s** %s" % (loc(f), f["code"], f["msg"]))
    if rep.command == "assertions":
        out.append("")
        out.append("## Thay đổi có căn cứ")
        if not rep.justified:
            out.append("(không)")
        for j in rep.justified:
            out.append("- %s" % j)
    out.append("")
    out.append("## Bỏ qua (không đọc, không theo)")
    sk = sorted(set(rep.skipped))
    if not sk:
        out.append("(không)")
    for p, r in sk:
        out.append("- `%s` (%s)" % (p, r))
    out.append("- Không đi vào: %s" % ", ".join(sorted(WALK_PRUNE)))
    return "\n".join(out) + "\n"


# ------------------------------------------------------------ bytes
def in_ranges(cp, ranges):
    for a, b in ranges:
        if a <= cp <= b:
            return True
    return False


BSL = chr(92)  # gạch chéo ngược — dựng bằng số để mã nguồn không chứa chuỗi escape
ESC_SEQ_RE = re.compile("(" + re.escape(BSL) + "+)"
                        "(u[0-9A-Fa-f]{4}|u[{][0-9A-Fa-f]{1,6}[}]|x[{][0-9A-Fa-f]{1,6}[}])")


def scan_escapes(line, ln, disp, rep):
    """B06: chuỗi escape có gạch chéo trong TC/test-data. Quy ước là {U+XXXX} (không gạch chéo).

    >= 2 gạch chéo -> Lỗi (giá trị dữ liệu thành gạch chéo thật + chữ, sai giá trị);
    1 gạch chéo -> Cảnh báo (đúng nghĩa nhưng lệch quy ước, và dạng 4 hex dễ bị công cụ
    ghi file giải mã thành ký tự thật)."""
    found = False
    for m in ESC_SEQ_RE.finditer(line):
        n = len(m.group(1))
        seq = m.group(2)
        hexpart = seq[1:].strip("{}").upper()
        hint = "{U+%s}" % hexpart.rjust(4, "0")
        if n >= 2:
            rep.add("B06", ERR, disp, ln, m.start() + 1,
                    "%d gạch chéo + `%s` — giá trị dữ liệu là chữ gạch chéo, không phải ký tự; viết `%s`"
                    % (n, seq, hint))
        else:
            rep.add("B06", WARN, disp, ln, m.start() + 1,
                    "gạch chéo + `%s` — lệch quy ước; viết `%s` (checklist mục 2 ý 5)" % (seq, hint))
        found = True
    return found


def is_escape_scope(real_path):
    norm = real_path.replace(os.sep, "/")
    return "/04-qa/test-cases/" in norm or "/04-qa/test-data/" in norm


def scan_data(data, disp, strict_wide, rep, escape_scope=False):
    """Quét nội dung một file. Trả True nếu có phát hiện (lỗi hoặc cảnh báo)."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as e:
        line = data.count(b"\n", 0, e.start) + 1
        col = e.start - (data.rfind(b"\n", 0, e.start) + 1) + 1
        rep.add("B04", ERR, disp, line, col,
                "không phải UTF-8 hợp lệ (byte 0x%02X ở vị trí byte %d; cột tính theo byte)"
                % (data[e.start], e.start))
        return True
    found = False
    first_nfc = None
    n_nfc = 0
    for ln, line in enumerate(text.split("\n"), 1):
        if escape_scope and BSL in line:
            found = scan_escapes(line, ln, disp, rep) or found
        for col, ch in enumerate(line, 1):
            cp = ord(ch)
            if in_ranges(cp, INVISIBLE_RANGES):
                rep.add("B01", ERR, disp, ln, col, "U+%04X %s — viết ký hiệu `{U+%04X}` thay vì ký tự thật"
                        % (cp, unicodedata.name(ch, ""), cp))
                found = True
            elif COMBINING_RANGE[0] <= cp <= COMBINING_RANGE[1]:
                rep.add("B02", ERR, disp, ln, col, "U+%04X %s — dấu tổ hợp (chuỗi NFD); dùng ký tự dựng sẵn hoặc ký hiệu `{U+%04X}`"
                        % (cp, unicodedata.name(ch, ""), cp))
                found = True
            elif cp > 0xFFFF or unicodedata.bidirectional(ch) in ("R", "AL"):
                kind = "ngoài BMP" if cp > 0xFFFF else "chữ phải-sang-trái"
                sev = ERR if strict_wide else WARN
                rep.add("B05", sev, disp, ln, col, "U+%04X (%s) — viết ký hiệu `{U+%04X}`%s"
                        % (cp, kind, cp, " (bắt buộc trong office/references/)" if strict_wide else ""))
                found = True
        if unicodedata.normalize("NFC", line) != line:
            n_nfc += 1
            if first_nfc is None:
                first_nfc = ln
    if first_nfc is not None:
        rep.add("B03", ERR, disp, first_nfc, None,
                "file không ở dạng NFC (%d dòng lệch, dòng đầu tiên là dòng này)" % n_nfc)
        found = True
    return found


def is_strict_wide(real_path):
    norm = real_path.replace(os.sep, "/")
    return "/office/references/" in norm


def scan_file(root, path, disp, rep, counters):
    if os.path.splitext(path)[1].lower() in BIN_EXT:
        counters["binary"] += 1
        return
    try:
        data = read_bytes(root, path)
    except (OSError, ValueError) as e:
        rep.skipped.append((disp, "không đọc được: %s" % e.__class__.__name__))
        return
    if len(data) > MAX_BYTES:
        rep.skipped.append((disp, "lớn hơn %d MB" % (MAX_BYTES // (1024 * 1024))))
        return
    if b"\x00" in data[:8192]:
        counters["binary"] += 1
        return
    counters["scanned"] += 1
    real = os.path.realpath(path)
    if scan_data(data, disp, is_strict_wide(real), rep, is_escape_scope(real)):
        counters["bad"] += 1


def scan_paths(args, rep, display_root=None):
    """Quét danh sách đối số (file hoặc thư mục). display_root: hiển thị tương đối."""
    counters = {"scanned": 0, "bad": 0, "binary": 0}
    for arg in args:
        norm = os.path.normpath(arg)
        comps = [c for c in norm.split(os.sep) if c not in ("", os.curdir, os.pardir)]
        if any(forbidden_name(c) for c in comps):
            rep.skipped.append((arg, "tên giống bí mật/thư mục cấm"))
            continue
        ap = os.path.abspath(arg)
        kind = lkind(ap)
        if kind is None:
            raise UsageError("không tồn tại: %s" % arg)
        if kind == "link":
            rep.skipped.append((arg, R_LINK))
            continue
        if kind == "dir":
            root = os.path.realpath(ap)
            sk = []
            for f in walk_files(root, root, sk):
                disp = os.path.join(norm, os.path.relpath(f, root))
                scan_file(root, f, disp, rep, counters)
            for p, r in sk:
                rep.skipped.append((os.path.join(norm, os.path.relpath(p, root)), r))
        elif kind == "file":
            root = os.path.realpath(os.path.dirname(ap))
            scan_file(root, os.path.join(root, os.path.basename(ap)), norm, rep, counters)
        else:
            rep.skipped.append((arg, "không phải file thường/thư mục"))
    return counters


def cmd_bytes(argv):
    as_json = "--json" in argv
    args = [a for a in argv if a != "--json"]
    if not args or any(a.startswith("--") for a in args):
        raise UsageError("bytes cần ít nhất một file/thư mục")
    rep = Report("bytes", " ".join(args))
    c = scan_paths(args, rep)
    rep.stats["File quét"] = c["scanned"]
    rep.stats["File có phát hiện"] = c["bad"]
    rep.stats["File nhị phân bỏ qua"] = c["binary"]
    return rep, as_json


# ------------------------------------------------------------ tc
TC_FILE_RE = re.compile(r"^TC-.*\.md$")
TC_ID_RE = re.compile(r"^TC-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3,}$")
TC_ID_IN_TEXT_RE = re.compile(r"\bTC-[A-Z0-9]+(?:-[A-Z0-9]+)*-\d{3,}\b")
FIELD_RE = re.compile(r"^\s*[-*]\s+\*\*([^*]+?)\s*:?\s*\*\*\s*:?\s*(.*?)\s*$")
TITLE_RE = re.compile(r"^#\s+(\S+)")
TESTDATA_REF_RE = re.compile(r"test-data/([^\s`'\"()\[\]<>|,;*]+)")
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")

META_FIELDS = ["Automatable", "Loại automation", "Tags", "Mức rủi ro"]
ALLOWED = {
    "Automatable": ["Có", "Không", "Một phần"],
    "Loại automation": ["UI", "API", "Unit", "N/A"],
    "Mức rủi ro": ["Cao", "Trung bình", "Thấp"],
    "Ứng viên automation": ["Có", "Không"],
    "Ưu tiên": ["P1", "P2", "P3"],
}
ALLOWED_TAGS = ["@Smoke", "@Regression", "@CriticalPath", "@Security", "@Boundary"]


def nfc(s):
    return unicodedata.normalize("NFC", s)


def head_value(value, allowed):
    """Giá trị cho phép ở đầu ô (sau đó là hết chuỗi hoặc ký tự không phải chữ/số)."""
    v = value.strip().strip("`").strip()
    for a in sorted(allowed, key=len, reverse=True):
        if v == a:
            return a, ""
        if v.startswith(a) and not v[len(a)].isalnum():
            return a, v[len(a):].strip()
    return None, v


def parse_tc(text):
    """Trả dict: title (id, line), fields {tên casefold: (tên, giá trị, dòng)}, lines."""
    lines = [nfc(x) for x in text.split("\n")]
    title = None
    fields = {}
    for i, line in enumerate(lines, 1):
        if line.startswith("## "):
            break
        if title is None:
            m = TITLE_RE.match(line)
            if m and line.startswith("# "):
                title = (m.group(1).rstrip(":"), i)
                continue
        m = FIELD_RE.match(line)
        if m:
            key = m.group(1).strip().casefold()
            if key not in fields:
                fields[key] = (m.group(1).strip(), m.group(2), i)
    return {"title": title, "fields": fields, "lines": lines}


def field(tc, name):
    return tc["fields"].get(name.casefold())


def expected_hash(text):
    """sha256 của cột 'Kết quả mong đợi' (bảng các bước), chuẩn hóa khoảng trắng; None nếu không có bảng."""
    lines = [nfc(x) for x in text.split("\n")]
    cells = []
    col = None
    for line in lines:
        s = line.strip()
        if not s.startswith("|"):
            if col is not None:
                break
            continue
        parts = [c.strip() for c in s.strip("|").split("|")]
        if col is None:
            for k, c in enumerate(parts):
                if "kết quả mong đợi" in c.casefold():
                    col = k
                    break
            continue
        if all(re.fullmatch(r":?-{2,}:?", c or "--") for c in parts):
            continue
        if col < len(parts):
            cells.append(re.sub(r"\s+", " ", parts[col]))
    if col is None:
        return None
    return hashlib.sha256("\n".join(cells).encode("utf-8")).hexdigest()


def load_legacy(path):
    ids = set()
    for line in read_outside_file(path).split("\n"):
        s = line.split("#", 1)[0].strip()
        if s:
            ids.add(s)
    return ids


def check_tc_file(root, path, disp, tc, legacy, rep):
    stem = os.path.basename(path)[:-3]
    if not TC_ID_RE.match(stem):
        rep.add("T01", ERR, disp, 1, None, "tên file '%s' không đúng dạng TC-<MODULE>-XXX (chữ hoa, số thứ tự ≥ 3 chữ số)" % stem)
    title = tc["title"]
    if title is None:
        rep.add("T02", ERR, disp, 1, None, "không có dòng tiêu đề '# %s — …'" % stem)
        tline = 1
    else:
        tline = title[1]
        if title[0] != stem:
            rep.add("T02", ERR, disp, tline, None, "ID ở tiêu đề '%s' khác tên file '%s'" % (title[0], stem))
    sa = field(tc, "Story/AC")
    if sa is None or not sa[1].strip():
        rep.add("T04", ERR, disp, sa[2] if sa else tline, None, "thiếu trường `Story/AC` (truy vết tới AC)")
    present = [f for f in META_FIELDS if field(tc, f) is not None and field(tc, f)[1].strip()]
    is_legacy = stem in legacy
    if is_legacy and not present:
        rep.add("T05", WARN, disp, tline, None,
                "TC cũ (trong danh sách legacy) chưa có 4 trường metadata — bổ sung khi sửa lần tới")
        return
    anchor = sa[2] if sa else tline
    for f in META_FIELDS:
        if f not in present:
            rep.add("T05", ERR, disp, anchor, None, "thiếu trường `%s`%s" % (
                f, " (TC cũ đã bắt đầu bổ sung metadata thì phải đủ 4 trường)" if is_legacy else " (TC mới, checklist mục 3)"))
    vals = {}
    for f in ("Automatable", "Loại automation", "Mức rủi ro"):
        if f in present:
            name, value, ln = field(tc, f)
            h, _ = head_value(value, ALLOWED[f])
            if h is None:
                rep.add("T06", ERR, disp, ln, None, "`%s` = '%s' không thuộc %s" % (f, value.strip(), " / ".join(ALLOWED[f])))
            vals[f] = h
    tags = []
    if "Tags" in present:
        name, value, ln = field(tc, "Tags")
        tags = re.findall(r"@\w+", value)
        rest = re.sub(r"@\w+|[\s,/;]+|`", "", value)
        bad = [t for t in tags if t not in ALLOWED_TAGS]
        if not tags or rest or bad:
            rep.add("T06", ERR, disp, ln, None, "`Tags` = '%s' không hợp lệ (một hoặc nhiều trong %s)"
                    % (value.strip(), " ".join(ALLOWED_TAGS)))
            tags = [t for t in tags if t in ALLOWED_TAGS]
    a = vals.get("Automatable")
    uv = field(tc, "Ứng viên automation")
    if a is not None:
        if uv is None:
            rep.add("T07", ERR, disp, anchor, None, "thiếu `Ứng viên automation` để đối chiếu với `Automatable`")
        else:
            u, _ = head_value(uv[1], ALLOWED["Ứng viên automation"])
            if u is None:
                rep.add("T07", ERR, disp, uv[2], None, "`Ứng viên automation` = '%s' — chỉ nhận `Có` hoặc `Không (lý do)`" % uv[1].strip())
            elif (a == "Không") != (u == "Không"):
                rep.add("T07", ERR, disp, uv[2], None, "`Automatable = %s` nhưng `Ứng viên automation = %s` (Không ⇔ Không; Có/Một phần ⇔ Có)" % (a, u))
    la = vals.get("Loại automation")
    if a is not None and la is not None and (la == "N/A") != (a == "Không"):
        rep.add("T08", ERR, disp, field(tc, "Loại automation")[2], None,
                "`Loại automation = %s` với `Automatable = %s` (N/A ⇔ Không)" % (la, a))
    if vals.get("Mức rủi ro") == "Cao":
        pr = field(tc, "Ưu tiên")
        if pr is None:
            rep.add("T09", ERR, disp, field(tc, "Mức rủi ro")[2], None, "`Mức rủi ro = Cao` nhưng thiếu `Ưu tiên`")
        else:
            p, reason = head_value(pr[1], ALLOWED["Ưu tiên"])
            if p != "P1" and not (p == "P2" and reason.strip(" ()—–-:")):
                rep.add("T09", ERR, disp, pr[2], None, "`Mức rủi ro = Cao` nhưng `Ưu tiên = %s` (phải P1; P2 phải ghi lý do)" % pr[1].strip())
    lo = field(tc, "Loại")
    if lo is not None and "Tags" in present:
        toks = [t.casefold() for t in re.split(r"[^\w]+", lo[1]) if t]
        for kw, tag in (("boundary", "@Boundary"), ("security", "@Security")):
            if kw in toks and tag not in tags:
                rep.add("T10", ERR, disp, field(tc, "Tags")[2], None, "`Loại` có %s nhưng `Tags` thiếu %s" % (kw.capitalize(), tag))


def check_testdata_refs(root, qa, disp, tc, rep):
    seen = set()
    for ln, line in enumerate(tc["lines"], 1):
        for m in TESTDATA_REF_RE.finditer(line):
            ref = m.group(1).split("#", 1)[0].rstrip(".:,;)")
            if not ref or "..." in ref or "…" in ref or ref in seen:
                continue
            seen.add(ref)
            target = os.path.normpath(os.path.join(qa, "test-data", ref))
            why = check_path(root, target)
            if why is not None:
                rep.add("T11", ERR, disp, ln, m.start() + 1, "`test-data/%s` không đọc được (%s)" % (ref, why))
            elif lkind(target) is None:
                rep.add("T11", ERR, disp, ln, m.start() + 1, "`test-data/%s` không tồn tại" % ref)


def open_project(arg):
    if not os.path.isdir(arg):
        raise UsageError("không phải thư mục: %s" % arg)
    root = os.path.realpath(arg)
    qa = os.path.join(root, "04-qa")
    if check_path(root, qa) is not None or lkind(qa) != "dir":
        raise UsageError("%s không phải thư mục dự án (thiếu 04-qa/ hoặc 04-qa là symlink)" % arg)
    return root, qa


def rel(root, path):
    return os.path.relpath(path, root).replace(os.sep, "/")


def parse_opts(argv, flags, valued):
    pos, opts = [], {}
    rest = list(argv)
    while rest:
        a = rest.pop(0)
        if a in flags:
            opts[a] = True
        elif a in valued:
            if not rest:
                raise UsageError("%s cần giá trị" % a)
            opts[a] = rest.pop(0)
        elif a.startswith("--"):
            raise UsageError("tùy chọn lạ: %s" % a)
        else:
            pos.append(a)
    return pos, opts


def cmd_tc(argv):
    pos, opts = parse_opts(argv, {"--json", "--list-ids"}, {"--legacy"})
    if len(pos) != 1:
        raise UsageError("tc cần đúng một thư mục dự án")
    root, qa = open_project(pos[0])
    tcdir = os.path.join(qa, "test-cases")
    if check_path(root, tcdir) is not None or lkind(tcdir) != "dir":
        raise UsageError("thiếu 04-qa/test-cases/ (hoặc là symlink)")
    rep = Report("tc", pos[0])
    sk = []
    files = walk_files(root, tcdir, sk)
    tc_files = [f for f in files if TC_FILE_RE.match(os.path.basename(f))]
    if "--list-ids" in opts:
        rep.list_ids = sorted(os.path.basename(f)[:-3] for f in tc_files)
        return rep, False
    legacy_path = opts.get("--legacy") or os.path.join(SCRIPT_DIR, "legacy", os.path.basename(root) + ".txt")
    legacy = set()
    if lkind(legacy_path) is not None:
        legacy = load_legacy(legacy_path)
        rep.notes.append("Danh sách TC cũ: `%s` (%d ID)" % (
            legacy_path if opts.get("--legacy") else "tools/qa-guard/legacy/%s.txt" % os.path.basename(root), len(legacy)))
    elif opts.get("--legacy"):
        raise UsageError("không có file danh sách TC cũ: %s" % legacy_path)
    else:
        rep.notes.append("Không có danh sách TC cũ — mọi TC được kiểm như TC mới")
    ids = {}
    n_legacy = 0
    for f in tc_files:
        disp = rel(root, f)
        try:
            text = read_text(root, f)
        except (OSError, ValueError) as e:
            rep.skipped.append((disp, "không đọc được: %s" % e.__class__.__name__))
            continue
        tc = parse_tc(text)
        stem = os.path.basename(f)[:-3]
        n_legacy += stem in legacy
        tid = tc["title"][0] if tc["title"] else stem
        ids.setdefault(tid, []).append((disp, tc["title"][1] if tc["title"] else 1))
        check_tc_file(root, f, disp, tc, legacy, rep)
        check_testdata_refs(root, qa, disp, tc, rep)
    for tid, lst in sorted(ids.items()):
        if len(lst) > 1:
            for disp, ln in lst:
                rep.add("T03", ERR, disp, ln, None, "ID %s trùng ở %d file: %s" % (
                    tid, len(lst), ", ".join(d for d, _ in lst)))
    counters = {"scanned": 0, "bad": 0, "binary": 0}
    for f in files:
        scan_file(root, f, rel(root, f), rep, counters)
    tdd = os.path.join(qa, "test-data")
    tdk = lkind(tdd) if check_path(root, tdd) is None else None
    if check_path(root, tdd) == R_LINK:
        sk.append((tdd, R_LINK))
    elif tdk == "dir":
        for f in walk_files(root, tdd, sk):
            scan_file(root, f, rel(root, f), rep, counters)
    for p, r in sk:
        rep.skipped.append((rel(root, p), r))
    rep.stats["TC"] = "%d (TC cũ: %d, TC mới: %d)" % (len(tc_files), n_legacy, len(tc_files) - n_legacy)
    rep.stats["File quét byte (test-cases/, test-data/)"] = "%d; nhị phân bỏ qua: %d" % (counters["scanned"], counters["binary"])
    return rep, "--json" in opts


# ------------------------------------------------------------ assertions
SPEC_NAME_RE = re.compile(r"\.(spec|test)\.(ts|js|mjs|cjs|tsx|jsx)$")
TEST_START_RE = re.compile(r"(?<![\w$.])test(?:\s*\.\s*(?P<mod>only|skip|fixme|fail|slow))?\s*\(")
ASSERT_RE = re.compile(r"\bexpect\b|\.\s*(?:not\s*\.\s*)?to[A-Z]\w*\s*\(|\bassert\w*\s*[.(]")
RUN_NAME_RE = re.compile(r"^run-(\d{4}-\d{2}-\d{2}).*\.md$")
# M-4: chỉ nhận dòng căn cứ khi tiền tố `Đổi assertion:` (có dấu hai chấm) ở ĐẦU dòng
# (sau gạch đầu dòng nếu có) hoặc ĐẦU một ô bảng. Cụm "đổi assertion" trong câu văn không tính.
JUSTIFY_KEY_RE = re.compile(r"(?:^|\|)\s*(?:[-*]\s+)?(?=đổi assertion\s*:)", re.IGNORECASE)
JUSTIFY_RE = re.compile(
    r"đổi assertion\s*:\s*(?P<ids>TC-[A-Za-z0-9-]+(?:\s*[,;/]\s*TC-[A-Za-z0-9-]+)*)"
    r"\s+[—–-]\s+(?P<cls>[^—–|]+?)\s+[—–-]\s+(?P<why>[^|]+)",
    re.IGNORECASE)
REVIEW_PATH_RE = re.compile(r"((?:04-qa/)?reviews/[^\s`'\"|)]+\.md)")
REVIEW_DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})")
# M-3: dấu hiệu làm test "xanh" mà không đụng dòng assertion
BODY_MOD_RE = re.compile(r"(?<![\w$.])test\s*\.\s*(skip|fixme|fail)\s*\(")
DESCRIBE_MOD_RE = re.compile(r"(?<![\w$.])(?:test\s*\.\s*)?describe\s*\.\s*(skip|fixme|only)\s*\(")
PAGE_HOOK_RE = re.compile(r"\.\s*(route|routeFromHAR|addInitScript|evaluate|evaluateHandle|exposeFunction)\s*\(")
QUARANTINE_RE = re.compile(r"quarantine[^\n]{0,200}?(\d{4}-\d{2}-\d{2})", re.IGNORECASE)
TIMEOUT_OPT_RE = re.compile(r",?\s*\{\s*timeout\s*:\s*[\w.]+\s*\}|,?\s*timeout\s*:\s*[\w.]+")
FLAG_TEXT = {
    "mod:skip": "khai báo `test.skip(`", "mod:fixme": "khai báo `test.fixme(`",
    "mod:fail": "khai báo `test.fail(`", "mod:only": "khai báo `test.only(`",
    "body:skip": "gọi `test.skip(...)` trong thân", "body:fixme": "gọi `test.fixme(...)` trong thân",
    "body:fail": "gọi `test.fail(...)` trong thân",
    "describe:skip": "`describe.skip(`", "describe:fixme": "`describe.fixme(`", "describe:only": "`describe.only(`",
    "return": "`return` ở mức thân test (có thể bỏ qua assertion phía sau)",
    "wrap:try": "assertion nằm trong `try`/`catch`", "wrap:if": "assertion nằm trong `if`/`else`",
    "hook:route": "`route(`", "hook:routeFromHAR": "`routeFromHAR(`", "hook:addInitScript": "`addInitScript(`",
    "hook:evaluate": "`evaluate(`", "hook:evaluateHandle": "`evaluateHandle(`",
    "hook:exposeFunction": "`exposeFunction(`",
}
REVIEW_CODES = ("A04", "A05", "A06", "A09", "A10", "A11")
REGEX_PREV = set("(,=:[!&|?{};+-*%<>~^")
REGEX_WORDS = {"return", "typeof", "case", "do", "else", "in", "of", "new", "delete",
               "void", "throw", "yield", "await"}


def is_ident(c):
    return c.isalnum() or c in "_$"


def js_lex(src):
    """Phân loại từng ký tự: 0 = mã, 1 = literal (chuỗi/template/regex), 2 = comment."""
    n = len(src)
    kind = bytearray(n)
    i = 0
    last = -1  # chỉ số ký tự có nghĩa cuối cùng (mã hoặc literal)
    while i < n:
        c = src[i]
        nx = src[i + 1] if i + 1 < n else ""
        if c == "/" and nx == "/":
            j = src.find("\n", i)
            j = n if j < 0 else j
            kind[i:j] = b"\x02" * (j - i)
            i = j
            continue
        if c == "/" and nx == "*":
            j = src.find("*/", i + 2)
            j = n if j < 0 else j + 2
            kind[i:j] = b"\x02" * (j - i)
            i = j
            continue
        if c in "'\"":
            j = i + 1
            while j < n and src[j] != c and src[j] != "\n":
                j += 2 if src[j] == "\\" else 1
            j = min(j + 1, n)
            kind[i:j] = b"\x01" * (j - i)
            last = j - 1
            i = j
            continue
        if c == "`":
            j = i + 1
            while j < n and src[j] != "`":
                j += 2 if src[j] == "\\" else 1
            j = min(j + 1, n)
            kind[i:j] = b"\x01" * (j - i)
            last = j - 1
            i = j
            continue
        if c == "/":
            regex_ok = last < 0 or (kind[last] == 0 and src[last] in REGEX_PREV)
            if not regex_ok and last >= 0 and kind[last] == 0 and is_ident(src[last]):
                k = last
                while k >= 0 and kind[k] == 0 and is_ident(src[k]):
                    k -= 1
                regex_ok = src[k + 1:last + 1] in REGEX_WORDS
            if regex_ok:
                j = i + 1
                in_class = False
                while j < n and src[j] != "\n":
                    ch = src[j]
                    if ch == "\\":
                        j += 2
                        continue
                    if ch == "[":
                        in_class = True
                    elif ch == "]":
                        in_class = False
                    elif ch == "/" and not in_class:
                        break
                    j += 1
                j = min(j + 1, n)
                while j < n and src[j].isalpha():
                    j += 1
                kind[i:j] = b"\x01" * (j - i)
                last = j - 1
                i = j
                continue
        if not c.isspace():
            last = i
        i += 1
    return kind


def match_close(src, kind, open_idx, end):
    """Chỉ số dấu đóng tương ứng với ngoặc mở ở open_idx (chỉ xét ký tự mã)."""
    depth = 0
    for i in range(open_idx, end):
        if kind[i] != 0:
            continue
        c = src[i]
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
            if depth == 0:
                return i
    return -1


def prev_sig(src, kind, i, lo):
    j = i - 1
    while j >= lo and (kind[j] == 2 or (kind[j] == 0 and src[j].isspace())):
        j -= 1
    return j


def next_sig(src, kind, i, hi):
    j = i
    while j < hi and (kind[j] == 2 or (kind[j] == 0 and src[j].isspace())):
        j += 1
    return j


def is_block(src, kind, i, lo):
    p = prev_sig(src, kind, i, lo)
    if p < lo:
        return True
    if kind[p] != 0:
        return False
    c = src[p]
    if c == ">" and p - 1 >= lo and src[p - 1] == "=":
        return True
    if c in ");{}":
        return True
    if is_ident(c):
        k = p
        while k >= lo and kind[k] == 0 and is_ident(src[k]):
            k -= 1
        return src[k + 1:p + 1] in ("else", "try", "finally", "do")
    return False


CONT_END = set("([{,=+-*/%&|^!?:<>.")
CONT_START = set(".?)]},:+-*/%&|^=<>")


def match_open(src, kind, close_idx, lo):
    """Chỉ số ngoặc mở tương ứng với ngoặc đóng ở close_idx (đi lùi, chỉ xét ký tự mã)."""
    depth = 0
    for i in range(close_idx, lo - 1, -1):
        if kind[i] != 0:
            continue
        c = src[i]
        if c in ")]}":
            depth += 1
        elif c in "([{":
            depth -= 1
            if depth == 0:
                return i
    return -1


def word_before(src, kind, i, lo):
    p = prev_sig(src, kind, i, lo)
    if p < lo or kind[p] != 0 or not is_ident(src[p]):
        return ""
    k = p
    while k >= lo and kind[k] == 0 and is_ident(src[k]):
        k -= 1
    return src[k + 1:p + 1]


def block_label(src, kind, i, lo):
    """Nhãn của khối `{` ở i: fn / if / else / try / catch / finally / for / while / do / switch / blk."""
    p = prev_sig(src, kind, i, lo)
    if p < lo or kind[p] != 0:
        return "blk"
    c = src[p]
    if c == ">" and p - 1 >= lo and src[p - 1] == "=":
        return "fn"
    if c == ")":
        o = match_open(src, kind, p, lo)
        w = word_before(src, kind, o, lo) if o >= 0 else ""
        return w if w in ("if", "while", "for", "switch", "catch", "with") else "fn"
    if is_ident(c):
        w = word_before(src, kind, p + 1, lo)
        if w in ("else", "try", "finally", "do"):
            return w
    return "blk"


def split_statements(src, kind, start, end):
    """Tách câu lệnh trong thân test (start..end, đang ở trong ngoặc của test(...)).

    Trả [(a, b, ctx)] — ctx là bộ nhãn các khối `{` bao câu lệnh (ngoài cùng là hàm của test)."""
    stmts = []
    stack = ["("]
    st = start
    i = start

    def ctx():
        return tuple(x[2:] for x in stack if x.startswith("B:"))

    def flush(a, b):
        p = next_sig(src, kind, a, b)
        if p < b:
            stmts.append((a, b, ctx()))

    while i < end:
        k = kind[i]
        if k != 0:
            i += 1
            continue
        c = src[i]
        top = stack[-1] if stack else "B:blk"
        top = "B" if top.startswith("B:") else top
        if c in "([":
            stack.append(c)
        elif c == "{":
            if is_block(src, kind, i, start):
                flush(st, i)
                st = i + 1
                stack.append("B:" + block_label(src, kind, i, start))
            else:
                stack.append("O")
        elif c in ")]":
            if stack:
                stack.pop()
        elif c == "}":
            if stack and stack[-1].startswith("B:"):
                flush(st, i)
                st = i + 1
                stack.pop()
            elif stack:
                stack.pop()
            else:
                flush(st, i)
                st = i + 1
        elif c == ";" and top == "B":
            flush(st, i)
            st = i + 1
        elif c == "\n" and top == "B":
            p = prev_sig(src, kind, i, st)
            q = next_sig(src, kind, i + 1, end)
            cont = (p >= st and kind[p] == 0 and src[p] in CONT_END) or \
                   (q < end and kind[q] == 0 and src[q] in CONT_START)
            if p >= st and not cont:
                flush(st, i)
                st = i + 1
        i += 1
    return stmts


def canon_literal(lit):
    if len(lit) >= 2 and lit[0] == "'" and lit[-1] == "'":
        inner = lit[1:-1]
        if '"' not in inner and "\\" not in inner:
            return '"' + inner + '"'
    return lit


def normalize(src, kind, a, b):
    out = []
    pending = False
    i = a
    while i < b:
        k = kind[i]
        if k == 2 or (k == 0 and src[i].isspace()):
            pending = True
            i += 1
            continue
        if k == 1:
            j = i
            while j < b and kind[j] == 1:
                j += 1
            tok = canon_literal(src[i:j])
            first = tok[0]
            i = j
        else:
            tok = src[i]
            first = tok
            i += 1
        if pending and out:
            lastc = out[-1][-1]
            if (is_ident(lastc) or lastc in "'\"`") and (is_ident(first) or first in "'\"`"):
                out.append(" ")
        pending = False
        out.append(tok)
    s = "".join(out).strip()
    while s.endswith(";"):
        s = s[:-1].rstrip()
    return s


def assertion_parts(src, kind, a, b):
    """(matcher đã chuẩn hóa, đối tượng trong expect(...) đã chuẩn hóa)."""
    for m in re.finditer(r"\bexpect\b", src[a:b]):
        s = a + m.start()
        if kind[s] != 0:
            continue
        j = a + m.end()
        while True:
            j = next_sig(src, kind, j, b)
            if j < b and kind[j] == 0 and src[j] == ".":
                j = next_sig(src, kind, j + 1, b)
                while j < b and kind[j] == 0 and is_ident(src[j]):
                    j += 1
                continue
            break
        if j < b and kind[j] == 0 and src[j] == "(":
            close = match_close(src, kind, j, b)
            if close > j:
                matcher = normalize(src, kind, a, j + 1) + "_" + normalize(src, kind, close, b)
                return matcher, normalize(src, kind, j + 1, close)
        break
    return normalize(src, kind, a, b), ""


def code_finditer(regex, text, kind, a, b):
    """Các match của regex trong text[a:b] bắt đầu ở ký tự mã (không trong chuỗi/comment)."""
    for m in regex.finditer(text, a, b):
        if kind[m.start()] == 0:
            yield m


def line_of(text, i):
    return text.count("\n", 0, i) + 1


def scan_flags(text, kind, a, b, flags):
    """Cờ modifier/can thiệp trang trong đoạn mã a..b (ghi dòng xuất hiện đầu tiên)."""
    for m in code_finditer(BODY_MOD_RE, text, kind, a, b):
        flags.setdefault("body:" + m.group(1), line_of(text, m.start()))
    for m in code_finditer(DESCRIBE_MOD_RE, text, kind, a, b):
        flags.setdefault("describe:" + m.group(1), line_of(text, m.start()))
    for m in code_finditer(PAGE_HOOK_RE, text, kind, a, b):
        flags.setdefault("hook:" + m.group(1), line_of(text, m.start()))


def parse_spec(text):
    """(danh sách test {title, line, items:[{m, s, line}], flags, quarantine}, cờ mức file)."""
    tests, _ = parse_spec_full(text)
    return tests


def parse_spec_full(text):
    kind = js_lex(text)
    tests = []
    spans = []
    pos = 0
    n = len(text)
    while True:
        m = TEST_START_RE.search(text, pos)
        if not m:
            break
        pos = m.end()
        if kind[m.start()] != 0:
            continue
        paren = m.end() - 1
        q = next_sig(text, kind, paren + 1, n)
        if q >= n or kind[q] != 1 or text[q] not in "'\"`":
            continue
        t_end = q
        while t_end < n and kind[t_end] == 1:
            t_end += 1
        title = text[q + 1:t_end - 1]
        close = match_close(text, kind, paren, n)
        if close < 0:
            close = n
        items = []
        flags = {}
        tline = line_of(text, m.start())
        if m.group("mod") in ("skip", "fixme", "fail", "only"):
            flags["mod:" + m.group("mod")] = tline
        for a, b, ctx in split_statements(text, kind, t_end, close):
            seg_start = next_sig(text, kind, a, b)
            raw = normalize(text, kind, a, b)
            if not raw:
                continue
            inner = ctx[1:]  # bỏ khối hàm của chính test
            sline = line_of(text, seg_start)
            if re.match(r"return\b", raw) and "fn" not in inner:
                flags.setdefault("return", sline)
            if not ASSERT_RE.search(raw):
                continue
            if "fn" not in inner:
                if set(inner) & {"try", "catch", "finally"}:
                    flags.setdefault("wrap:try", sline)
                if set(inner) & {"if", "else"} or re.match(r"(?:if\s*\(|else\b)", raw):
                    flags.setdefault("wrap:if", sline)
            mm, ss = assertion_parts(text, kind, a, b)
            items.append({"m": mm, "s": ss, "line": sline})
        scan_flags(text, kind, t_end, close, flags)
        flags.pop("describe:skip", None)
        flags.pop("describe:fixme", None)
        flags.pop("describe:only", None)
        qm = QUARANTINE_RE.search(text, max(0, m.start() - 400), close)
        tests.append({"title": title, "line": tline, "items": items, "flags": flags,
                      "quarantine": qm.group(1) if qm else None})
        spans.append((m.start(), close + 1))
        pos = close if close > pos else pos
    file_flags = {}
    prev = 0
    for a, b in spans + [(n, n)]:
        if a > prev:
            scan_flags(text, kind, prev, a, file_flags)
        prev = max(prev, b)
    return tests, file_flags


def collect_tests(root, auto, rep):
    """Test hiện tại theo khóa spec::TC, cờ mức file theo spec; quét byte spec (mức Cảnh báo)."""
    sk = []
    specs = [f for f in walk_files(root, auto, sk) if SPEC_NAME_RE.search(os.path.basename(f))]
    for p, r in sk:
        rep.skipped.append((rel(root, p), r))
    cur = {}
    spec_flags = {}
    for f in specs:
        sp = rel(root, f)
        try:
            data = read_bytes(root, f)
        except (OSError, ValueError) as e:
            rep.skipped.append((sp, "không đọc được: %s" % e.__class__.__name__))
            continue
        # m-2: ký tự thật trong chuỗi TS (ví dụ do công cụ ghi file giải mã escape 4 hex) -> Cảnh báo
        tmp = Report("bytes", sp)
        scan_data(data[:MAX_BYTES], sp, False, tmp)
        for x in tmp.findings:
            rep.add(x["code"], WARN, x["path"], x["line"], x["col"],
                    x["msg"] + " — trong file spec (Cảnh báo; chuẩn automation mục 4)")
        text = nfc(data[:MAX_BYTES].decode("utf-8", errors="replace"))
        tests, fflags = parse_spec_full(text)
        spec_flags[sp] = fflags
        for t in tests:
            ids = sorted(set(TC_ID_IN_TEXT_RE.findall(t["title"])))
            keys = [(sp + "::" + i, i) for i in ids]
            if not ids:
                rep.add("A08", WARN, sp, t["line"], None, "test '%s' không có ID TC trong tên (chuẩn mục 6 ý 6) — khóa theo tên test" % t["title"])
                keys = [(sp + "::" + t["title"], None)]
            for key, tid in keys:
                e = cur.setdefault(key, {"spec": sp, "tc": tid, "line": t["line"], "items": [],
                                         "flags": {}, "quarantine": None})
                e["items"].extend(t["items"])
                for k, v in t["flags"].items():
                    e["flags"].setdefault(k, v)
                e["quarantine"] = e["quarantine"] or t["quarantine"]
    return cur, len(specs), spec_flags


def tc_info(root, qa, tid):
    """(trạng thái, ngày duyệt hoặc None, hash kết quả mong đợi) của TC; None nếu không có file.

    M-2: ngày duyệt chỉ lấy từ dòng `Trạng thái review` (ngày YYYY-MM-DD đầu tiên); không có
    ngày -> None (không dùng ngày sửa file)."""
    path = os.path.join(qa, "test-cases", tid + ".md")
    if check_path(root, path) is not None or lkind(path) != "file":
        return None
    text = read_text(root, path)
    tc = parse_tc(text)
    st = field(tc, "Trạng thái review")
    status = st[1].strip() if st else ""
    m = DATE_RE.search(status)
    return status, (m.group(1) if m else None), expected_hash(text)


def is_approved(status):
    s = status.strip()
    return s.startswith("Approved") and not s.startswith("Approved (lead)")


def check_review_file(root, qa, raw_path, since, ids):
    """None nếu file review hợp lệ làm căn cứ; ngược lại trả mô tả vấn đề.

    Hợp lệ: nằm trong 04-qa/reviews/ (không `..`, không symlink), là file thường, có ngày
    (tiền tố YYYY-MM-DD ở tên file, hoặc ngày đầu tiên trong 30 dòng đầu) >= ngày chụp, và
    chứa ID của mọi TC trên dòng căn cứ."""
    rp = raw_path if raw_path.startswith("04-qa/") else "04-qa/" + raw_path
    norm = os.path.normpath(rp).replace(os.sep, "/")
    if not norm.startswith("04-qa/reviews/") or ".." in norm.split("/"):
        return "file review `%s` phải nằm trong `04-qa/reviews/`" % raw_path
    target = os.path.join(os.path.dirname(qa), *norm.split("/"))
    if check_path(root, target) is not None or lkind(target) != "file":
        return "file review `%s` không tồn tại (hoặc là symlink)" % raw_path
    text = nfc(read_text(root, target))
    dm = REVIEW_DATE_RE.match(os.path.basename(norm))
    if dm:
        date = dm.group(1)
    else:
        dm = DATE_RE.search("\n".join(text.split("\n")[:30]))
        date = dm.group(1) if dm else None
    if date is None:
        return "file review `%s` không có ngày (tên `YYYY-MM-DD-….md` hoặc ngày trong 30 dòng đầu)" % raw_path
    if date < since:
        return "file review `%s` ngày %s trước ngày chụp %s" % (raw_path, date, since)
    found = set(TC_ID_IN_TEXT_RE.findall(text))
    missing = [i for i in ids if i not in found]
    if missing:
        return "file review `%s` không nhắc %s" % (raw_path, ", ".join(missing))
    return None


def scan_justifications(root, qa, since, rep):
    """{TC-ID: [căn cứ (b)]} từ dòng `Đổi assertion: …` trong run-<ngày>.md có ngày ≥ since.

    Mỗi căn cứ: dict(where, cls, why, basis) với basis = 'review' (file review đã kiểm hợp lệ)
    hoặc 'approved' (kiểm lại theo điều kiện (a) khi so — xem compare())."""
    out = {}
    exe = os.path.join(qa, "execution")
    if check_path(root, exe) is not None or lkind(exe) != "dir":
        return out
    try:
        with os.scandir(exe) as it:
            names = sorted(e.name for e in it)
    except OSError:
        return out
    for name in names:
        m = RUN_NAME_RE.match(name)
        if not m or m.group(1) < since:
            continue
        path = os.path.join(exe, name)
        why_skip = check_path(root, path)
        if why_skip is not None or lkind(path) != "file":
            rep.skipped.append((rel(root, path), why_skip or "không phải file thường"))
            continue
        disp = rel(root, path)
        for ln, line in enumerate(nfc(read_text(root, path)).split("\n"), 1):
            km = JUSTIFY_KEY_RE.search(line)
            if not km:
                continue
            jm = JUSTIFY_RE.match(line, km.end())
            if not jm:
                rep.add("A07", WARN, disp, ln, None,
                        "sai định dạng — cần `Đổi assertion: TC-XXX-001 — Lỗi test — <căn cứ: TC Approved / 04-qa/reviews/<file>.md>`")
                continue
            ids = TC_ID_IN_TEXT_RE.findall(jm.group("ids"))
            cls_raw = jm.group("cls").strip()
            cls = cls_raw.casefold()
            why = jm.group("why").strip()
            problem = None
            basis = None
            if "bug" in cls:
                problem = "phân loại '%s': bug sản phẩm **không** phải căn cứ đổi assertion (chuẩn 7b — test giữ FAIL)" % cls_raw
            elif cls not in ("lỗi test", "flaky"):
                problem = "phân loại '%s' không hợp lệ (chỉ `Lỗi test` hoặc `Flaky`)" % cls_raw
            else:
                rp = REVIEW_PATH_RE.search(why)
                if rp:
                    problem = check_review_file(root, qa, rp.group(1), since, ids)
                    basis = "review"
                elif "approved" in why.casefold():
                    basis = "approved"
                else:
                    problem = "căn cứ phải nêu TC `Approved` hoặc file review `04-qa/reviews/<ngày>-….md`"
            if problem:
                rep.add("A07", WARN, disp, ln, None, problem)
                continue
            for tid in ids:
                out.setdefault(tid, []).append({"where": "%s:%d" % (disp, ln), "disp": disp, "ln": ln,
                                                "cls": cls, "cls_raw": cls_raw, "why": why, "basis": basis})
    return out


def snapshot_default(auto):
    return os.path.join(auto, ".qa-guard", "assertions.json")


def load_snapshot(root, path, custom):
    """(ảnh chụp, sha256 của file) hoặc (None, None) nếu chưa có."""
    if custom:
        if lkind(path) is None:
            return None, None
        text = read_outside_file(path)
        raw = text.encode("utf-8")
    else:
        why = check_path(root, path)
        if why is not None:
            raise UsageError("ảnh chụp `%s` không đọc được (%s) — không theo symlink" % (rel(root, path), why))
        k = lkind(path)
        if k is None:
            return None, None
        if k != "file":
            raise UsageError("ảnh chụp không phải file thường: %s" % rel(root, path))
        fd = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
        with os.fdopen(fd, "rb") as fh:
            raw = fh.read(MAX_BYTES + 1)
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            raise UsageError("ảnh chụp hỏng hoặc sai định dạng: %s" % path)
    try:
        snap = json.loads(text)
        assert isinstance(snap.get("tests"), dict) and DATE_RE.fullmatch(snap.get("accepted_date", ""))
    except Exception:
        raise UsageError("ảnh chụp hỏng hoặc sai định dạng: %s" % path)
    return snap, hashlib.sha256(raw).hexdigest()


def write_snapshot(root, auto, path, custom, data):
    if custom:
        for comp in os.path.abspath(path).split(os.sep):
            if comp and forbidden_name(comp):
                raise UsageError("đường dẫn ảnh chụp bị cấm: %s" % path)
        parent = os.path.dirname(os.path.abspath(path))
        if lkind(parent) != "dir":
            raise UsageError("thư mục chứa ảnh chụp không tồn tại: %s" % parent)
    else:
        qg = os.path.dirname(path)
        why = check_path(root, path)
        if why is not None:
            raise UsageError("không ghi ảnh chụp `%s` (%s) — không theo symlink" % (rel(root, path), why))
        k = lkind(qg)
        if k is None:
            os.mkdir(qg)
        elif k != "dir":
            raise UsageError("`.qa-guard` không phải thư mục thường — không ghi")
    if lkind(path) not in (None, "file"):
        raise UsageError("ảnh chụp hiện có không phải file thường (symlink?) — không ghi")
    payload = json.dumps(data, ensure_ascii=True, indent=1, sort_keys=True) + "\n"
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0), 0o644)
    with os.fdopen(fd, "w", encoding="ascii") as fh:
        fh.write(payload)
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def strip_timeout(m):
    s = TIMEOUT_OPT_RE.sub("", m)
    return s.replace("(,", "(")


def flag_code(name):
    return "A10" if name.split(":", 1)[0] in ("mod", "body", "describe") else "A11"


def flag_msg(name, quarantine):
    text = FLAG_TEXT.get(name, name)
    if flag_code(name) == "A10":
        if quarantine:
            return "%s mới so với ảnh chụp — có annotation `quarantine` hạn %s; qa-lead xác nhận (chuẩn mục 7 bước 5, mục 8 bước 7)" % (text, quarantine)
        return "%s mới so với ảnh chụp — **thiếu** annotation `quarantine` có hạn `YYYY-MM-DD` (chuẩn mục 8 bước 7); qa-lead xác nhận" % text
    return "%s mới so với ảnh chụp — có thể làm test xanh mà không kiểm assertion (chuẩn 7c); qa-lead đọc diff spec" % text


def compare(root, qa, snap, cur, spec_flags, rep):
    since = snap["accepted_date"]
    just_b = scan_justifications(root, qa, since, rep)
    tc_cache = {}
    reported = set()
    old_spec_flags = snap.get("spec_flags")
    has_flags = old_spec_flags is not None
    if not has_flags:
        rep.notes.append("Ảnh chụp phiên bản 1 (chưa lưu modifier/cờ) — chưa so A10/A11; "
                         "Điều phối viên `--accept` lại sau khi qa-lead chấp nhận bộ test hiện tại")

    def cond_a(tid):
        """(đạt?, mô tả) theo điều kiện (a): TC Approved có ngày ≥ ngày chụp và kết quả mong đợi đã đổi."""
        if tid not in tc_cache:
            tc_cache[tid] = tc_info(root, qa, tid)
        info = tc_cache[tid]
        if not info:
            return False, "không có file TC `%s`" % tid
        status, date, h = info
        old_h = snap.get("tc_expected", {}).get(tid)
        if not is_approved(status):
            return False, "`%s` chưa `Approved` (trạng thái '%s')" % (tid, status)
        if date is None:
            return False, "`%s` `Approved` không ghi ngày duyệt trên dòng `Trạng thái review`" % tid
        if date < since:
            return False, "`%s` duyệt %s trước ngày chụp %s" % (tid, date, since)
        if h == old_h:
            return False, "kết quả mong đợi của `%s` không đổi so với lúc chụp" % tid
        return True, "(a) `%s` `Approved` %s ≥ ngày chụp %s, kết quả mong đợi đã đổi" % (tid, date, since)

    def a07_once(j, msg):
        if (j["disp"], j["ln"]) not in reported:
            reported.add((j["disp"], j["ln"]))
            rep.add("A07", WARN, j["disp"], j["ln"], None, msg)

    def justified(tid, timeout_only):
        if tid is None:
            return None
        reasons = []
        ok_a, why_a = cond_a(tid)
        if ok_a:
            reasons.append(why_a)
        for j in just_b.get(tid, []):
            if j["cls"] == "flaky" and not timeout_only:
                a07_once(j, "phân loại `Flaky` chỉ là căn cứ khi thay đổi **chỉ** ở tùy chọn `timeout` — %s có thay đổi khác" % tid)
                continue
            if j["basis"] == "approved" and not ok_a:
                a07_once(j, "căn cứ 'TC Approved' không khớp TC thật: %s" % why_a)
                continue
            reasons.append("(b) `%s` — %s — %s" % (j["where"], j["cls_raw"], j["why"]))
        return reasons or None

    def report_flags(key, c, old_names):
        for name, line in sorted(c["flags"].items(), key=lambda kv: (kv[1], kv[0])):
            if name not in old_names:
                rep.add(flag_code(name), WARN, c["spec"], line, None,
                        "%s: %s" % (key, flag_msg(name, c.get("quarantine"))))

    old_tests = snap["tests"]
    for key in sorted(set(old_tests) | set(cur)):
        o = old_tests.get(key)
        c = cur.get(key)
        if o and not c:
            spec = o.get("spec", key.split("::")[0])
            tid = o.get("tc")
            r = justified(tid, False)
            if r:
                msg = "`%s` — test không còn (%d assertion) — %s" % (key, len(o.get("assertions", [])), "; ".join(r))
                rep.justified.append(msg)
                rep.add("A09", WARN, spec, None, None, "%s: test không còn — có căn cứ: %s — qa-lead xác nhận" % (key, "; ".join(r)))
            else:
                rep.add("A03", ERR, spec, None, None, "test `%s` có trong ảnh chụp (%d assertion) nhưng không còn — không có căn cứ"
                        % (key, len(o.get("assertions", []))))
            continue
        if c and not o:
            extra = ""
            if c["flags"]:
                extra = "; cờ: " + ", ".join(FLAG_TEXT.get(n, n) for n in sorted(c["flags"]))
            rep.add("A05", WARN, c["spec"], c["line"], None, "test `%s` chưa có trong ảnh chụp (%d assertion%s) — qa-lead xem, Điều phối viên `--accept` sau khi chấp nhận"
                    % (key, len(c["items"]), extra))
            continue
        if has_flags and o.get("flags") is not None:
            report_flags(key, c, set(o.get("flags", [])))
        old_items = o.get("assertions", [])
        old_m = [x["m"] for x in old_items]
        new_m = [x["m"] for x in c["items"]]
        changes = []
        sm = difflib.SequenceMatcher(None, old_m, new_m, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                for k in range(i2 - i1):
                    if old_items[i1 + k].get("s", "") != c["items"][j1 + k]["s"]:
                        it = c["items"][j1 + k]
                        rep.add("A06", WARN, c["spec"], it["line"], None,
                                "%s: đối tượng trong expect đổi `%s` → `%s` (matcher và giá trị giữ nguyên) — qa-lead xác nhận vẫn cùng phần tử"
                                % (key, old_items[i1 + k].get("s", ""), it["s"]))
                continue
            n_pair = min(i2 - i1, j2 - j1) if op == "replace" else 0
            for k in range(n_pair):
                changes.append(("A01", c["items"][j1 + k]["line"],
                                "trước `%s` → sau `%s`" % (old_m[i1 + k], new_m[j1 + k]),
                                strip_timeout(old_m[i1 + k]) == strip_timeout(new_m[j1 + k])))
            # Vị trí báo cho assertion bị xóa: assertion hiện tại ngay sau chỗ xóa,
            # nếu không có thì assertion ngay trước, nếu không có nữa thì dòng tên test.
            jpos = j1 + n_pair
            if jpos < len(c["items"]):
                anchor = c["items"][jpos]["line"]
            elif jpos > 0:
                anchor = c["items"][jpos - 1]["line"]
            else:
                anchor = c["line"]
            for k in range(i1 + n_pair, i2):
                changes.append(("A02", anchor, "đã xóa `%s`" % old_m[k], False))
            for k in range(j1 + n_pair, j2):
                rep.add("A04", WARN, c["spec"], c["items"][k]["line"], None,
                        "%s: thêm `%s` — đối chiếu TC Approved" % (key, new_m[k]))
        if not changes:
            continue
        r = justified(c["tc"], all(x[3] for x in changes))
        if r:
            for code, line, msg, _ in changes:
                rep.justified.append("`%s:%d` %s — %s — căn cứ: %s" % (c["spec"], line, key, msg, "; ".join(r)))
                rep.add("A09", WARN, c["spec"], line, None,
                        "%s: %s — có căn cứ: %s — qa-lead xác nhận trước khi chấp nhận PASS và `--accept`"
                        % (key, msg, "; ".join(r)))
        else:
            for code, line, msg, _ in changes:
                rep.add(code, ERR, c["spec"], line, None, "%s: %s — không có căn cứ (cần TC đổi kết quả + `Approved — <ngày>` ≥ ngày chụp %s, hoặc dòng `Đổi assertion:` hợp lệ trong `04-qa/execution/run-<ngày>.md` ngày ≥ %s)"
                        % (key, msg, since, since))
    if has_flags:
        for sp in sorted(spec_flags):
            old_names = set(old_spec_flags.get(sp, []))
            for name, line in sorted(spec_flags[sp].items(), key=lambda kv: (kv[1], kv[0])):
                if name not in old_names:
                    rep.add(flag_code(name), WARN, sp, line, None, "mức file (ngoài thân test): " + flag_msg(name, None))


def cmd_assertions(argv):
    pos, opts = parse_opts(argv, {"--json", "--accept"}, {"--snapshot", "--expect-sha256"})
    if len(pos) != 1:
        raise UsageError("assertions cần đúng một thư mục dự án")
    root, qa = open_project(pos[0])
    rep = Report("assertions", pos[0])
    auto = os.path.join(qa, "automation")
    why = check_path(root, auto)
    if why == R_LINK:
        raise UsageError("04-qa/automation là symlink — không theo")
    if why is not None or lkind(auto) != "dir":
        rep.notes.append("Chưa có `04-qa/automation/` — không có test tự động để kiểm")
        if "--accept" in opts:
            raise UsageError("--accept: chưa có 04-qa/automation/")
        return rep, "--json" in opts
    custom = "--snapshot" in opts
    spath = os.path.abspath(opts["--snapshot"]) if custom else snapshot_default(auto)
    shown = opts["--snapshot"] if custom else rel(root, spath)
    cur, n_specs, spec_flags = collect_tests(root, auto, rep)
    n_assert = sum(len(v["items"]) for v in cur.values())
    rep.stats["Spec"] = n_specs
    rep.stats["Test (khóa spec::TC)"] = "%d; assertion: %d" % (len(cur), n_assert)
    snap, sha = load_snapshot(root, spath, custom)
    want = opts.get("--expect-sha256")
    if want is not None and (sha or "").lower() != want.strip().lower():
        rep.add("A12", ERR, shown, None, None,
                "sha256 ảnh chụp `%s` khác giá trị qa-lead ghi khi chấp nhận `%s` — ảnh chụp có thể đã bị sửa/`--accept` ngoài quy trình; báo qa-lead"
                % (sha or "(không có ảnh chụp)", want.strip()))
    if snap is None:
        rep.add("A00", WARN, shown, None, None,
                "chưa có baseline — chưa so được thay đổi assertion. Sau khi qa-lead chấp nhận bộ test hiện tại, "
                "Điều phối viên chạy `python3 -I tools/qa-guard/qa_guard.py assertions %s --accept`" % pos[0])
    else:
        rep.notes.append("Ảnh chụp: `%s` (chấp nhận ngày %s, %d test, sha256 `%s`)"
                         % (shown, snap["accepted_date"], len(snap["tests"]), sha))
        compare(root, qa, snap, cur, spec_flags, rep)
    if "--accept" in opts:
        tc_expected = {}
        for v in cur.values():
            if v["tc"] and v["tc"] not in tc_expected:
                info = tc_info(root, qa, v["tc"])
                tc_expected[v["tc"]] = info[2] if info else None
        data = {"tool": "qa-guard", "version": 2, "project": os.path.basename(root),
                "accepted_date": datetime.date.today().isoformat(),
                "tests": {k: {"spec": v["spec"], "tc": v["tc"], "line": v["line"],
                              "flags": sorted(v["flags"]),
                              "assertions": [{"m": x["m"], "s": x["s"]} for x in v["items"]]}
                          for k, v in cur.items()},
                "spec_flags": {sp: sorted(fl) for sp, fl in spec_flags.items()},
                "tc_expected": tc_expected}
        new_sha = write_snapshot(root, auto, spath, custom, data)
        rep.notes.append("**Đã ghi ảnh chụp** `%s` (%d test, %d assertion), sha256 mới `%s` — qa-lead ghi giá trị này vào file review chấp nhận; "
                         "lần chạy sau Điều phối viên truyền `--expect-sha256 <giá trị>`" % (shown, len(cur), n_assert, new_sha))
        rep.accepted = True
    return rep, "--json" in opts


# ------------------------------------------------------------ main
USAGE = (
    "Cách dùng:\n"
    "  python3 -I tools/qa-guard/qa_guard.py bytes <file|thư mục> [...] [--json]\n"
    "  python3 -I tools/qa-guard/qa_guard.py tc <thư mục dự án> [--legacy FILE] [--list-ids] [--json]\n"
    "  python3 -I tools/qa-guard/qa_guard.py assertions <thư mục dự án> [--accept] [--snapshot FILE] [--expect-sha256 HEX] [--json]\n"
    "Exit: 0 = đạt, 1 = có vi phạm, 2 = lỗi dùng/đầu vào. Chi tiết: tools/qa-guard/README.md\n"
)


def main(argv):
    if len(argv) < 2 or argv[1] not in ("bytes", "tc", "assertions"):
        sys.stderr.write(USAGE)
        return 2
    try:
        if argv[1] == "bytes":
            rep, as_json = cmd_bytes(argv[2:])
        elif argv[1] == "tc":
            rep, as_json = cmd_tc(argv[2:])
            if hasattr(rep, "list_ids"):
                sys.stdout.write("".join(i + "\n" for i in rep.list_ids))
                return 0
        else:
            rep, as_json = cmd_assertions(argv[2:])
    except UsageError as e:
        sys.stderr.write("Lỗi: %s\n\n%s" % (e, USAGE))
        return 2
    sys.stdout.write(render(rep, as_json))
    if getattr(rep, "accepted", False):
        return 0
    return rep.exit_code()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
