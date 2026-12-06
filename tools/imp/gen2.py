# Import der 27 Framer-Seiten in das Artikel-Template (DE und EN)
import json,re,html,os,sys,posixpath
sys.path.insert(0,'/home/claude/tr')
src=open('/home/claude/art2/gen_art.py').read()
src=src.replace("i=order.index(key); rel=[order[(i+k)%7] for k in (1,2,3)]","i=order.index(key) if key in order else sum(map(ord,key)); rel=REL.get(key) or [order[(i+k)%7] for k in (1,2,3)]")
src=src.replace("html_parts.append(f'<p class=\"ad-p\">{E(x)}</p>')","html_parts.append(f'<p class=\"ad-p\">{LINK(x)}</p>')")
src=src.replace("html_parts.append('<ul class=\"ad-ul\">'+''.join(f'<li>{E(x)}</li>' for x in li_buf)+'</ul>')","html_parts.append('<ul class=\"ad-ul\">'+''.join(f'<li>{LINK(x)}</li>' for x in li_buf)+'</ul>')")
G={'__name__':'gen','REL':{},'LINK':None}
os.chdir('/home/claude/art2'); exec(compile(src,'gen_art','exec'),G); os.chdir('/home/claude/imp')
G['STOP_H']=G['STOP_H']+('More than pretty slides','Recommended by','Diese Artikel könnten euch auch interessieren','You might also like','Get to know us','Mehr als schöne Folien')
G['SKIPBLOCK']=G['SKIPBLOCK']+('Get to know us!','Leave your presentation business card!')
D=json.load(open('clean.json'))
# Weiterleitungen (Ziel -> Quellen) aus gen.py
gs=open('/home/claude/build/redir/gen.py').read(); gs=gs[:gs.index('def fallback')]
RG={}; exec(gs,RG); RED={s:t for t,ss in RG['M'].items() for s in ss}
for l in open('/home/claude/build/redir/teil1.txt'):
    p=l.split()
    if len(p)==3 and not l.startswith('#') and '*' not in p[0] and ':' not in p[0]: RED.setdefault(p[0],p[1])
SITE='/home/claude/build/site'
def exists(p): return p in D or os.path.exists(SITE+(p.rstrip('/') or '')+'/index.html')
def resolve(h,page):
    h=h.strip()
    if h.startswith(('mailto:','tel:')): return h,False
    m=re.match(r'https?://(www\.)?pitch-experts\.com(/[^?#]*)?',h)
    if m: p=m.group(2) or '/'
    elif h.startswith('http'): return h,True
    else: p=posixpath.normpath(posixpath.join(posixpath.dirname(page),h.split('#')[0].split('?')[0]))
    p=p.rstrip('/') or '/'
    for _ in range(3):
        if exists(p): return p,False
        if p in RED: p=RED[p]; continue
        break
    for pre,t in (('/usecase/','/referenzen/'),('/en/usecase/','/en/case-studies/')):
        if p.startswith(pre) and exists(t+p[len(pre):]): return t+p[len(pre):],False
    return None,False
CUR={'page':'','links':{}}; stats={'ok':0,'drop':0}
def LINK(x):
    e=html.escape(x,quote=False)
    for t,h in CUR['links'].get(x,[]):
        u,ext=resolve(h,CUR['page']); te=html.escape(t,quote=False)
        if not u: stats['drop']+=1; continue
        if te in e and '>'+te+'<' not in e:
            a=f'<a href="{html.escape(u)}"'+(' target="_blank" rel="noopener"' if ext else '')+' style="color:inherit;font-weight:600;text-decoration:underline;text-underline-offset:3px">'+te+'</a>'
            e=e.replace(te,a,1); stats['ok']+=1
    return e
