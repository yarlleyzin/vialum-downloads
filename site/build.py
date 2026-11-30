"""Builds the Vialum website into ../docs (GitHub Pages: branch main, folder /docs).

usage: python site/build.py <path-to-privacy-masked-screens> <path-to-brand-assets> [version]
Generates docs/index.html (English), docs/pt-br/index.html (Portuguese), optimized WebP images,
favicons and Open Graph images. No external fonts, frameworks or trackers.
"""
import json, os, re, shutil, sys, datetime, pathlib
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent / "docs"
SCREENS = pathlib.Path(sys.argv[1]); BRAND = pathlib.Path(sys.argv[2])
VERSION = sys.argv[3] if len(sys.argv) > 3 else "0.1.0"
SITE = "https://yarlleyzin.github.io/vialum-downloads/"
BUILD = datetime.datetime.now().strftime("%Y%m%d%H%M")
IMG = OUT / "assets" / "img"

def webp(src, dst, width=None, crop=None, q=82):
    im = Image.open(src).convert("RGB")
    if crop: im = im.crop(crop)
    if width and im.width != width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(dst, "WEBP", quality=q, method=6)
    return im.size

def images():
    IMG.mkdir(parents=True, exist_ok=True)
    sizes = {}
    for lc in ("en", "pt"):
        s = lambda n: SCREENS / f"{lc}-{n}.png"
        for w in (1550, 960): webp(s("optimizations"), IMG / f"{lc}-optimizations-{w}.webp", w)
        sizes[f"{lc}-simulate"] = webp(s("simulate"), IMG / f"{lc}-simulate-crop.webp", 900, (300, 160, 1250, 840))
        sizes[f"{lc}-details"] = webp(s("details"), IMG / f"{lc}-details-crop.webp", 1100, (340, 625, 1500, 915))
        sizes[f"{lc}-maintenance"] = webp(s("maintenance"), IMG / f"{lc}-maintenance-crop.webp", 1100, (340, 330, 1500, 880))
        sizes[f"{lc}-restore"] = webp(s("restore-point"), IMG / f"{lc}-restore-point-crop.webp", 1000, (300, 105, 1250, 895))
    logo = Image.open(BRAND / "logo-512.png").convert("RGBA")
    for px, name in ((64, "logo-64.png"), (256, "logo-256.png"), (32, "favicon-32.png")):
        logo.resize((px, px), Image.LANCZOS).save(IMG / name, optimize=True)
    tile = Image.new("RGBA", (180, 180), (14, 21, 20, 255))
    tile.alpha_composite(logo.resize((140, 140), Image.LANCZOS), (20, 20))
    tile.convert("RGB").save(IMG / "apple-touch-icon.png", optimize=True)
    shutil.copy(BRAND / "logo.svg", IMG / "favicon.svg")
    return sizes

# ---------- Open Graph images (same composition as the README cover) ----------
LIME, MINT, DEEP, INK, MIST = (198, 243, 91), (88, 214, 168), (11, 26, 29), (14, 21, 20), (238, 245, 242)
F = r"C:\Windows\Fonts"
def font(n, s): return ImageFont.truetype(os.path.join(F, n), s)
def glow(size, c, r, col, a):
    l = Image.new("RGBA", size, (0, 0, 0, 0)); ImageDraw.Draw(l).ellipse((c[0]-r, c[1]-r, c[0]+r, c[1]+r), fill=col + (a,))
    return l.filter(ImageFilter.GaussianBlur(r * 0.55))
def og(lc, line1, line2, sub):
    w, h = 1280, 640
    bg = Image.new("RGBA", (w, h), INK + (255,))
    bg = Image.alpha_composite(bg, glow((w, h), (int(w*.85), int(h*.1)), int(h*.62), LIME, 64))
    bg = Image.alpha_composite(bg, glow((w, h), (int(w*.05), int(h*.98)), int(h*.58), MINT, 54))
    d = ImageDraw.Draw(bg)
    logo = Image.open(BRAND / "logo-512.png").convert("RGBA").resize((76, 76), Image.LANCZOS)
    bg.alpha_composite(logo, (64, 150)); d.text((156, 188), "Vialum", font=font("segoeuib.ttf", 66), fill=MIST, anchor="lm")
    d.text((64, 268), line1, font=font("seguisb.ttf", 40), fill=MIST); d.text((64, 318), line2, font=font("seguisb.ttf", 40), fill=LIME)
    d.text((64, 392), sub, font=font("segoeui.ttf", 22), fill=(200, 214, 208))
    shot = Image.open(SCREENS / f"{lc}-optimizations.png").convert("RGBA").resize((620, 400), Image.LANCZOS)
    mask = Image.new("L", shot.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, 619, 399), 16, fill=255); shot.putalpha(mask)
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((640, 132, 1260, 532), 16, fill=(0, 0, 0, 170))
    bg = Image.alpha_composite(bg, sh.filter(ImageFilter.GaussianBlur(22))); bg.alpha_composite(shot, (630, 120))
    ImageDraw.Draw(bg).rounded_rectangle((630, 120, 1249, 519), 16, outline=(255, 255, 255, 46), width=2)
    bg.convert("RGB").save(IMG / f"og-{'en' if lc == 'en' else 'pt-BR'}.png", optimize=True)

