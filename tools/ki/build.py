import re,json,html,os,sys
sys.path.insert(0,os.path.dirname(__file__))
import importlib
exec('from '+os.environ.get('CONTENT','content')+' import *')
SITE=os.environ.get('SITE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../site'))
tpl=open(SITE+'/powerpoint-agentur/powerpoint-folienmaster/index.html',encoding='utf8').read()
BASE='https://www.pitch-experts.com'
URL=BASE+SLUG
def strip(t): return re.sub('<[^>]+>','',t)
# ---- head
h=tpl
h=re.sub(r'<title>.*?</title>','<title>'+html.escape(TITLE,quote=False)+'</title>',h,1)
h=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+html.escape(DESC)+'">',h,1)
h=h.replace(BASE+'/powerpoint-agentur/powerpoint-folienmaster',URL)
h=re.sub(r'<meta property="og:title" content="[^"]*">','<meta property="og:title" content="'+html.escape(H1)+'">',h,1)
h=re.sub(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="'+html.escape(DESC)+'">',h,1)
ld={"@context":"https://schema.org","@graph":[
 next(x for x in json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',h,re.S).group(1))['@graph'] if x.get('@type')=='Organization'),
 {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":CRUMB[0],"item":BASE+CRUMB[1]},{"@type":"ListItem","position":3,"name":H1,"item":URL}]},
 {"@type":"Article","headline":H1,"description":DESC,"inLanguage":"de","datePublished":DATE_ISO,"dateModified":DATE_ISO,"mainEntityOfPage":URL,"author":{"@type":"Person","@id":BASE+"/#ben","name":"Benjamin Ehrhardt","url":BASE+"/uber-uns","sameAs":["https://www.linkedin.com/in/benjamin-ehrhardt-545a76a9"]},"publisher":{"@id":BASE+"/#org"},"image":BASE+HERO[0]},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]}
h=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',h,1,flags=re.S)
# ---- hero
h=re.sub(r'(PowerPoint</span>)(<h1)',lambda m:m.group(0),h,1)
h=re.sub(r'(color:rgba\(255,255,255,0\.8\)">)PowerPoint(</span><h1)',r'\g<1>'+CAT.replace('&','&amp;')+r'\2',h,1)
h=re.sub(r'(<h1[^>]*>).*?(</h1>)',lambda m:m.group(1)+html.escape(H1,quote=False)+m.group(2),h,1)
h=h.replace('8. Oktober 2025',DATE_TXT,1).replace('10 Min. Lesezeit',READ,1)
h=re.sub(r'<img src="/img/caddf2e9e2d361f1cfa3a66d23475fca.webp" alt="[^"]*" style="display:block;width:100%;aspect-ratio:16/10',
  '<img src="'+HERO[0]+'" alt="'+HERO[1]+'" style="display:block;width:100%;aspect-ratio:16/10',h,1)
# ---- toc
toc='<p style="margin:0 0 14px;font-size:14px;font-weight:600;color:rgba(27,27,30,0.55)">Inhalt</p>'
for b in BODY:
  if b[0]=='h2':
    t=b[2]; t=t if len(t)<=58 else t[:57]+'…'
    toc+='<a href="#'+b[1]+'">'+html.escape(t,quote=False)+'</a>'
toc+='<a href="#faq">Häufige Fragen</a>'
h=re.sub(r'(<nav class="ad-toc" aria-label="Inhalt">).*?(</nav>)',lambda m:m.group(1)+toc+m.group(2),h,1,flags=re.S)
# ---- body
art_start=h.find('<article')
art_open_end=h.find('>',art_start)+1
author_i=h.find('<div class="ad-author"',art_open_end)
old=h[art_open_end:author_i]
# reuse cta markup from template
cta_tpl=re.search(r'<aside class="ad-cta".*?</aside>',old,re.S).group(0)
faq_item_tpl=re.search(r'<details.*?</details>',old,re.S).group(0)
LI='<li style="display:flex;gap:12px;align-items:baseline;font-size:19px;line-height:1.7"><span aria-hidden="true" style="color:#FF5A1A;font-weight:700;flex:0 0 14px">•</span><span>{}</span></li>'
OLI='<li style="display:flex;gap:12px;align-items:baseline;font-size:19px;line-height:1.7"><span style="color:#FF5A1A;font-weight:700;flex:0 0 22px">{}.</span><span>{}</span></li>'
UL='<ul class="ad-ul" style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px">{}</ul>'
def cta(kind):
  t,s,href,btn,img=CTA[kind]; c=cta_tpl
  c=re.sub(r'(letter-spacing:-0.02em">).*?(</p>)',lambda m:m.group(1)+html.escape(t,quote=False)+m.group(2),c,1)
  c=re.sub(r'(color:rgba\(255,255,255,0.72\)">).*?(</p>)',lambda m:m.group(1)+html.escape(s,quote=False)+m.group(2),c,1)
  c=re.sub(r'<a href="[^"]*" class="btn"','<a href="'+href+'" class="btn"',c,1)
  c=re.sub(r'(align-self:flex-start">)[^<]*',lambda m:m.group(1)+btn,c,1)
  c=re.sub(r'<img src="[^"]*" alt="[^"]*"','<img src="'+img[0]+'" alt="'+img[1]+'"',c,1)
  return c
out='<div class="ad-sum" style="background:#FFFFFF;border-radius:20px;padding:28px 32px;margin-bottom:16px"><p style="margin:0 0 10px;font-size:17px;font-weight:600">Kurz gesagt</p><p style="margin:0;font-size:17px;line-height:1.6;color:rgba(27,27,30,0.8)">'+html.escape(SUMMARY,quote=False)+'</p></div>'
def T(x): return x.replace('&','&amp;').replace('&amp;amp;','&amp;') if '<' not in x else x.replace('L&D','L&amp;D')
for b in BODY:
  k=b[0]
  if k=='p': out+='<p class="ad-p">'+T(b[1])+'</p>'
  elif k=='h2': out+='<h2 id="'+b[1]+'" class="ad-h2">'+T(b[2])+'</h2>'
  elif k=='h3': out+='<h3 class="ad-h3">'+T(b[1])+'</h3>'
  elif k=='ul': out+=UL.format(''.join(LI.format(T(i)) for i in b[1]))
  elif k=='ol': out+=UL.format(''.join(OLI.format(n+1,T(i)) for n,i in enumerate(b[1])))
  elif k=='note': out+='<aside class="ad-note" style="background:#FFFFFF;border-radius:20px;padding:24px 28px;margin:8px 0"><p style="margin:0 0 8px;font-size:15px;font-weight:600;color:#FF5A1A">'+T(b[1])+'</p><p style="margin:0;font-size:19px;line-height:1.6;font-weight:500">'+T(b[2])+'</p></aside>'
  elif k=='cta': out+=cta(b[1])
  elif k=='img': out+='<figure class="ad-img" style="margin:8px 0"><img src="'+b[1]+'" alt="'+b[2]+'" loading="lazy" width="1971" height="1107" style="display:block;width:100%;height:auto;border-radius:16px"><figcaption style="margin-top:10px;font-size:15px;line-height:1.5;color:rgba(27,27,30,0.6)">'+b[3]+'</figcaption></figure>'
out+='<h2 id="faq" class="ad-h2">Häufige Fragen</h2><div class="ad-faq" style="display:flex;flex-direction:column">'
for q,a in FAQ:
  f=faq_item_tpl
  f=re.sub(r'(list-style:none;display:flex;justify-content:space-between;gap:24px">).*?(<span aria-hidden)',lambda m:m.group(1)+html.escape(q,quote=False)+m.group(2),f,1,flags=re.S)
  f=re.sub(r'(margin-top:12px">).*?(</p>)',lambda m:m.group(1)+html.escape(a,quote=False)+m.group(2),f,1,flags=re.S)
  out+=f
out+='</div>'
h=h[:art_open_end]+out+h[author_i:]
# ---- related: keep template's 3 cards but swap first card (it's same page? no) -> replace card linking to folienmaster none; ensure no self link
# replace related cards with folienmaster + aufbau + erstellen
cards=re.findall(r'<a href="[^"]*" class="art-card".*?</a>',h,re.S)
art_idx=open(SITE+'/artikel/index.html',encoding='utf8').read()
new=[]
for u in RELATED:
  m=re.search(r'<a href="'+re.escape(u)+r'" class="art-card".*?</a>',art_idx+h,re.S)
  new.append(m.group(0) if m else None)
if all(new) and len(cards)==3:
  grid_s=h.find(cards[0]); grid_e=h.find(cards[2])+len(cards[2])
  h=h[:grid_s]+''.join(new)+h[grid_e:]
else: print('related kept',[bool(x) for x in new],len(cards))
os.makedirs(SITE+SLUG,exist_ok=True)
open(SITE+SLUG+'/index.html','w',encoding='utf8').write(h)
print('written',len(h))
