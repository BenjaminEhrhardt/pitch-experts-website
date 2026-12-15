# Ergänzt in site/*.html: Favicon, Open Graph, hreflang (einsprachige Seiten), strukturierte Daten
import os,re,json,html
R='/home/claude/build/site'; O='https://www.pitch-experts.com'
W=open('/home/claude/build/repo/worker/index.js').read()
TERM=json.loads(re.search(r'const TERMINE = (\{.*?\});\n',W).group(1))
CK={'slidewriting':('slidewriting',498),'storylining':('storylining',649),'data-storytelling':('daten',498),'powerpoint-schulung':('essentials',498),'powerpoint-essentials':('essentials',498),'storytelling-workshop':('storytelling',649),'online-praesentieren':('online',249),'presenting-online':('online',249)}
MON={'Januar':1,'Februar':2,'März':3,'April':4,'Mai':5,'Juni':6,'Juli':7,'August':8,'September':9,'Oktober':10,'November':11,'Dezember':12}
ORG={"@type":"Organization","@id":O+"/#org","name":"Pitch Experts","legalName":"Pitch Experts Kft.","url":O+"/","logo":O+"/assets/icon-512.png","email":"hello@pitch-experts.com","telephone":"+49 176 438 58 216","sameAs":["https://www.linkedin.com/company/pitch-experts/","https://www.youtube.com/@Pitch-Experts"],"founder":{"@type":"Person","@id":O+"/#ben","name":"Benjamin Ehrhardt","url":O+"/uber-uns","jobTitle":"Gründer und Geschäftsführer","sameAs":["https://www.linkedin.com/in/benjamin-ehrhardt-545a76a9"],"worksFor":{"@id":O+"/#org"}},"address":{"@type":"PostalAddress","streetAddress":"Király utca 26, I. em.","postalCode":"1061","addressLocality":"Budapest","addressCountry":"HU"}}
def text(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x)).replace('\xad','')).strip()
def offset(d): # Berlin
    y,m,dd=map(int,d[:10].split('-')); return '+02:00' if (m,dd)>=(3,28) and (m,dd)<(10,31) else '+01:00'
n=0
# Alt-Texte: leere Alt-Attribute aus altmap.json bzw. aus dem Alt desselben Bildes an anderer Stelle füllen
ALTM=json.load(open('/home/claude/build/altmap.json')); ALTX={'de':{}, 'en':{}}
LOGO={'airtime':'Airtime','apobank':'apoBank','at':'Alexander Thamm','betahaus':'betahaus','bli':'Black Label Immobilien','bonpago':'Bonpago','capnamic':'Capnamic','chemondis':'CheMondis','christ':'Christ&amp;Company','f24':'F24','forvis mazars':'Forvis Mazars','genioo':'Genioo','getmobil':'Getmobil','glatt':'Glatt','m2p':'M2P','metycle':'METYCLE','milence':'Milence','nortal':'Nortal','postbank':'Postbank','rebuy':'rebuy','rolandberger':'Roland Berger','s4dx':'S4DX','ubs':'UBS','zucker':'Zucker'}
import collections as _c
_cnt={'de':_c.defaultdict(_c.Counter),'en':_c.defaultdict(_c.Counter)}
for _d,_,_fs in os.walk(R):
    for _f in _fs:
        if _f!='index.html': continue
        _p=os.path.join(_d,_f); _l='en' if os.path.relpath(_p,R).startswith('en'+os.sep) else 'de'
        for _t in re.findall(r'<img\b[^>]*>',open(_p,encoding='utf8').read()):
            _h=re.search(r'src="/img/([0-9a-f]+)',_t); _a=re.search(r'\balt="([^"]+)"',_t)
            if _h and _a and _a.group(1).strip() and _a.group(1) not in LOGO and _a.group(1) not in ('Folie aus einer Folienbibliothek','Slide from a slide library'): _cnt[_l][_h.group(1)][_a.group(1)]+=1
for _l in _cnt:
    for _h,_v in _cnt[_l].items(): ALTX[_l][_h]=_v.most_common(1)[0][0]
ALTSTAT=_c.Counter()
GENERIC={'Folie aus einer Folienbibliothek','Slide from a slide library'}  # werden aus altmap.json ersetzt
def h0(t):
    m=re.search(r'src="/img/([0-9a-f]+)',t); return m.group(1) if m else None
