# For each arXiv ID: GitHub links (abstract/comments + full text), and the first figure from the HTML version.
import re, json, time, os, urllib.request
ids = json.load(open('arxiv_ids.json', encoding='utf-8'))
os.makedirs('fig', exist_ok=True)
UA = {'User-Agent': 'lab-site-builder'}
def get(url, binary=False):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40)
        d = r.read(); return (d if binary else d.decode('utf-8', 'replace')), r.geturl()
    except Exception as ex:
        return None, str(ex)
res = {}
for key, v in ids.items():
    a = v['arxiv']
    if not a: continue
    info = dict(arxiv=a, title=v['title'])
    abs_html, _ = get(f'https://arxiv.org/abs/{a}')
    gh = lambda s: [re.sub(r'[).,;:\]}>"\']+$', '', u) for u in re.findall(r'https?://(?:www\.)?github\.com/[A-Za-z0-9_.\-]+(?:/[A-Za-z0-9_.\-]+)?', s or '')]
    info['gh_abs'] = sorted(set(gh(abs_html)))
    html, final = get(f'https://arxiv.org/html/{a}')
    info['html'] = bool(html and 'ltx_figure' in html)
    if html:
        links = gh(html)
        info['gh_text'] = sorted(set(links), key=links.index)[:8]
        m = re.search(r'<figure[^>]*class="ltx_figure[^"]*"[^>]*>.*?<img[^>]*src="([^"]+)"', html, re.S)
        if m:
            src = m.group(1)
            base = final if final.endswith('/') else final + '/'
            url = src if src.startswith('http') else urllib.request.urljoin(base, src)
            img, _ = get(url, binary=True)
            if img:
                ext = os.path.splitext(src)[1] or '.png'
                fn = f'fig/{key}{ext}'; open(fn, 'wb').write(img); info['fig'] = fn
    res[key] = info
    print(key, a, 'fig' if info.get('fig') else '---', info['gh_abs'], info.get('gh_text', [])[:3], flush=True)
    time.sleep(2)
json.dump(res, open('grab.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
