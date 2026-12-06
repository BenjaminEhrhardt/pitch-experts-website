import os,re,json,html,collections
R='site'; pages=[]
for d,_,fs in os.walk(R):
    if '/dl-' in d: continue
    for f in fs:
        if f.endswith('.html'): pages.append(os.path.join(d,f))
def url(p):
    u='/'+os.path.relpath(p,R).replace('index.html','').rstrip('/')
    return u if u!='/.' else '/'
allurls={url(p) for p in pages}
files=set()
for d,_,fs in os.walk(R):
    for f in fs: files.add('/'+os.path.relpath(os.path.join(d,f),R))
red=set()
if os.path.exists(R+'/_redirects'):
    for l in open(R+'/_redirects'):
        l=l.strip()
        if l and not l.startswith('#'): red.add(l.split()[0].rstrip('/') or '/')
iss=collections.defaultdict(list); titles=collections.defaultdict(list); descs=collections.defaultdict(list)
stats=[]
for p in sorted(pages):
    u=url(p); s=open(p,encoding='utf8').read()
    if u in('/404',): continue
    t=re.search(r'<title>(.*?)</title>',s,re.S); t=html.unescape(t.group(1).strip()) if t else ''
    d=re.search(r'<meta name="description" content="([^"]*)"',s); d=html.unescape(d.group(1)) if d else ''
    h1=re.findall(r'<h1[\s>]',s)
    can=re.search(r'<link rel="canonical" href="([^"]*)"',s)
    hl=re.findall(r'<link rel="alternate" hreflang="([^"]*)" href="([^"]*)"',s)
    lang=re.search(r'<html[^>]*lang="([^"]*)"',s)
    en=u.startswith('/en')
    if not t: iss['kein title'].append(u)
    elif len(t)>62: iss['title >62 Zeichen'].append(f'{u} ({len(t)}) {t}')
    if not d: iss['keine description'].append(u)
    elif len(d)>165: iss['description >165'].append(f'{u} ({len(d)})')
    elif len(d)<70: iss['description <70'].append(f'{u} ({len(d)}) {d}')
    if len(h1)!=1: iss['h1 != 1'].append(f'{u} ({len(h1)})')
    if not can: iss['kein canonical'].append(u)
    elif can.group(1).replace('https://www.pitch-experts.com','').rstrip('/') != u.rstrip('/'): iss['canonical weicht ab'].append(f'{u} -> {can.group(1)}')
    if not hl: iss['kein hreflang'].append(u)
    else:
        for l,h in hl:
            hu=h.replace('https://www.pitch-experts.com','').rstrip('/') or '/'
            if hu not in allurls and hu.rstrip('/') not in {x.rstrip('/') for x in allurls}: iss['hreflang-Ziel fehlt'].append(f'{u} -> {h}')
    if lang and lang.group(1)!=('en' if en else 'de'): iss['html lang falsch'].append(f'{u} {lang.group(1)}')
    titles[t].append(u); descs[d].append(u)
    if 'application/ld+json' not in s: iss['kein JSON-LD'].append(u)
    if 'og:title' not in s: iss['kein og:title'].append(u)
    if 'og:image' not in s: iss['kein og:image'].append(u)
    if 'name="viewport"' not in s: iss['kein viewport'].append(u)
    # links
    for h in set(re.findall(r'<a\b[^>]*\bhref="([^"]*)"',s)):
        if h.startswith(('http','mailto:','tel:','#','javascript')) or '{{' in h: 
            if '.dc.html' in h: iss['dc-Link'].append(f'{u} {h}')
            continue
        hh=h.split('#')[0].split('?')[0]
        if '.dc.html' in hh: iss['dc-Link'].append(f'{u} {h}'); continue
        k=hh.rstrip('/') or '/'
        if k not in allurls and hh not in files and k not in red: iss['toter interner Link'].append(f'{u} -> {h}')
        if en and not hh.startswith('/en') and hh not in files and not hh.startswith('/api'): iss['EN-Seite verlinkt DE'].append(f'{u} -> {h}')
    for m in re.finditer(r'<img\b[^>]*>',s):
        tag=m.group(0); src=re.search(r'src="([^"]*)"',tag)
        if src and src.group(1).startswith('/') and '{{' not in src.group(1) and src.group(1).split('?')[0] not in files: iss['Bild fehlt'].append(f'{u} {src.group(1)}')
        if 'alt=' not in tag: iss['img ohne alt'].append(f'{u} {tag[:80]}')
    if '_blob/' in s: iss['_blob-Rest'].append(u)
    txt=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)))
    for pat,name in [(r'\[Datum|\[Date|Lorem|TODO|XXX|Platzhalter','Platzhalter'),(r'BCG','BCG'),(r'14,1 Mio|€14\.1m','Metycle 14,1'),(r'Online-Zahlung folgt|Online payment is coming','Zahlung folgt'),(r'Deutsch oder Englisch|German or English','Deutsch oder Englisch'),(r'ben@pitch','ben@'),(r'Januar 2027|Februar 2027|January 2027|February 2027|Mai 2027|May 2027','alte Termine'),(r'\{\{','Template-Rest {{')]:
        m=re.search(pat,txt)
        if m: iss[name].append(f'{u}: …{txt[max(0,m.start()-50):m.end()+50].strip()}…')
    if re.search(pat:=r'Deutsch oder Englisch|German or English',d): iss['Deutsch oder Englisch (meta)'].append(u)
    if en:
        g=re.findall(r'\b(und|oder|für|mit|wir|eure|unsere|nicht|Präsentation|Folien)\b',txt)
        if len(g)>6: iss['EN-Seite mit deutschem Text'].append(f'{u} ({len(g)}) {collections.Counter(g).most_common(4)}')
    stats.append((u,len(s)))
for t,us in titles.items():
    if len(us)>1: iss['doppelter title'].append(f'{t}: {us}')
for d,us in descs.items():
    if len(us)>1 and d: iss['doppelte description'].append(f'{d[:60]}: {us}')
sm=open(R+'/sitemap.xml').read(); sml={x.replace('https://www.pitch-experts.com','').rstrip('/') or '/' for x in re.findall(r'<loc>([^<]*)</loc>',sm)}
iss['in Sitemap, Seite fehlt']=sorted(sml-{x.rstrip('/') or '/' for x in allurls})
iss['Seite nicht in Sitemap']=sorted({x.rstrip('/') or '/' for x in allurls}-sml-{'/404'})
print('Seiten:',len(pages))
for k,v in iss.items():
    if v:
        print(f'\n## {k} ({len(v)})')
        for x in v[:12]: print('  ',str(x)[:260])
