# Download PDFs and crop the first figure (the region above the "Fig. 1"/"Figure 1" caption).
import re, json, time, urllib.request, sys, fitz
SRC = {
 'chen2023finite': 'https://arxiv.org/pdf/2210.09921', 'duan2023optimization': 'https://arxiv.org/pdf/2201.09598',
 'duan2023optimizationb': 'https://arxiv.org/pdf/2310.19022', 'duan2022optimization': 'https://arxiv.org/pdf/2109.13132',
 'meng2025incremental': 'https://arxiv.org/pdf/2508.21367', 'chen2023global': 'https://arxiv.org/pdf/2208.08744',
 'chen2026finite': 'https://proceedings.iclr.cc/paper_files/paper/2026/file/81e1cdaa570954321d8b06be386cc3d4-Paper-Conference.pdf',
 'chen2025convergence': 'https://raw.githubusercontent.com/mlresearch/v267/main/assets/chen25co/chen25co.pdf',
 'zhao2021faster': 'https://proceedings.neurips.cc/paper_files/paper/2021/file/3b712de48137572f3849aabd5666a4e3-Paper.pdf',
 'xin2026octopus': 'https://www.science.org/doi/pdf/10.1126/sciadv.aei4282?download=true',
 'lyu2026instruction': 'https://www.preprints.org/manuscript/202606.2231/v2/download',
 'weng2021momentum': 'https://proceedings.mlr.press/v161/weng21a/weng21a.pdf',
 'lu2025safe': 'https://arxiv.org/pdf/2401.17837',
 'xiong2022deterministic': 'https://proceedings.mlr.press/v180/xiong22a/xiong22a.pdf',
}
only = sys.argv[1:]
CAP = re.compile(r'^\s*(Fig\.|Figure|FIGURE|Fig)\s*1\s*[.:|]', re.S)
def crop(doc, key):
    for pno in range(len(doc)):
        page = doc[pno]; blocks = page.get_text('blocks'); W = page.rect.width
        for b in blocks:
            if not CAP.match(b[4]): continue
            cx0, cy0, cx1 = b[0], b[1], b[2]
            wide = (cx1 - cx0) > W * 0.55
            x0, x1 = (36, W - 36) if wide or cx0 < W*0.3 and cx1 > W*0.7 else ((36, W/2 - 4) if cx1 <= W/2 + 10 else (W/2 + 4, W - 36))
            top = 40
            for o in blocks:
                if o is b or o[3] > cy0 - 2: continue
                if o[2] < x0 or o[0] > x1: continue
                if len(o[4].strip()) > 120 and (o[2]-o[0]) > (x1-x0)*0.6: top = max(top, o[3])
            if cy0 - top < 50: continue
            clip = fitz.Rect(x0, top + 2, x1, cy0 - 2)
            pix = page.get_pixmap(clip=clip, dpi=200)
            fn = f'fig/{key}_pdf.png'; pix.save(fn); return fn, pno + 1
    return None, None
res = {}
for k, u in SRC.items():
    if only and k not in only: continue
    try:
        d = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 lab-site-builder'}), timeout=60).read()
        if not d.startswith(b'%PDF'): print(k, 'not a pdf', d[:60]); continue
        open(f'pdf/{k}.pdf', 'wb').write(d)
        fn, p = crop(fitz.open(f'pdf/{k}.pdf'), k); res[k] = fn
        print(k, fn, 'page', p, flush=True)
    except Exception as e:
        print(k, 'ERR', e)
    time.sleep(2)
json.dump(res, open('pdffig.json', 'w'), indent=1)
