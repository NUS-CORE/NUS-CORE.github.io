# Find arXiv IDs for bib entries that have none, by exact(ish) title match via the arXiv API.
import re, sys, json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET
bib = open(sys.argv[1], encoding='utf-8').read()
out = {}
norm = lambda t: re.sub(r'[^a-z0-9]', '', t.lower())
for e in re.split(r'\n(?=@)', bib):
    m = re.match(r'@\w+\{([^,]+),', e)
    if not m: continue
    key = m.group(1)
    g = lambda k: (re.search(r'\n\s*' + k + r'\s*=\s*\{(.*?)\},?\n', e) or [None, ''])[1]
    title = g('title').replace('{', '').replace('}', '')
    if g('arxiv'):
        out[key] = dict(arxiv=g('arxiv'), title=title, how='bib'); continue
    words = re.sub(r'[^A-Za-z0-9 ]', ' ', title).split()[:12]
    q = 'ti:' + urllib.parse.quote('"' + ' '.join(words) + '"')
    url = 'http://export.arxiv.org/api/query?search_query=' + q + '&max_results=5'
    for attempt in range(3):
        try:
            x = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'lab-site-builder'}), timeout=30).read(); break
        except Exception as ex:
            time.sleep(5); x = b''
    ns = {'a': 'http://www.w3.org/2005/Atom'}
    best = None
    if x:
        for en in ET.fromstring(x).findall('a:entry', ns):
            t = ' '.join(en.find('a:title', ns).text.split())
            aid = en.find('a:id', ns).text.rsplit('/', 1)[-1]
            aid = re.sub(r'v\d+$', '', aid)
            if norm(t) == norm(title) or (len(norm(title)) > 30 and norm(t)[:40] == norm(title)[:40]):
                best = aid; break
    out[key] = dict(arxiv=best, title=title, how='search')
    print(key, best, flush=True)
    time.sleep(3.5)
json.dump(out, open('arxiv_ids.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
