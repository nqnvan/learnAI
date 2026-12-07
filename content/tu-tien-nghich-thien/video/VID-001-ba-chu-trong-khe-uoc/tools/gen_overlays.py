#!/usr/bin/env python3
"""Làm các lớp chữ và tài sản vẽ tay (không dùng AI) cho VID-001 bằng Pillow.

- assets/overlays/text/O01..O17 (PNG 1920x1080 trong suốt)
- assets/fixed/L01-lines.png (32 hàng nét bút lông trừu tượng, KHÔNG phải chữ; hàng 17 ở y≈1224, 3 khối cuối mực mới)
- assets/fixed/A01-wall.png = A01-plate (AI, upscale 3840x2160) + L01
- assets/overlays/C11-S04.png, C11-S05.png (giấy che hàng 17 + chữ thật, ba chữ cuối đỏ son phát sáng)
- assets/overlays/C04-S04.png (chữ bản phủ thành, đặt trên ảnh C04-S04)
Font: font hệ thống macOS có dấu tiếng Việt (Times New Roman cho chữ serif, Arial cho nhãn).
"""
import random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "assets"
FS = "/System/Library/Fonts/Supplemental/"
SERIF_B = FS + "Times New Roman Bold.ttf"
SERIF = FS + "Times New Roman.ttf"
SANS_B = FS + "Arial Bold.ttf"
SANS = FS + "Arial.ttf"
BEIGE = (236, 224, 196, 255)
WHITE = (246, 242, 232, 255)
RED = (196, 48, 36, 255)
BOX = (12, 10, 8, 165)
PAPER = (226, 210, 172, 225)


def font(p, s):
    return ImageFont.truetype(p, s)


def canvas(w=1920, h=1080):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def text_size(d, t, f):
    b = d.textbbox((0, 0), t, font=f)
    return b[2] - b[0], b[3] - b[1]


def shadow_text(img, xy, t, f, fill, glow=None, anchor="la"):
    lay = canvas(*img.size); d = ImageDraw.Draw(lay)
    d.text((xy[0] + 3, xy[1] + 3), t, font=f, fill=(0, 0, 0, 200), anchor=anchor)
    lay = lay.filter(ImageFilter.GaussianBlur(4))
    if glow:
        g = canvas(*img.size); ImageDraw.Draw(g).text(xy, t, font=f, fill=glow, anchor=anchor)
        lay.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    img.alpha_composite(lay)
    ImageDraw.Draw(img).text(xy, t, font=f, fill=fill, anchor=anchor)


def name_card(name, sub, out):
    img = canvas(); d = ImageDraw.Draw(img)
    fn, fs = font(SERIF_B, 54), font(SANS, 30)
    w = max(text_size(d, name, fn)[0], text_size(d, sub, fs)[0]) + 80
    x, y = 96, 150
    d.rounded_rectangle([x, y, x + w, y + 140], 10, fill=BOX)
    d.rectangle([x, y, x + 8, y + 140], fill=RED)
    d.text((x + 40, y + 22), name, font=fn, fill=WHITE)
    d.text((x + 40, y + 88), sub, font=fs, fill=BEIGE)
    img.save(out)


def boxed_lines(lines, out, title=None, width=1400, top=110, size=40):
    img = canvas(); d = ImageDraw.Draw(img)
    f, ft = font(SANS, size), font(SERIF_B, size + 6)
    wrapped = []
    for ln in lines:
        words, cur = ln.split(" "), ""
        for wd in words:
            t = (cur + " " + wd).strip()
            if text_size(d, t, f)[0] > width - 120:
                wrapped.append(cur); cur = wd
            else:
                cur = t
        wrapped.append(cur)
    lh = int(size * 1.45)
    h = 80 + len(wrapped) * lh + (lh + 20 if title else 0)
    x = (1920 - width) // 2
    d.rounded_rectangle([x, top, x + width, top + h], 14, fill=BOX)
    d.rounded_rectangle([x + 10, top + 10, x + width - 10, top + h - 10], 10, outline=(196, 48, 36, 180), width=2)
    y = top + 40
    if title:
        d.text((960, y), title, font=ft, fill=RED, anchor="ma"); y += lh + 20
    for ln in wrapped:
        d.text((x + 60, y), ln, font=f, fill=WHITE); y += lh
    img.save(out)


def quote(t, out, size=64, y=330):
    img = canvas(); shadow_text(img, (960, y), t, font(SERIF_B, size), BEIGE, anchor="mm"); img.save(out)


