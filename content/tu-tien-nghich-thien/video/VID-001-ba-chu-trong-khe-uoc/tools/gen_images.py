#!/usr/bin/env python3
"""Tạo ảnh shot + tài sản cố định cho VID-001 bằng Animagine XL 4.0 chạy local (Apple Silicon / MPS).

Đọc prompt trung lập từ prompts/prompts-full.md (khối ```text đầu tiên dưới mỗi tiêu đề "### <ID> → `assets/...`").
Chạy bằng: tools/media/.venv-img/bin/python tools/gen_images.py [--only C01-S02,C10-S01] [--force] [--steps 28]
Ảnh đã có thì bỏ qua (trừ khi --force). Ghi log seed/prompt vào assets/img/_gen-log.tsv.
"""
import argparse, re, sys, time, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS = ROOT / "prompts" / "prompts-full.md"
MODEL = "cagliostrolab/animagine-xl-4.0"
MODEL_FILE = "animagine-xl-4.0-opt.safetensors"
W, H = 1344, 768  # bucket 16:9 của SDXL

STYLE_PREFIX_RE = re.compile(r"^2D anime donghua illustration fused with Chinese ink-wash painting.*?modern widescreen composition,\s*", re.S)
COMIC_PREFIX_RE = re.compile(r"^lighthearted hand-drawn ink comic illustration.*?simple composition,\s*", re.S)
TAIL_RE = re.compile(r",?\s*no text, no letters, 16:9\s*$")

STYLE = ("anime illustration, chinese ink wash painting background, donghua, xianxia, ancient china, "
         "muted desaturated colors, ink black, beige rice paper texture, celadon, aged bronze, cinematic lighting, "
         "masterpiece, high score, great score, absurdres")
STYLE_COMIC = "lighthearted ink comic illustration, sepia rice paper, pastel watercolor, playful, masterpiece, high score"
NEG = ("lowres, bad anatomy, bad hands, text, letters, words, calligraphy, chinese characters, kanji, signature, watermark, logo, "
       "blood, gore, wound, extra digits, fewer digits, extra fingers, malformed hands, extra limbs, deformed face, "
       "photorealistic, 3d, cgi, chibi, neon, modern clothing, nsfw, cropped, jpeg artifacts, worst quality, low quality, "
       "bad quality, low score, bad score, average score, signature, speech bubble, "
       "seal, stamp, handwriting, scribbles, writing, calligraphy scroll, crown, tiara, gothic architecture, modern pen, fountain pen, cap, hat with visor")
NEG_MALE = ", 1girl, breasts, high heels, female focus, feminine"


