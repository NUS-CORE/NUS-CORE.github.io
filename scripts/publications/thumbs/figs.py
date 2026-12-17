import re, json, time, os, urllib.request
res = json.load(open('grab.json', encoding='utf-8'))
UA = {'User-Agent': 'lab-site-builder'}
def get(url, binary=False):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40)
        d = r.read(); return (d if binary else d.decode('utf-8', 'replace')), r.geturl()
    except Exception as ex:
        return None, str(ex)
for key, info in res.items():
    if info.get('fig'): continue
    html, final = get(f"https://arxiv.org/html/{info['arxiv']}")
    if not html: print(key, 'no html'); continue
    figs = re.findall(r'<figure[^>]*class="ltx_figure[^"]*"[^>]*>(.*?)</figure>', html, re.S)
    srcs = [s for f in figs for s in re.findall(r'<img[^>]*src="([^"]+)"', f)]
    if not srcs: print(key, 'no figure'); continue
    src = srcs[0]
    url = src if src.startswith('http') else urllib.request.urljoin(final, src)
    img, _ = get(url, binary=True)
    if img:
        fn = f"fig/{key}{os.path.splitext(src)[1] or '.png'}"; open(fn, 'wb').write(img); info['fig'] = fn
        print(key, 'ok', src)
    else: print(key, 'download failed', url)
    time.sleep(1.5)
json.dump(res, open('grab.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