def big_word(t, x, out, size=230):
    img = canvas(); shadow_text(img, (x, 190), t, font(SERIF_B, size), RED, glow=(255, 90, 60, 255), anchor="mm"); img.save(out)


def text_overlays():
    o = A / "overlays" / "text"; o.mkdir(parents=True, exist_ok=True)
    img = canvas(); shadow_text(img, (960, 430), "BA CHỮ", font(SERIF_B, 200), RED, glow=(255, 90, 60, 200), anchor="mm"); img.save(o / "O01-ba-chu.png")
    name_card("Mạc Tư", "Dẫn Khí tầng 6", o / "O02-the-ten-mac-tu.png")
    img = canvas(); d = ImageDraw.Draw(img); f = font(SANS_B, 30)
    t = "Dẫn Khí  →  Trúc Mạch  →  Ngưng Đan  →  Khai Phủ  →  Hóa Thần"
    tw = text_size(d, t, f)[0]
    d.rounded_rectangle([960 - tw // 2 - 40, 36, 960 + tw // 2 + 40, 96], 30, fill=BOX)
    d.text((960, 66), t, font=f, fill=BEIGE, anchor="mm"); img.save(o / "O03-dai-canh-gioi.png")
    name_card("Phùng Cửu", "Quản sự Khuất gia — Trúc Mạch sơ kỳ", o / "O04-the-ten-phung-cuu.png")
    boxed_lines(["Ruộng tổ chỉ đổi chủ khi chủ cũ TỰ MIỆNG LẬP THỆ tại Lập Thệ Đường nơi đất nằm.",
                 "Chủ cũ chết trước  →  đất chết."], o / "O05-luat-rieng.png", title="LUẬT RIÊNG CỦA TRUYỆN")
    quote("“Lời thề trói người theo CHỮ, không theo Ý.”", o / "O06-theo-chu.png")
    boxed_lines(["Thề dối  →  chuông kêu ngay", "Việc hại xảy ra  →  chuông kêu, đường chủ tới",
                 "Dẫn Khí: thổ huyết", "Trúc Mạch trở lên: mạch đạo nứt"], o / "O07-bang-phan-phe.png",
                title="CHUÔNG THỆ — PHẢN PHỆ", width=1100)
    img = canvas(); d = ImageDraw.Draw(img); f = font(SANS_B, 34); t = "Lệ chung phủ Tùng Lĩnh — dòng 17"
    tw = text_size(d, t, f)[0]; d.rounded_rectangle([96, 120, 96 + tw + 60, 190], 8, fill=BOX)
    d.text((126, 155), t, font=f, fill=BEIGE, anchor="lm"); img.save(o / "O08-nhan-phu-thanh.png")
    boxed_lines(["Đỡ trọn 1 đòn Trúc Mạch", "Giá: 30 linh thạch"], o / "O09-dong-thuan-phu.png",
                title="ĐỒNG THUẪN PHÙ", width=760, top=140)
    quote("“Ấn tổ giữ đất. Không giữ lúa.”", o / "O10-an-to-giu-dat.png")
    name_card("Đường chủ Úc", "Lập Thệ Đường — Ngưng Đan", o / "O11-the-ten-uc.png")
    name_card("Khuất Hoành", "Thiếu chủ Khuất gia — Trúc Mạch đỉnh", o / "O12-the-ten-khuat-hoanh.png")
    img = canvas(); d = ImageDraw.Draw(img); f = font(SANS_B, 28); t = "Thề dối → chuông kêu ngay"
    tw = text_size(d, t, f)[0]; d.rounded_rectangle([1920 - tw - 140, 60, 1880, 120], 8, fill=BOX)
    d.text((1920 - tw - 110, 90), t, font=f, fill=BEIGE, anchor="lm"); img.save(o / "O13-the-doi-chuong-keu.png")
    big_word("NGẦM", 470, o / "O14-ngam.png"); big_word("CHO", 960, o / "O15-cho.png"); big_word("PHÉP", 1450, o / "O16-phep.png")
    img = canvas(); shadow_text(img, (960, 470), "Bạn nhận ra ba chữ ấy từ phút thứ mấy?", font(SERIF_B, 66), WHITE, anchor="mm")
    shadow_text(img, (960, 560), "Để lại mốc thời gian ở bình luận.", font(SERIF, 46), BEIGE, anchor="mm")
    shadow_text(img, (960, 990), "Hình ảnh và giọng đọc tạo bằng AI.", font(SANS, 28), BEIGE, anchor="mm")
    img.save(o / "O17-cta.png")


# ---- bức Lệ chung ----
W4, H4 = 3840, 2160
ROW0, STEP, ROWS = 520, 44, 32
X0, X1 = 860, 3000


def stroke(d, x, y, length, rnd, col, thick):
    """một khối nét bút lông trừu tượng: chuỗi nét ngắn ngang/dọc/chấm — không phải chữ."""
    cx = x
    while cx < x + length:
        k = rnd.random()
        if k < 0.45:
            w = rnd.randint(8, 22); d.line([(cx, y + rnd.randint(-6, 6)), (cx + w, y + rnd.randint(-6, 6))], fill=col, width=thick)
        elif k < 0.8:
            d.line([(cx, y - rnd.randint(8, 14)), (cx + rnd.randint(-4, 4), y + rnd.randint(8, 14))], fill=col, width=thick)
        else:
            r = rnd.randint(2, 4); d.ellipse([cx - r, y - r, cx + r, y + r], fill=col)
        cx += rnd.randint(9, 16)


def lines_layer():
    rnd = random.Random(17)
    img = canvas(W4, H4); d = ImageDraw.Draw(img)
    for i in range(ROWS):
        y = ROW0 + i * STEP
        x = X0 + (60 if i == 0 else 0)
        end = X1 - rnd.randint(0, 500) if i not in (16,) else 2290
        while x < end:
            ln = rnd.randint(40, 130)
            stroke(d, x, y, min(ln, end - x), rnd, (52, 46, 40, 215), 4)
            x += ln + rnd.randint(18, 34)
        if i == 16:  # hàng 17: ba khối mực mới, đậm bóng
            for bx in (2310, 2540, 2770):
                stroke(d, bx, y, 200, rnd, (8, 6, 6, 255), 6)
    img = img.filter(ImageFilter.GaussianBlur(0.8))
    img.save(A / "fixed" / "L01-lines.png")
    return img


def make_plate():
    """Tấm nền bức Lệ chung tự vẽ (không dùng AI): tường vữa, khung gỗ tối, giấy ố vàng trống, ấn châu đỏ góc trên phải."""
    rnd = random.Random(3)
    base = Image.new("RGB", (W4, H4), (92, 88, 80))
    noise = Image.effect_noise((W4, H4), 28).convert("RGB")
    base = Image.blend(base, noise, 0.22)
    d = ImageDraw.Draw(base)
    for _ in range(260):  # vết vữa
        x, y, r = rnd.randint(0, W4), rnd.randint(0, H4), rnd.randint(30, 160)
        v = rnd.randint(-14, 14); c = (92 + v, 88 + v, 80 + v)
        d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=c)
    base = base.filter(ImageFilter.GaussianBlur(14))
    px0, py0, px1, py1 = 700, 110, 3140, 2000
    d = ImageDraw.Draw(base)
    d.rectangle([px0 - 52, py0 - 52, px1 + 52, py1 + 52], fill=(34, 24, 18))        # khung gỗ
    d.rectangle([px0 - 40, py0 - 40, px1 + 40, py1 + 40], outline=(66, 48, 34), width=6)
    paper = Image.new("RGB", (px1 - px0, py1 - py0), (214, 192, 140))
    pn = Image.effect_noise(paper.size, 18).convert("RGB")
    paper = Image.blend(paper, pn, 0.12)
    pd = ImageDraw.Draw(paper)
    for _ in range(90):  # vết ố
        x, y, r = rnd.randint(0, paper.width), rnd.randint(0, paper.height), rnd.randint(40, 190)
        v = rnd.randint(-20, 6); pd.ellipse([x - r, y - r, x + r, y + r], fill=(214 + v, 190 + v, 136 + v))
    paper = paper.filter(ImageFilter.GaussianBlur(10))
    vig = Image.new("L", paper.size, 0)
    ImageDraw.Draw(vig).rectangle([60, 60, paper.width - 60, paper.height - 60], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(70))
    dark = Image.new("RGB", paper.size, (120, 92, 56))
    paper = Image.composite(paper, dark, vig)
    base.paste(paper, (px0, py0))
    d = ImageDraw.Draw(base)
    sx0, sy0, sx1, sy1 = 2720, 190, 2960, 430    # ấn châu (hoa văn hình học, không chữ)
    d.rectangle([sx0, sy0, sx1, sy1], fill=(176, 36, 28))
    for k in range(3):
        o = 26 + k * 34
        d.rectangle([sx0 + o, sy0 + o, sx1 - o, sy1 - o], outline=(226, 190, 170), width=7)
    d.line([(sx0 + 120, sy0 + 26), (sx0 + 120, sy1 - 26)], fill=(226, 190, 170), width=7)
    d.line([(sx0 + 26, sy0 + 120), (sx1 - 26, sy0 + 120)], fill=(226, 190, 170), width=7)
    base.filter(ImageFilter.GaussianBlur(0.9)).save(A / "fixed" / "A01-plate.png")


def wall():
    plate = A / "fixed" / "A01-plate.png"
    if not plate.exists():
        make_plate()
    lines = lines_layer()
    if not plate.exists():
        print("chưa có A01-plate.png → chỉ tạo L01"); return
    base = Image.open(plate).convert("RGBA").resize((W4, H4), Image.LANCZOS)
    base.alpha_composite(lines)
    base.convert("RGB").save(A / "fixed" / "A01-wall.png")


def row17_patch(text_main, text_red, out, size=(W4, H4), y=ROW0 + 16 * STEP, x=X0, fsize=40, full_row=True):
    img = canvas(*size); d = ImageDraw.Draw(img)
    f = font(SERIF_B, fsize)
    if full_row:   # bản dựng cho bức Lệ chung: giấy đục che cả hàng 17, ba chữ đỏ nằm đúng chỗ ba khối mực mới (x≈2300–3000)
        d.rectangle([X0 - 30, y - 56, 3040, y + 56], fill=(222, 202, 158, 255))
        d.text((X0, y), text_main, font=f, fill=(30, 24, 20, 255), anchor="lm")
        rw = text_size(d, text_red, f)[0]
        rx = 3000 - rw
        g = canvas(*size); ImageDraw.Draw(g).text((rx, y), text_red, font=f, fill=(255, 80, 50, 255), anchor="lm")
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(12)))
        ImageDraw.Draw(img).text((rx, y), text_red, font=f, fill=RED, anchor="lm")
    else:          # dải chữ ngắn trên ảnh cảnh (C04-S04)
        tw = text_size(d, text_main, f)[0]
        d.rectangle([x - 20, y - 30, x + tw + 30, y + 30], fill=PAPER)
        d.text((x, y), text_main, font=f, fill=(30, 24, 20, 255), anchor="lm")
    img.save(out)