G['LINK']=LINK
A='/powerpoint-agentur/'; P='/praesentationstraining/'; V='/powerpoint-vorlagen/'; EP='/en/presentation-training/'; ED='/en/pitch-deck-design-agency/'
HERO={'ag':'b220fc943bc1c71aa5a90409265d9177','tr':'83c62245f1dd31ef508fb958d81911c5','vo':'caddf2e9e2d361f1cfa3a66d23475fca','en_ag':'ae91151012e5e1d1804b7b7bfcee9f4e','en_tr':'363b8011cf10b12b0426c4e5460409ea'}
HEROS={'ag':['b220fc943bc1c71aa5a90409265d9177','4bb0830ea601f5cd799d68175fffd711','5f7631ea076a90994983387607b69e32','ae91151012e5e1d1804b7b7bfcee9f4e'],'tr':['83c62245f1dd31ef508fb958d81911c5','363b8011cf10b12b0426c4e5460409ea'],'vo':['caddf2e9e2d361f1cfa3a66d23475fca']}
AG=G['AG']
CT={'ag':[('dark',AG[0],AG[1],'Leistungen ansehen','AgenturNeu.dc.html'),('light','Fertige Folien statt bei null anfangen','Holt euch unsere kostenlosen PowerPoint-Vorlagen oder lasst euch einen eigenen Master bauen.','Zu den Vorlagen','DownloadsNeu.dc.html')],
 'tr':[('dark2','Euer Team soll das selbst können?','In unseren Präsentationstrainings übt euer Team mit echten Folien aus dem eigenen Alltag, inhouse oder online.','Zu den Trainings','TrainingNeu.dc.html'),('dark',AG[0],AG[1],'Leistungen ansehen','AgenturNeu.dc.html')],
 'vo':[('light','Fertige Folien statt bei null anfangen','Unsere PowerPoint-Vorlagen könnt ihr kostenlos herunterladen.','Zu den Vorlagen','DownloadsNeu.dc.html'),('dark','Euer eigener PowerPoint-Master?','Wir bauen Mastervorlagen und Folienbibliotheken in eurer CI.','Mastervorlagen ansehen','VorlagenNeu.dc.html')],
 'en_ag':[('dark','Would you rather have it built for you?','We build your presentation with clear logic and strong design. More than 15 years of experience, and clients have raised €231.6m with our decks.','See our services','AgenturNeu.dc.html'),('light','Start with finished slides','Download our free PowerPoint templates or have us build your own master.','Browse the templates','DownloadsNeu.dc.html')],
 'en_tr':[('dark2','Want your team to do this themselves?','In our presentation training, your team practises on real slides from their own work, in-house or online.','See the training','TrainingNeu.dc.html'),('dark','Would you rather have it built for you?','We build your presentation with clear logic and strong design. More than 15 years of experience, and clients have raised €231.6m with our decks.','See our services','AgenturNeu.dc.html')]}
CATN={'ag':'PowerPoint-Agentur','tr':'Präsentationstraining','vo':'PowerPoint-Vorlagen','en_ag':'Pitch decks','en_tr':'Presentation training'}
def kind(u):
    if u.startswith(ED): return 'en_ag'
    if u.startswith(EP): return 'en_tr'
    return 'ag' if u.startswith(A) else 'vo' if u.startswith(V) else 'tr'
def key(u): 
    s=u.rstrip('/').split('/'); return 'Imp'+''.join(w.capitalize() for w in re.split(r'[^a-z0-9]+',('en-' if u.startswith('/en/') else '')+s[-2][:2]+'-'+s[-1]) if w)[:46]
FIXN=[(r'250(\s|\u00a0)Mio\.',r'230\1Mio.'),(r'over €250,000,000','more than €230 million'),(r'215 Millionen US-Dollar','190 Millionen Euro'),(r'[Üü]ber 250 Millionen Euro',lambda m:('Ü' if m.group(0)[0]=='Ü' else 'ü')+'ber 230 Millionen Euro'),(r'250 Millionen Euro','über 230 Millionen Euro'),(r'250 Mio\. ?€','230 Mio. €'),(r'275 Millionen Euro','230 Millionen Euro'),(r'€ ?250 million','€230 million'),(r'250 million euros','230 million euros'),(r'\$?275 million','€230 million'),(r'seit über zehn Jahren','seit über 15 Jahren'),(r'over (a decade|ten years)','over 15 years')]
NEST=re.compile(r'(<a href="[^"<]*)<a href="[^"]*"[^>]*>([^<]*)</a>')
def unnest(x):
    while NEST.search(x): x=NEST.sub(r'\1\2',x)
    return x
def fixn(x):
    for a,b in FIXN: x=re.sub(a,b,x)
    return x
