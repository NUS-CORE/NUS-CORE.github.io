"""Make 640x400 publication thumbnails in assets/img/publication_preview/<bibkey>.jpg.

Source per paper, in order: the first figure from the arXiv HTML page (grab.json / figs.py),
a crop above the "Fig. 1" caption in the PDF (pdffig.json / pdffig.py), otherwise a generated
NUS-blue tile with venue, year, area and title. Papers whose bib entry already names another
preview (hand-made video stills) are skipped, and existing files are kept unless --force.
Run from scripts/publications/thumbs after find_arxiv.py, grab.py, figs.py and pdffig.py.
Writes previews.json; then add the new previews to ../media.json and rerun make_bib.py.
"""
import json, os, re, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
OUT = os.path.join(REPO, "assets", "img", "publication_preview")
FORCE = "--force" in sys.argv
FONTS = "C:/Windows/Fonts"   # Segoe UI; change on macOS/Linux
bib = open(os.path.join(REPO, "_bibliography", "papers.bib"), encoding="utf-8").read()
meta = {}
for e in re.split(r"\n(?=@)", bib):
    m = re.match(r"@\w+\{([^,]+),", e)
    if not m: continue
    g = lambda k: (re.search(r"\n\s*" + k + r"\s*=\s*\{(.*?)\},?\n", e) or [None, ""])[1]
    meta[m.group(1)] = dict(abbr=g("abbr"), year=g("year"), cat=g("category"), preview=g("preview"), title=g("title"))
grab = json.load(open("grab.json", encoding="utf-8")) if os.path.exists("grab.json") else {}
pdf = json.load(open("pdffig.json")) if os.path.exists("pdffig.json") else {}
BAD = {"meng2025incremental", "chen2023global", "lu2025safe"}   # arXiv HTML gave an icon or a broken image
TW, TH = 640, 400

def norm(fn):
    im = Image.open(fn).convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg.convert("RGB")
    diff = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 18 else 0)
    if diff.getbbox(): im = im.crop(diff.getbbox())
    im.thumbnail((TW - 24, TH - 24), Image.LANCZOS)
    c = Image.new("RGB", (TW, TH), "white"); c.paste(im, ((TW - im.width) // 2, (TH - im.height) // 2)); return c

F = lambda name, size: ImageFont.truetype(f"{FONTS}/{name}", size)
mark = Image.open(os.path.join(REPO, "assets", "img", "lab", "logo-mark.png")).convert("RGBA")
CATS = {"control": "Control Theory", "learning": "Learning Theory", "robotics": "Robotics"}

def tile(m):
    c = Image.new("RGB", (TW, TH)); d = ImageDraw.Draw(c)
    for y in range(TH):
        t = y / TH; d.line([(0, y), (TW, y)], fill=(int(10 * t), int(61 - 25 * t), int(124 - 40 * t)))
    wm = mark.resize((300, 300)); wm.putalpha(wm.split()[3].point(lambda v: v * 0.16))
    c.paste(wm, (TW - 250, TH - 250), wm)
    d.rectangle([40, 52, 46, 160], fill=(239, 124, 0))
    d.text((64, 44), m["abbr"], font=F("segoeuib.ttf", 84), fill="white")
    d.text((66, 140), f"{m['year']}  ·  {CATS.get(m['cat'], '')}", font=F("segoeui.ttf", 30), fill=(255, 200, 140))
    words, lines, cur, f = m["title"].replace("{", "").replace("}", "").split(), [], "", F("segoeui.ttf", 26)
    for w in words:
        if d.textlength(cur + " " + w, font=f) > TW - 110: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur); lines = lines[:4]
    for i, l in enumerate(lines): d.text((66, 210 + i * 36), l, font=f, fill=(235, 240, 250))
    return c

made = {}
for k, m in meta.items():
    if m["preview"] and m["preview"] != f"{k}.jpg": continue          # hand-made preview
    dst = os.path.join(OUT, f"{k}.jpg")
    if os.path.exists(dst) and not FORCE: continue
    html = grab.get(k, {}).get("fig")
    if html and (k in BAD or os.path.getsize(html) < 2000): html = None
    src = html or pdf.get(k)
    (norm(src) if src else tile(m)).save(dst, quality=86, optimize=True)
    made[k] = f"{k}.jpg" + ("" if src else " (tile)")
json.dump(made, open("previews.json", "w"), indent=1)
print(len(made), "previews written")