def scene_overlays():
    o = A / "overlays"; o.mkdir(parents=True, exist_ok=True)
    row17_patch("Hại: gồm tự tay, sai khiến,", "NGẦM CHO PHÉP.", o / "C11-S04.png", fsize=80)
    (o / "C11-S05.png").write_bytes((o / "C11-S04.png").read_bytes())
    src = A / "img" / "C04-S04.png"
    if src.exists():
        w, h = Image.open(src).size
        img = canvas(w, h); d = ImageDraw.Draw(img)
        px0, py0, px1, py1 = int(w * .22), int(h * .10), int(w * .78), int(h * .80)
        sh = canvas(w, h); ImageDraw.Draw(sh).rectangle([px0 + 14, py0 + 18, px1 + 14, py1 + 18], fill=(0, 0, 0, 150))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
        d = ImageDraw.Draw(img)
        d.rectangle([px0, py0, px1, py1], fill=(222, 204, 160, 255), outline=(120, 92, 56, 255), width=4)
        rnd = random.Random(5)
        n = 12; step = (py1 - py0 - 100) // n
        f = font(SERIF_B, int(step * 0.62))
        for i in range(n):
            y = py0 + 60 + i * step
            if i == 8:
                d.rectangle([px0 + 24, y - step // 2 + 4, px1 - 24, y + step // 2 - 4], fill=(234, 218, 176, 255))
                d.text((px0 + 50, y), "Hại: gồm tự tay, sai khiến.", font=f, fill=(30, 24, 20, 255), anchor="lm")
            else:
                x = px0 + 50
                while x < px1 - 60 - rnd.randint(0, 120):
                    ln = rnd.randint(30, 90); stroke(d, x, y, min(ln, px1 - 60 - x), rnd, (60, 52, 44, 210), 3); x += ln + rnd.randint(14, 26)
        img.save(o / "C04-S04.png")
    else:
        print("chưa có img/C04-S04.png → bỏ qua overlay C04-S04")

if __name__ == "__main__":
    text_overlays(); wall(); scene_overlays(); print("xong overlays")
    sys.exit(0)