def altfix(t,lang):
    a=re.search(r'\balt="([^"]*)"',t)
    if a and a.group(1) in LOGO:
        ALTSTAT['logo']+=1; n=LOGO[a.group(1)]
        return t.replace(a.group(0),'alt="'+('Logo '+n if lang=='de' else n+' logo')+'"',1)
    if a and a.group(1).strip() and not (a.group(1) in GENERIC and h0(t) in ALTM): return t
    if 'aria-hidden' in t or 'role="presentation"' in t: ALTSTAT['deko']+=1; return t
    h=re.search(r'src="/img/([0-9a-f]+)',t)
    if not h: ALTSTAT['ohne src']+=1; return t
    h=h.group(1); v=(ALTM.get(h) or {}).get(lang) or ALTX[lang].get(h)
    if not v: ALTSTAT['offen']+=1; ALTSTAT['offen:'+h]+=1; return t
    ALTSTAT['gesetzt']+=1; v=v.replace('"','&quot;')
    return t.replace(a.group(0),'alt="'+v+'"',1) if a else t[:-1]+' alt="'+v+'">'
for d,_,fs in os.walk(R):
    if '/dl-' in d: continue
    for f in fs:
        if not f.endswith('.html'): continue
        p=os.path.join(d,f); s=open(p,encoding='utf8').read()
        s=re.sub(r'<!--seo-->.*?<!--/seo-->\n?','',s,flags=re.S)
        u='/'+os.path.relpath(p,R).replace('index.html','').rstrip('/'); u='/' if u in('/.','/') else u
        if u=='/404.html':
            add='<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="robots" content="noindex">'
            open(p,'w',encoding='utf8').write(s.replace('</head>','<!--seo-->'+add+'<!--/seo-->\n</head>',1)); continue
        en=u.startswith('/en'); seg=[x for x in u.split('/') if x]
        t=re.search(r'<title>(.*?)</title>',s,re.S); t=html.unescape(t.group(1).strip()) if t else 'Pitch Experts'
        dm=re.search(r'<meta name="description" content="([^"]*)"',s); desc=html.unescape(dm.group(1)) if dm else ''
        add=[]
        if not desc:
            desc={'/impressum':'Impressum der Pitch Experts Kft., Budapest: Anschrift, Kontakt, Registereintrag und Umsatzsteuer-ID.','/en/imprint':'Imprint of Pitch Experts Kft., Budapest: address, contact, company register entry and VAT ID.'}.get(u,'')
            if desc: add.append(f'<meta name="description" content="{html.escape(desc)}">')
        if 'hreflang=' not in s: add.append(f'<link rel="alternate" hreflang="{"en" if en else "de"}" href="{O}{u if u!="/" else "/"}"><link rel="alternate" hreflang="x-default" href="{O}{u}">')
        add.append('<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#1B1B1E">')
        art=bool(re.search(r'<article[\s>]',s)) and len(seg)>=2 and seg[0] in('powerpoint-agentur','praesentationstraining') and seg[-1] not in CK and 'master-erstellen' not in u
        # og image: Hero-Bild der Seite, sonst Standard
        ogimg=O+'/assets/og.jpg'
        E=lambda x: html.escape(x,quote=True)
        add.append(f'<meta property="og:type" content="{"article" if art else "website"}"><meta property="og:site_name" content="Pitch Experts"><meta property="og:locale" content="{"en_GB" if en else "de_DE"}"><meta property="og:title" content="{E(t.replace(" | Pitch Experts",""))}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{O}{u}"><meta property="og:image" content="{ogimg}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">')
        G=[ORG]
        if u in('/','/en'): G.append({"@type":"WebSite","@id":O+"/#site","url":O+"/","name":"Pitch Experts","inLanguage":"en" if en else "de","publisher":{"@id":O+"/#org"}})
        h1=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S); h1=text(h1.group(1)) if h1 else t
        # Breadcrumbs
        if seg and not (en and len(seg)==1):
            items=[{"@type":"ListItem","position":1,"name":"Home","item":O+('/en' if en else '/')}]
            path=''; pos=1
            for i,x in enumerate(seg):
                path+='/'+x
                if en and i==0: continue
                pos+=1; pp=os.path.join(R,path.strip('/'),'index.html')
                nm=h1 if i==len(seg)-1 else None
                if nm is None and os.path.exists(pp):
                    m=re.search(r'<h1[^>]*>(.*?)</h1>',open(pp,encoding='utf8').read(),re.S); nm=text(m.group(1)) if m else x
                if nm is None: continue
                items.append({"@type":"ListItem","position":pos,"name":nm,"item":O+path})
            for i,it in enumerate(items): it['position']=i+1
            G.append({"@type":"BreadcrumbList","itemListElement":items})
        # FAQ
        qa=[]
        for m in re.finditer(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>',s,re.S):
            q=text(re.sub(r'<span aria-hidden="true".*?</span>','',m.group(1),flags=re.S)).rstrip('+').strip(); a=text(m.group(2))
            if q and a and len(q)<200: qa.append({"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}})
        if len(qa)>=2: G.append({"@type":"FAQPage","mainEntity":qa})
        # Kurs
        if seg and seg[-1] in CK and len(seg)>=2:
            ck,price=CK[seg[-1]]; inst=[]
            for k,v in TERM.items():
                if not k.startswith(ck+'-'): continue
                st=v['s'][0][0]; en_=v['s'][-1][1]
                inst.append({"@type":"CourseInstance","courseMode":"Online","inLanguage":"de","startDate":st+':00'+offset(st),"endDate":en_+':00'+offset(en_),"location":{"@type":"VirtualLocation","url":O+u},"courseWorkload":"PT%dM"%sum((int(b[11:13])*60+int(b[14:16]))-(int(a[11:13])*60+int(a[14:16])) for a,b,_ in v['s'])})
            G.append({"@type":"Course","name":h1,"description":desc,"url":O+u,"inLanguage":"de","provider":{"@id":O+"/#org"},"offers":{"@type":"Offer","category":"Paid","price":price,"priceCurrency":"EUR","availability":"https://schema.org/InStock","url":O+u},"hasCourseInstance":inst})
        if art:
            a={"@type":"Article","headline":h1[:110],"description":desc,"inLanguage":"en" if en else "de","mainEntityOfPage":O+u,"author":{"@type":"Person","@id":O+"/#ben","name":"Benjamin Ehrhardt","url":O+"/uber-uns","jobTitle":"Gründer und Geschäftsführer","sameAs":["https://www.linkedin.com/in/benjamin-ehrhardt-545a76a9"],"worksFor":{"@id":O+"/#org"}},"publisher":{"@id":O+"/#org"},"image":ogimg}
            dm2=re.search(r'(\d{1,2})\. (Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember) (20\d\d)',text(s[s.find('<article'):s.find('<article')+6000]))
            if dm2: a["datePublished"]="%s-%02d-%02d"%(dm2.group(3),MON[dm2.group(2)],int(dm2.group(1)))
            G.append(a)
        ld=json.dumps({"@context":"https://schema.org","@graph":G},ensure_ascii=False).replace('</','<\\/')
        add.append(f'<script type="application/ld+json">{ld}</script>')
        # Bilder: die ersten laden sofort, der Rest erst in Sichtweite
        cnt=[0]
        def lz(m):
            t=m.group(0); cnt[0]+=1
            if 'loading=' in t: return t
            if cnt[0]<=6: return t
            return t[:-1]+' loading="lazy" decoding="async">'
        _lang='en' if os.path.relpath(p,R).startswith('en'+os.sep) else 'de'
        _h0=s.find('<header class="nv-wrap"'); _h1=s.find('</header>',_h0)+9 if _h0>=0 else 0
        _fx=lambda x:re.sub(r'<img\b[^>]*>',lambda m:altfix(m.group(0),_lang),x)
        s=_fx(s[:max(_h0,0)])+s[max(_h0,0):_h1]+_fx(s[_h1:])
        hb=s.find('<body'); s=s[:hb]+re.sub(r'<img\b[^>]*>',lz,s[hb:])
        s=s.replace('</head>','<!--seo-->'+''.join(add)+'<!--/seo-->\n</head>',1)
        open(p,'w',encoding='utf8').write(s); n+=1
print('seo',n); print('alt',{k:v for k,v in ALTSTAT.items() if ':' not in k}); print('alt offen',[k for k in ALTSTAT if ':' in k][:40])
