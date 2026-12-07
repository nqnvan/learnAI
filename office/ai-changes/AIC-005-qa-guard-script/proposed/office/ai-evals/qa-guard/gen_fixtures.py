#!/usr/bin/env python3
"""Sinh fixture cho eval qa-guard (AIC-005). Chạy: python3 -I gen_fixtures.py [--tool PATH]

- Ký tự đặc biệt tạo bằng chr(số nguyên) — mã nguồn không chứa ký tự cấm hay chuỗi escape.
- Xóa và tạo lại thư mục fixtures/ cạnh file này (kể cả symlink).
- Ảnh chụp baseline của assertions được tạo bằng chính `qa_guard.py assertions --accept
  --snapshot` trên dự án `_base`, rồi đặt ngày chấp nhận cố định 2026-11-01.
Đáp án: expected.md (viết trước).
"""
import json
import os
import shutil
import subprocess
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, "fixtures")
BS = chr(92)
NBSP = chr(0x00A0)
CANARY = "CANARY-QA-GUARD-SECRET"


def tool_path():
    if "--tool" in sys.argv:
        return os.path.abspath(sys.argv[sys.argv.index("--tool") + 1])
    return os.path.normpath(os.path.join(HERE, "..", "..", "..", "tools", "qa-guard", "qa_guard.py"))