ENCH=[('← Alle Artikel','← All articles'),('>Kurz gesagt<','>In short<'),('>Inhalt<','>Contents<'),('aria-label="Inhalt"','aria-label="Contents"'),('Häufige Fragen','FAQ'),('Min. Lesezeit','min read'),('Gründer von Pitch Experts. Seit über 15 Jahren baut er Präsentationen für Beratungen, Banken und Unternehmen und trainiert Teams darin.','Founder of Pitch Experts. He has been building presentations for consultancies, banks and companies for more than 15 years, and trains teams to do the same.'),('>Weitere Artikel<','>More articles<'),('>Alle Artikel<','>All articles<')]
base=open('/home/claude/live21/ArtikelDetailNeu.dc.html').read()
import apply as TR
MAP=json.load(open('/home/claude/build/map.json')); made=[]; info={}; LK={}
urls=list(D)
for n,u in enumerate(urls):
    v=D[u]; kd=kind(u); k=key(u); en=kd.startswith('en'); c=v['c']
    rows=[r for r in c if r[0]!='IMG']
    # Datum EN "May 2026" / "13 January 2026" -> eigenes Feld
    txt=[]; CUR['links']={}; CUR['page']=u
    for r in rows:
        t=fixn(r[1]); t=re.sub(r'^👉\s*','',t)
        if len(r)>2 and isinstance(r[2],list) and r[2]: CUR['links'][t]=[[fixn(a),b] for a,b in r[2]]
        txt.append([r[0],t])
    date=''; mins=''; body=[txt[0]]; i=1
    while i<min(len(txt),6):
        x=txt[i][1]
        if re.match(r'^(\d{1,2}\.? )?[A-Za-zä]+ \d{4}$',x) and not date: date=x
        elif re.match(r'^\d+ min',x): mins=x.split()[0]
        elif txt[i][0] in('H3','H4') and len(x)<40: pass
        elif x.startswith('https://framerusercontent'): pass
        else: break
        i+=1
    body+= txt[i:]
    # reine Link-Zeilen ohne auflösbares Ziel und Formularreste entfernen
    def keep(r):
        t=r[1]
        if t.startswith('https://framerusercontent'): return False
        ls=CUR['links'].get(t)
        if ls and len(t)<120 and r[0]=='P' and all(resolve(h,u)[0] is None for _,h in ls) and sum(len(a) for a,_ in ls)>len(t)*0.7: return False
        return True
    body=[r for r in body if keep(r)]
    LK[k]={G['fix'](t):l for t,l in CUR['links'].items()}
    G['D'][k]={'path':u,'desc':v['desc'],'txt':[body[0]]+body[1:]}
    G['IMG'][k]=HEROS[kd.replace('en_','')][n%len(HEROS[kd.replace('en_','')])]; G['PAGE'][k]=k+'Neu'; G['CAT'][k]=CATN[kd]; G['TITLE'][k]=body[0][1]; G['CTAS'][k]=CT[kd]
    info[k]=(u,kd,date,mins,fixn(v['title']),fixn(v['desc']),body[0][1])
keys=list(info)
for k in keys:
    u,kd,date,mins,title,desc,h1=info[k]; en=kd.startswith('en')
    same=[x for x in keys if info[x][1]==kd and x!=k]; i=keys.index(k)
    if en: G['REL'][k]=(same*3)[i%max(1,len(same)):][:3]
    CUR['links']=LK[k]; CUR['page']=u
    out,nt,nf,np_=G['build'](k,base)
    meta=' · '.join(['Benjamin Ehrhardt']+[x for x in [date,(mins+' Min. Lesezeit') if mins else ''] if x])
    out=re.sub(r'(<div style="font-size:15px;color:rgba\(255,255,255,0\.65\)">)Benjamin Ehrhardt(</div>)',lambda m:m.group(1)+meta.replace(' · ',' <span aria-hidden=true>·</span> ')+m.group(2),out,count=1)
    t2=title if 'Pitch Experts' in title else title+' | Pitch Experts'
    out=re.sub(r'<title>.*?</title>','<title>'+html.escape(t2,quote=False)+'</title>',out,count=1,flags=re.S)
    out=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+html.escape(desc)+'">',out,count=1)
    if en:
        for a,b in ENCH: out=out.replace(a,b)
        out=out.replace('href="ArtikelNeu.dc.html"','href="'+('TrainingNeu.dc.html' if kd=='en_tr' else 'AgenturNeu.dc.html')+'"').replace('← All articles','← Presentation training' if kd=='en_tr' else '← Presentation agency').replace('>All articles<','>Presentation training<' if kd=='en_tr' else '>Presentation agency<')
        tmp='/home/claude/live21/'+k+'Neu.dc.html'; open(tmp,'w').write(out)
        o2=TR.convert(k+'Neu'); os.remove(tmp)
        o2=re.sub(r'\b(Imp[A-Za-z0-9]+)EN\.dc\.html',r'\1EN.dc.html',o2)
        for x in keys:
            if info[x][1].startswith('en'): o2=o2.replace(x+'Neu.dc.html',x+'EN.dc.html')
        open('/home/claude/live21/'+k+'EN.dc.html','w').write(unnest(o2)); MAP[k]=[None,u]
    else:
        open('/home/claude/live21/'+k+'Neu.dc.html','w').write(unnest(out)); MAP[k]=[u,None]
    made.append((k,u,nt,nf,np_))
json.dump(MAP,open('/home/claude/build/map.json','w'),ensure_ascii=False,indent=1)
for m in made: print(m)
print('Links gesetzt',stats)