def video_section(t, lc, base):
    v = OUT / "assets" / "video" / f"vialum-promo-{lc}-web.mp4"
    if not v.exists(): return ""
    poster = f"{base}assets/video/poster-{lc}.jpg"
    return (f'<section class="section wrap" aria-labelledby="video-title"><p class="kicker reveal">{t["video_kicker"]}</p>'
            f'<h2 class="h2 reveal d1" id="video-title">{t["video_title"]}</h2>'
            f'<div class="video reveal"><video controls playsinline preload="none" poster="{poster}" aria-label="{t["video_caption"]}">'
            f'<source data-src="{base}assets/video/vialum-promo-{lc}-web.mp4" type="video/mp4"></video></div></section>')

def render(lang, t, tpl):
    base = "" if lang == "en" else "../"
    lc = "en" if lang == "en" else "pt"
    vals = dict(t, base=base, site=SITE, build=BUILD, version=VERSION, lc=lc, is_en=str(lang == "en").lower(), is_pt=str(lang != "en").lower(),
                alt_hreflang="pt-BR" if lang == "en" else "en")
    rel = f"https://github.com/yarlleyzin/vialum-downloads/releases/download/v{VERSION}/"
    vals.update(dl_setup=f"{rel}Vialum-Setup-{VERSION}.exe", dl_portable=f"{rel}Vialum.exe", dl_sums=f"{rel}SHA256SUMS.txt")
    vals["video_section"] = video_section(t, lc, base)
    html = re.sub(r"\{\{(\w+)\}\}", lambda m: str(vals[m.group(1)]), tpl)
    html = html.replace('href="" ', 'href="./" ').replace('href=""', 'href="./"')
    dest = OUT / t["path"] / "index.html"; dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    left = re.findall(r"\{\{\w+\}\}", html)
    assert not left, left

def readmes():
    """Rewrites the 'latest version' blocks of both READMEs so they always name the current release."""
    root = HERE.parent
    rel = f"https://github.com/yarlleyzin/vialum-downloads/releases/download/v{VERSION}/"
    page = f"https://github.com/yarlleyzin/vialum-downloads/releases/tag/v{VERSION}"
    top = {
        "README.md": f'<p align="center"><b>Latest version: <a href="{page}">v{VERSION}</a></b><br>\n'
                     f'<a href="{rel}Vialum-Setup-{VERSION}.exe">⬇ Installer (Vialum-Setup-{VERSION}.exe)</a> · '
                     f'<a href="{rel}Vialum.exe">⬇ Portable (Vialum.exe)</a> · <a href="{rel}SHA256SUMS.txt">SHA256SUMS.txt</a></p>',
        "README.pt-BR.md": f'<p align="center"><b>Versão mais recente: <a href="{page}">v{VERSION}</a></b><br>\n'
                           f'<a href="{rel}Vialum-Setup-{VERSION}.exe">⬇ Instalador (Vialum-Setup-{VERSION}.exe)</a> · '
                           f'<a href="{rel}Vialum.exe">⬇ Portátil (Vialum.exe)</a> · <a href="{rel}SHA256SUMS.txt">SHA256SUMS.txt</a></p>',
    }
    inst = {
        "README.md": f"Current release: **v{VERSION}** — [installer]({rel}Vialum-Setup-{VERSION}.exe) · [portable]({rel}Vialum.exe) · [SHA256SUMS.txt]({rel}SHA256SUMS.txt)",
        "README.pt-BR.md": f"Versão atual: **v{VERSION}** — [instalador]({rel}Vialum-Setup-{VERSION}.exe) · [portátil]({rel}Vialum.exe) · [SHA256SUMS.txt]({rel}SHA256SUMS.txt)",
    }
    for f in top:
        p = root / f; s = p.read_text(encoding="utf-8")
        s = re.sub(r"<!-- latest:start -->.*?<!-- latest:end -->", lambda m: f"<!-- latest:start -->\n{top[f]}\n<!-- latest:end -->", s, flags=re.S)
        s = re.sub(r"<!-- latest-install:start -->.*?<!-- latest-install:end -->", lambda m: f"<!-- latest-install:start -->\n{inst[f]}\n<!-- latest-install:end -->", s, flags=re.S)
        p.write_text(s, encoding="utf-8")

def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "assets").mkdir(exist_ok=True)
    images()
    og("en", "Optimize Windows.", "Stay in control.", "Transparent, reversible, free.")
    og("pt", "Otimize o Windows.", "Com controle.", "Transparente, reversível, gratuito.")
    shutil.copy(HERE / "style.css", OUT / "assets" / "style.css")
    shutil.copy(HERE / "app.js", OUT / "assets" / "app.js")
    strings = json.loads((HERE / "strings.json").read_text(encoding="utf-8"))
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    for lang in ("en", "pt"): render(lang, strings[lang], tpl)
    readmes()
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    today = datetime.date.today().isoformat()
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' +
        "".join(f'  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}"/><xhtml:link rel="alternate" hreflang="pt-BR" href="{SITE}pt-br/"/></url>\n'
                for p in ("", "pt-br/")) + "</urlset>\n", encoding="utf-8")
    (OUT / "404.html").write_text('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=/vialum-downloads/"><title>Vialum</title><a href="/vialum-downloads/">Vialum</a>', encoding="utf-8")
    print("site built →", OUT)

main()