def parse_prompts():
    text = PROMPTS.read_text(encoding="utf-8")
    items = []
    for m in re.finditer(r"^### (\S+) → `assets/([^`]+)`\n(.*?)(?=^### |\Z)", text, re.S | re.M):
        aid, rel, body = m.group(1), m.group(2), m.group(3)
        if aid.startswith("SHEET") or aid in ("L01", "A01W"):
            continue
        b = re.search(r"```text\n(.*?)\n```", body, re.S)
        if not b:
            continue
        raw = b.group(1).strip()
        comic = raw.startswith("lighthearted")
        core = COMIC_PREFIX_RE.sub("", STYLE_PREFIX_RE.sub("", raw))
        core = TAIL_RE.sub("", core).strip().rstrip(",")
        core = core.replace("silver hair crown", "small silver hair clasp").replace("hair crown", "hair clasp")
        male = re.search(r"\b(young man|man of|steward|official|elderly man|his |he )", core) and not re.search(r"\b(girl|woman|mother|daughter)\b", core)
        pre = "1boy, male focus, " if male else ""
        prompt = f"{pre}{core}, {STYLE_COMIC if comic else STYLE}"
        prompt = prompt + ", no text, no seal"
        items.append((aid, ROOT / "assets" / rel, prompt))
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--steps", type=int, default=28)
    ap.add_argument("--cfg", type=float, default=5.0)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--seed-offset", type=int, default=0)
    ap.add_argument("--override", default="", help="ID=prompt: thay prompt của một mục (dùng khi prompt gốc làm model hiểu sai)")
    a = ap.parse_args()

    items = parse_prompts()
    if a.only:
        want = set(a.only.split(","))
        items = [i for i in items if i[0] in want]
    if a.override:
        oid, _, op = a.override.partition("=")
        items = [(i[0], i[1], op + ", " + STYLE) if i[0] == oid else i for i in items]
    todo = [i for i in items if a.force or not i[1].exists()]
    print(f"{len(items)} mục, cần tạo {len(todo)}", flush=True)
    if a.list:
        for aid, out, p in todo:
            print(aid, out.relative_to(ROOT), "|", p[:140])
        return
    if not todo:
        return

    import torch
    from diffusers import StableDiffusionXLPipeline
    from huggingface_hub import hf_hub_download

    ckpt = hf_hub_download(MODEL, MODEL_FILE)
    pipe = StableDiffusionXLPipeline.from_single_file(ckpt, torch_dtype=torch.float16, use_safetensors=True)
    pipe.to("mps")
    pipe.enable_attention_slicing()
    pipe.vae.to(torch.float32)  # tránh ảnh đen do tràn fp16 ở VAE SDXL
    pipe.vae.config.force_upcast = True

    def ids_of(tok, text):
        return tok(text, add_special_tokens=False).input_ids

    @torch.no_grad()
    def encode(text, n_chunks):
        """Mã hóa prompt dài: chia 75 token/khúc cho cả 2 text encoder, nối theo chiều chuỗi."""
        per_enc, pooled = [], None
        for tok, enc in ((pipe.tokenizer, pipe.text_encoder), (pipe.tokenizer_2, pipe.text_encoder_2)):
            ids = ids_of(tok, text)
            pad = tok.pad_token_id if tok.pad_token_id is not None else tok.eos_token_id
            hs = []
            for c in range(n_chunks):
                part = ids[c * 75:(c + 1) * 75]
                seq = [tok.bos_token_id] + part + [tok.eos_token_id]
                seq += [pad] * (77 - len(seq))
                out = enc(torch.tensor([seq], device="mps"), output_hidden_states=True)
                hs.append(out.hidden_states[-2])
                if enc is pipe.text_encoder_2 and c == 0:
                    pooled = out[0]
            per_enc.append(torch.cat(hs, dim=1))
        return torch.cat(per_enc, dim=-1).to(torch.float16), pooled.to(torch.float16)

    log = ROOT / "assets" / "img" / "_gen-log.tsv"
    for n, (aid, out, prompt) in enumerate(todo, 1):
        t0 = time.time()
        seed = (int(hashlib.md5(aid.encode()).hexdigest()[:8], 16) + a.seed_offset) % (2**32)
        neg = NEG + (NEG_MALE if prompt.startswith("1boy") else "")
        n = max(1, -(-max(len(ids_of(pipe.tokenizer_2, prompt)), len(ids_of(pipe.tokenizer_2, neg))) // 75))
        cond, pooled = encode(prompt, n)
        ncond, npooled = encode(neg, n)
        g = torch.Generator("cpu").manual_seed(seed)
        img = pipe(prompt_embeds=cond, pooled_prompt_embeds=pooled, negative_prompt_embeds=ncond,
                   negative_pooled_prompt_embeds=npooled, width=W, height=H, num_inference_steps=a.steps,
                   guidance_scale=a.cfg, generator=g).images[0]
        out.parent.mkdir(parents=True, exist_ok=True)
        img = img.resize((W * 2, H * 2), resample=3)  # Lanczos-ish (BICUBIC=3) lên 2688x1536
        img.save(out)
        with log.open("a", encoding="utf-8") as f:
            f.write(f"{aid}\t{seed}\t{a.steps}\t{a.cfg}\t{prompt}\n")
        print(f"[{n}/{len(todo)}] {aid} xong ({time.time()-t0:.0f}s)", flush=True)


if __name__ == "__main__":
    sys.exit(main())