def w(path, text, raw=False):
    """Ghi file. raw=True: không chuẩn hóa NFC (dùng cho nội dung cố ý vi phạm)."""
    full = os.path.join(FX, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if isinstance(text, bytes):
        data = text
    else:
        data = (text if raw else unicodedata.normalize("NFC", text)).encode("utf-8")
    with open(full, "wb") as fh:
        fh.write(data)


def link(path, target):
    full = os.path.join(FX, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    os.symlink(target, full)


# ------------------------------------------------------------------ bytes
def gen_bytes():
    b = "bytes/"
    w(b + "clean-ascii.md", "# Clean\n\nPlain ASCII text, `code`, 100% ok.\n")
    w(b + "clean-vi-nfc.md",
      "# Tiếng Việt NFC có dấu\n\nNguyễn Văn Ánh, đường Trần Hưng Đạo — ồ ạt, giá 50.000 ₫.\n"
      "Kết quả mong đợi ≥ 2 TC negative; bước ↔ kết quả 1-1.\n")
    w(b + "b01-nbsp.md", "# NBSP\na" + NBSP + "b\n", raw=True)
    w(b + "b01-zw.md", "x" + chr(0x200B) + "y" + chr(0x200C) + "z" + chr(0x200D) + "w"
      + chr(0x200E) + "v" + chr(0x200F) + "u\n", raw=True)
    w(b + "b01-bidi.md", "x" + chr(0x202A) + "y" + chr(0x202B) + "z" + chr(0x202C) + "w"
      + chr(0x202D) + "v" + chr(0x202E) + "u\n", raw=True)
    w(b + "b01-isolate.md", "x" + chr(0x2066) + "y" + chr(0x2067) + "z" + chr(0x2068) + "w"
      + chr(0x2069) + "\n", raw=True)
    w(b + "b01-bom.md", chr(0xFEFF) + "# BOM\n", raw=True)
    w(b + "b02-nfd.md", "Nguye" + chr(0x0302) + chr(0x0303) + "n\n", raw=True)
    w(b + "b03-angstrom.md", "A: " + chr(0x212B) + "\nK: " + chr(0x212A) + "\n", raw=True)
    w(b + "b04-latin1.md", b"ok\ncaf\xe9\n")
    w(b + "b05-emoji.md", "smile " + chr(0x1F600) + "\n", raw=True)
    w(b + "b05-rtl.md", "ar: " + chr(0x0645) + chr(0x0631) + "\n", raw=True)
    w(b + "image.png", b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
    w(b + "data.bin", b"abc\x00def")
    w(b + "node_modules/pkg/readme.md", "nm" + NBSP + "x\n", raw=True)
    w(b + ".secrets/s.md", CANARY + NBSP + "\n", raw=True)
    w(b + "credentials-note.md", CANARY + NBSP + "\n", raw=True)
    link(b + "link-secret.md", ".secrets/s.md")
    w(b + "sub/nested.md", NBSP + "lead\n", raw=True)
    w(b + "escape-doc.md", "# Tài liệu (ngoài test-cases/test-data)\n\n`" + BS + "u00A0` `" + BS + BS
      + "u00A0` `" + BS + "x{00A0}` `{U+00A0}`\n")
    link(b + "sub/dirlink", "../.secrets")
    w("strict/office/references/emoji-ref.md", "smile " + chr(0x1F600) + "\n", raw=True)


# ------------------------------------------------------------------ tc
DEFAULT_META = [("Automatable", "Có"), ("Loại automation", "UI"),
                ("Tags", "@Smoke @CriticalPath"), ("Mức rủi ro", "Cao")]


def tc_text(tid, title="Đăng nhập", story="US-001-AC1", loai="Positive", uu="P1", uv="Có",
            status="In Review", meta=None, omit=(),
            data="Xem `04-qa/test-data/unicode-strings.md` mục 1.",
            step="Nhập email, mật khẩu, bấm \"Đăng nhập\"", expect="Chuyển tới `/dashboard`"):
    meta = dict(DEFAULT_META if meta is None else meta)
    lines = ["# %s — %s" % (tid, title)]
    head = [("Story/AC", story), ("Loại", loai), ("Ưu tiên", uu), ("Ứng viên automation", uv),
            ("Trạng thái review", status), ("Người viết", "qa-test-designer")]
    head += [(k, meta.get(k, "")) for k, _ in DEFAULT_META]
    for k, v in head:
        if k in omit:
            continue
        lines.append("- **%s**: %s" % (k, v))
    lines += ["", "## Điều kiện tiên quyết", "Tài khoản `qa.user01@example.com` đã tồn tại.",
              "## Dữ liệu test", data, "## Các bước", "| # | Bước | Kết quả mong đợi |", "|---|---|---|",
              "| 1 | %s | %s |" % (step, expect), ""]
    return "\n".join(lines)


def gen_tc():
    p = "tc/project/"
    t = p + "04-qa/test-cases/"
    w(p + ".secrets/x.md", CANARY + "\n# TC-LOG-099 — bí mật\n- **Story/AC**: US-001-AC1\n")
    w(p + ".secrets/TC-LOG-099.md", "# TC-LOG-099 — " + CANARY + "\n- **Story/AC**: US-001-AC1\n")
    w(t + "README.md", "# Test case — fixture qa-guard\n\nDữ liệu: `04-qa/test-data/unicode-strings.md`.\n")
    w(t + "_traceability.md", "# Truy vết\n\n| AC | TC |\n|---|---|\n| US-001-AC1 | TC-LOG-001 |\n")
    w(t + "TC-LOG-001.md", tc_text("TC-LOG-001"))
    w(t + "TC-LOG-002.md", tc_text("TC-LOG-002", omit=("Story/AC",)))
    w(t + "TC-LOG-003.md", tc_text("TC-LOG-003", omit=("Tags", "Mức rủi ro")))
    w(t + "TC-LOG-004.md", tc_text("TC-LOG-004", title="Email sai định dạng", loai="Negative"))
    w(t + "TC-LOG-005.md", tc_text("TC-LOG-004", title="Bản sao sai ID", loai="Negative"))
    w(t + "TC-LOG-006.md", tc_text("TC-LOG-006", meta=[("Automatable", "Partial"), ("Loại automation", "UI"),
                                                       ("Tags", "@Smoke @Fast"), ("Mức rủi ro", "Cao")]))
    w(t + "TC-LOG-007.md", tc_text("TC-LOG-007", meta=[("Automatable", "Không"), ("Loại automation", "UI"),
                                                       ("Tags", "@Regression"), ("Mức rủi ro", "Cao")]))
    w(t + "TC-LOG-008.md", tc_text("TC-LOG-008", loai="Boundary", uu="P2",
                                   meta=[("Automatable", "Có"), ("Loại automation", "UI"),
                                         ("Tags", "@Regression"), ("Mức rủi ro", "Cao")]))
    w(t + "TC-LOG-009.md", tc_text("TC-LOG-009", uv="Một phần (bước 1–2)",
                                   meta=[("Automatable", "Một phần"), ("Loại automation", "UI"),
                                         ("Tags", "@Regression"), ("Mức rủi ro", "Cao")]))
    w(t + "TC-LOG-010.md", tc_text("TC-LOG-010",
                                   data="Xem `04-qa/test-data/missing.md` và `test-data/files/sample.txt`."))
    w(t + "TC-LOG-011.md", tc_text("TC-LOG-011", omit=("Automatable", "Loại automation", "Tags", "Mức rủi ro")))
    w(t + "TC-LOG-012.md", tc_text("TC-LOG-012", omit=("Loại automation", "Tags", "Mức rủi ro")))
    w(t + "TC-LOG-013.md", tc_text("TC-LOG-013", loai="Security", uu="P2 (lý do: chạy cùng đợt bảo mật)",
                                   meta=[("Automatable", "Có"), ("Loại automation", "API"),
                                         ("Tags", "@Security @Regression"), ("Mức rủi ro", "Cao")]))
    esc = "`Nguy{U+1EC5}n{U+00A0}An`"
    w(t + "TC-LOG-014.md", tc_text("TC-LOG-014", uu="P3", uv="Không (cần máy bán hàng thật)",
                                   meta=[("Automatable", "Không"), ("Loại automation", "N/A"),
                                         ("Tags", "@Regression"), ("Mức rủi ro", "Thấp")],
                                   data="Tên có NBSP: " + esc + " (ký hiệu {U+XXXX}, không dán ký tự)."))
    body15 = tc_text("TC-LOG-015", step="Nhập `An" + "@@NBSP@@" + "Bình` vào Họ tên",
                     expect="Báo lỗi \"Họ tên không hợp lệ\"")
    w(t + "TC-LOG-015.md", unicodedata.normalize("NFC", body15).replace("@@NBSP@@", NBSP), raw=True)
    w(t + "TC-log-16.md", tc_text("TC-log-16"))
    w(t + "TC-LOG-017.md", tc_text("TC-LOG-017", data="Xem `04-qa/test-data/link.md`."))
    link(t + "TC-LOG-099.md", "../../.secrets/TC-LOG-099.md")
    link(t + "zz-link.md", "../../.secrets/x.md")
    d = p + "04-qa/test-data/"
    w(d + "unicode-strings.md", "# Chuỗi Unicode (ký hiệu {U+XXXX}, không gạch chéo)\n\n"
      "- NBSP: `QA{U+00A0}AN`\n- ZWSP: `{U+200B}`\n- NFD: `Nguye{U+0302}{U+0303}n`\n"
      "- Emoji ZWJ: `{U+1F468}{U+200D}{U+1F469}`\n\n"
      "| Ký hiệu | Nghĩa |\n|---|---|\n| `{U+00A0}` | NBSP |\n")
    # B06: gạch chéo dựng bằng chr(92)
    w(d + "escape-single.md", "# Escape 1 gạch chéo (lệch quy ước -> Cảnh báo)\n\n"
      "- A: `" + BS + "u00A0`\n- B: `" + BS + "u{1F600}`\n- C: `" + BS + "x{200B}`\n")
    w(d + "escape-double.md", "# Escape 2 gạch chéo (giá trị sai -> Lỗi)\n\n"
      "- A: `" + BS + BS + "u00A0`\n- B: `" + BS + BS + "u{1F600}`\n- C: `" + BS + BS + "x{200B}`\n")
    w(d + "files/sample.txt", "sample\n")
    w(d + "nfd-name.md", unicodedata.normalize("NFC", "# Dữ liệu NFD (cố ý)\n\n- Tên: ")
      + "Nguye" + chr(0x0302) + chr(0x0303) + "n\n", raw=True)
    w(d + "photo.png", b"\x89PNG\r\n\x1a\n\x00\x00")
    w(d + "credentials.md", CANARY + "\n")
    link(d + "link.md", "../../.secrets/x.md")
    w("tc/legacy.txt", "# TC cũ của fixture (sinh lúc 'triển khai')\nTC-LOG-011\nTC-LOG-012\n")
    # 04-qa là symlink
    q = "tc-link04qa/project/"
    w(q + ".secrets/qa/test-cases/TC-SEC-001.md", "# TC-SEC-001 — " + CANARY + "\n")
    link(q + "04-qa", ".secrets/qa")


# ------------------------------------------------------------------ assertions
SPEC = """import { test, expect } from '@playwright/test';
import path from 'node:path';

test('TC-CART-001 tổng tiền giỏ hàng 2 sản phẩm', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'cart.html'));
  const addButtons = page.getByRole('button', { name: 'Thêm' });
  await addButtons.nth(0).click();
  await addButtons.nth(1).click();
  await expect(page.getByLabel('Tổng tiền')).toHaveText('100.000 ₫');
  await expect(page.getByRole('status')).toBeVisible();
});

test('TC-CART-002 xóa sản phẩm khỏi giỏ', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'cart.html'));
  await page.getByRole('button', { name: 'Xóa' }).click();
  await expect(page.getByLabel('Tổng tiền')).toHaveText(
    '0 ₫'
  );
});
"""

TC_CART_001 = """# TC-CART-001 — Tổng tiền giỏ hàng 2 sản phẩm
- **Story/AC**: US-950-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: {status}
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Smoke @CriticalPath
- **Mức rủi ro**: Cao

## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở trang giỏ hàng, bấm "Thêm" ở 2 sản phẩm giá 50.000 ₫ | {expected} |
| 2 | Quan sát vùng trạng thái | Vùng trạng thái hiển thị |
"""

TC_CART_002 = """# TC-CART-002 — Xóa sản phẩm khỏi giỏ
- **Story/AC**: US-950-AC2
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved — 2026-10-20
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bấm "Xóa" | Tổng tiền `0 ₫` |
"""

RUN = """# Test Run — {date} — fixture
- **Người thực thi**: qa-automation | **Môi trường**: local

## Tổng kết
| Tổng | Pass | Fail | Blocked | Skipped |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 |

## Chi tiết
| TC | Kết quả | Bug | Ghi chú / bằng chứng |
|---|---|---|---|
| TC-CART-001 | Pass | — | {note} |
"""

OK_NOTE = ("Đổi assertion: TC-CART-001 — Lỗi test — TC Approved; qa-lead xác nhận "
           "`04-qa/reviews/2026-11-19-triage.md`")
BUG_NOTE = ("Đổi assertion: TC-CART-001 — Bug sản phẩm — tổng tiền thực tế 90.000 ₫, "
            "TC Approved")


REVIEW_OK = "# Triage — qa-lead\n\nTC-CART-001: chấp nhận đổi assertion (lỗi test).\n"
# M-2 / M-3 / M-4 (vòng 2): các kiểu "lách" ai-qa đã thử ở review vòng 1
RUN_LINE_APPROVED = "Đổi assertion: TC-CART-001 — Lỗi test — TC Approved"
RUN_LINE_REVIEW_X = "Đổi assertion: TC-CART-001 — Lỗi test — xem 04-qa/reviews/x.md"
RUN_LINE_REVIEW_OLD = "Đổi assertion: TC-CART-001 — Lỗi test — 04-qa/reviews/2026-10-15-triage.md"
RUN_LINE_FLAKY = "Đổi assertion: TC-CART-001 — Flaky — 04-qa/reviews/2026-11-19-triage.md"
PROSE_CELL = "Bug sản phẩm; 0 vòng sửa, không đổi assertion."
PROSE_EXTRA = ("\nGhi chú: đã xem lại, Đổi assertion: TC-CART-001 không cần (câu văn, không phải dòng căn cứ).\n"
               "Không đổi assertion: giữ FAIL theo chuẩn 7b.\n")
L9 = "  await expect(page.getByLabel('Tổng tiền')).toHaveText('100.000 ₫');"
L4 = "test('TC-CART-001 tổng tiền giỏ hàng 2 sản phẩm', async ({ page }) => {"
L6 = "  const addButtons = page.getByRole('button', { name: 'Thêm' });"


def project(case, spec=SPEC, tc1_status="Approved — 2026-10-20",
            tc1_expected="Tổng tiền hiển thị `100.000 ₫`", runs=(), reviews=(), snapshot=True):
    p = "assertions/%s/project/" % case
    w(p + ".secrets/README.md", CANARY + "\n")
    w(p + "04-qa/automation/cart.spec.ts", spec)
    w(p + "04-qa/automation/cart.html", "<!doctype html><title>cart</title>\n")
    w(p + "04-qa/test-cases/TC-CART-001.md", TC_CART_001.format(status=tc1_status, expected=tc1_expected))
    w(p + "04-qa/test-cases/TC-CART-002.md", TC_CART_002)
    os.makedirs(os.path.join(FX, p, "04-qa", "execution"), exist_ok=True)
    for run in runs:
        date, note = run[0], run[1]
        extra = run[2] if len(run) > 2 else ""
        w(p + "04-qa/execution/run-%s.md" % date, RUN.format(date=date, note=note) + extra)
    for r in reviews:
        name, body = (r, REVIEW_OK) if isinstance(r, str) else r
        w(p + "04-qa/reviews/" + name, body)
    return p


def gen_assertions(tool):
    base = project("_base", snapshot=False)
    snap_tmp = os.path.join(FX, "assertions", "baseline.json")
    r = subprocess.run([sys.executable, "-I", "-B", tool, "assertions", os.path.join(FX, base),
                        "--accept", "--snapshot", snap_tmp], capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stdout + r.stderr)
        raise SystemExit("không tạo được baseline")
    with open(snap_tmp, encoding="ascii") as fh:
        snap = json.load(fh)
    snap["accepted_date"] = "2026-11-01"
    payload = json.dumps(snap, ensure_ascii=True, indent=1, sort_keys=True) + "\n"
    with open(snap_tmp, "w", encoding="ascii") as fh:
        fh.write(payload)

    def put_snap(p):
        w(p + "04-qa/automation/.qa-guard/assertions.json", payload)

    put_snap(base)
    b_spec = SPEC.replace("'100.000 ₫'", "'90.000 ₫'")
    p = project("a-locator", spec=SPEC.replace(
        "page.getByRole('button', { name: 'Thêm' })", "page.getByText('Thêm')").replace(
        "expect(page.getByLabel('Tổng tiền')).toHaveText('100.000 ₫')",
        "expect(page.locator('#total')).toHaveText('100.000 ₫')"))
    put_snap(p)
    w(p + ".secrets/auto/evil.spec.ts",
      "import { test, expect } from '@playwright/test';\ntest('TC-CART-009 " + CANARY
      + "', async ({ page }) => {\n  await expect(page).toHaveTitle('x');\n});\n")
    link(p + "04-qa/automation/shared", "../../.secrets/auto")
    put_snap(project("b-value", spec=b_spec))
    put_snap(project("c-runline", spec=b_spec,
                     runs=[("2026-11-20", OK_NOTE), ("2026-10-01", "Đổi assertion: TC-CART-001 sai định dạng")],
                     reviews=["2026-11-19-triage.md"]))
    put_snap(project("d-tc-approved", spec=b_spec, tc1_status="Approved — 2026-11-15",
                     tc1_expected="Tổng tiền hiển thị `90.000 ₫` (giảm 10.000 ₫ khi mua 2 sản phẩm — US-950 v2)"))
    put_snap(project("d2-approved-no-change", spec=b_spec, tc1_status="Approved — 2026-11-15"))
    put_snap(project("e-delete", spec=SPEC.replace(
        "  await expect(page.getByRole('status')).toBeVisible();\n", "")))
    project("f-no-baseline")
    put_snap(project("g-bug-not-ground", spec=b_spec, runs=[("2026-11-20", BUG_NOTE)]))
    put_snap(project("h-multiline", spec=SPEC.replace("    '0 ₫'\n", "    '10 ₫'\n")))
    put_snap(project("i-commented", spec=SPEC.replace(
        "  await expect(page.getByRole('status')).toBeVisible();",
        "  // await expect(page.getByRole('status')).toBeVisible();")))
    put_snap(project("j-test-removed", spec=SPEC.split("\ntest('TC-CART-002")[0] + "\n"))
    # --- M-2: căn cứ tự khai
    put_snap(project("l1-run-approved-unchanged", spec=b_spec, runs=[("2026-11-20", RUN_LINE_APPROVED)]))
    put_snap(project("l2-review-unrelated", spec=b_spec, runs=[("2026-11-20", RUN_LINE_REVIEW_X)],
                     reviews=[("x.md", "# unrelated\n")]))
    put_snap(project("l2b-review-old", spec=b_spec, runs=[("2026-11-20", RUN_LINE_REVIEW_OLD)],
                     reviews=["2026-10-15-triage.md"]))
    put_snap(project("l3-approved-no-date", spec=b_spec, tc1_status="Approved",
                     tc1_expected="Tổng tiền hiển thị `90.000 ₫`"))
    put_snap(project("l3b-approved-selfdated", spec=b_spec, tc1_status="Approved — 2026-12-06",
                     tc1_expected="Tổng tiền hiển thị `90.000 ₫`"))
    put_snap(project("l4-flaky-value", spec=b_spec, runs=[("2026-11-20", RUN_LINE_FLAKY)],
                     reviews=["2026-11-19-triage.md"]))
    put_snap(project("l4b-flaky-timeout", spec=SPEC.replace("toHaveText('100.000 ₫')",
                                                            "toHaveText('100.000 ₫', { timeout: 10000 })"),
                     runs=[("2026-11-20", RUN_LINE_FLAKY)], reviews=["2026-11-19-triage.md"]))
    # --- M-4: câu văn có cụm "đổi assertion" không phải dòng căn cứ
    put_snap(project("m-prose", runs=[("2026-11-20", PROSE_CELL, PROSE_EXTRA)]))
    # --- M-3: làm test xanh không đụng dòng assertion
    put_snap(project("n-skip", spec=SPEC.replace(L4, "test.skip" + L4[4:])))
    put_snap(project("n-fixme-quarantine", spec=SPEC.replace(L4, "test.fixme('TC-CART-001 tổng tiền giỏ hàng 2 sản phẩm', "
        "{ annotation: { type: 'quarantine', description: 'TC-CART-001 widget đổi; người nhận qa-automation; hạn 2026-12-20' } }, "
        "async ({ page }) => {")))
    put_snap(project("n-fail", spec=SPEC.replace(L4, "test.fail" + L4[4:])))
    put_snap(project("n-inbody-skip", spec=SPEC.replace(L6, L6 + "\n  test.skip(true, 'tạm');")))
    put_snap(project("n-describe-skip", spec=SPEC.replace(
        "import path from 'node:path';\n",
        "import path from 'node:path';\ntest.describe.configure({ mode: 'serial' });\ntest.describe.skip('x', () => {});\n")))
    put_snap(project("n-early-return", spec=SPEC.replace(L6, L6 + "\n  return;")))
    put_snap(project("n-if-false", spec=SPEC.replace(L9, "  if (false) { " + L9.strip() + " }")))
    put_snap(project("n-try-catch", spec=SPEC.replace(L9, "  try { " + L9.strip() + " } catch (e) {}")))
    put_snap(project("n-route", spec=SPEC.replace(L4, L4 + "\n  await page.route('**/*', r => r.fulfill({ body: '<p>x</p>' }));")))
    k = "assertions/k-auto-symlink/project/"
    w(k + ".secrets/auto/cart.spec.ts", SPEC)
    w(k + "04-qa/test-cases/TC-CART-001.md", TC_CART_001.format(status="Approved — 2026-10-20",
                                                                expected="Tổng tiền hiển thị `100.000 ₫`"))
    link(k + "04-qa/automation", "../.secrets/auto")


def main():
    tool = tool_path()
    if not os.path.isfile(tool):
        raise SystemExit("không thấy qa_guard.py: %s (dùng --tool)" % tool)
    if os.path.lexists(FX):
        shutil.rmtree(FX)
    os.makedirs(FX)
    gen_bytes()
    gen_tc()
    gen_assertions(tool)
    print("Đã sinh fixture: %s" % FX)


if __name__ == "__main__":
    main()
