import json,re,html
D=json.load(open('pe_articles.json'))
E=lambda x: html.escape(x,quote=False)
IMG={'vertrieb':'b220fc943bc1c71aa5a90409265d9177','produkt':'4bb0830ea601f5cd799d68175fffd711','unternehmen':'5f7631ea076a90994983387607b69e32','master':'caddf2e9e2d361f1cfa3a66d23475fca','upraes':'ae91151012e5e1d1804b7b7bfcee9f4e','aufbau':'83c62245f1dd31ef508fb958d81911c5','erstellen':'363b8011cf10b12b0426c4e5460409ea'}
PAGE={'vertrieb':'ArtikelDetailNeu','produkt':'ArtikelProduktNeu','unternehmen':'ArtikelUnternehmenNeu','master':'ArtikelMasterNeu','upraes':'ArtikelUPraesNeu','aufbau':'ArtikelAufbauNeu','erstellen':'ArtikelErstellenNeu'}
CAT={'vertrieb':'Vertrieb','produkt':'Vertrieb','unternehmen':'Unternehmenspräsentation','master':'PowerPoint','upraes':'Unternehmenspräsentation','aufbau':'Aufbau &amp; Storylining','erstellen':'Aufbau &amp; Storylining'}
TITLE={'vertrieb':'Wie erstellt ihr eine Vertriebspräsentation?','produkt':'Produktpräsentation: euer Hebel für Vertrieb und Markenaufbau','unternehmen':'Unternehmensvorstellung: So stellt ihr euch heute richtig vor','master':'PowerPoint-Folienmaster: eure Basis für professionelle Präsentationen','upraes':'Unternehmenspräsentation: die ersten zehn Minuten','aufbau':'6 Tipps für den perfekten Aufbau einer Präsentation','erstellen':'Präsentation erstellen: Warum sie nicht dort beginnt, wo die meisten anfangen'}
AG=('Ihr wollt es lieber machen lassen?','Wir bauen eure Präsentation mit klarer Logik und starkem Design. Über 15 Jahre Erfahrung, und mit unseren Decks haben Kunden 231,6 Mio. € Kapital eingeworben.')
CTAS={
 'produkt':[('dark','Eure Produktpräsentation soll verkaufen?','Wir bauen Produkt- und Vertriebspräsentationen mit klarer Botschaft und starkem Design. Über 15 Jahre Erfahrung, 231,6 Mio. € Kapital, das Kunden mit unseren Decks eingeworben haben.','Vertriebspräsentationen ansehen','VertriebNeu.dc.html'),('dark2','Euer Team soll das selbst können?','Im Storylining-Training lernt euer Team, Präsentationen von der Kernbotschaft her aufzubauen.','Zum Storylining-Training','KursStoryliningNeu.dc.html')],
 'unternehmen':[('dark',AG[0],AG[1],'Leistungen ansehen','AgenturNeu.dc.html'),('light','Fertige Folien statt bei null anfangen','Holt euch unsere kostenlosen PowerPoint-Vorlagen oder lasst euch einen eigenen Master in eurem Corporate Design bauen.','Kostenlose Vorlagen ansehen','DownloadsNeu.dc.html')],
 'master':[('dark','Euer eigener PowerPoint-Master?','Wir bauen Mastervorlagen und Folienbibliotheken in eurer CI, bereit für Copilot und KI.','Mastervorlagen ansehen','VorlagenNeu.dc.html'),('dark2','Euer Team soll schneller in PowerPoint arbeiten?','In der PowerPoint-Schulung lernt euer Team, sauber und schnell mit eurem Master zu arbeiten.','Zur PowerPoint-Schulung','KursEssentialsNeu.dc.html')],
 'upraes':[('dark',AG[0],AG[1],'Leistungen ansehen','AgenturNeu.dc.html'),('light','Fertige Folien statt bei null anfangen','Holt euch unsere kostenlosen PowerPoint-Vorlagen oder lasst euch einen eigenen Master in eurem Corporate Design bauen.','Kostenlose Vorlagen ansehen','DownloadsNeu.dc.html')],
 'aufbau':[('dark2','Euer Team soll das selbst können?','Im Storylining-Training lernt euer Team, Präsentationen von der Kernbotschaft her aufzubauen, mit echten Folien aus eurem Alltag.','Zum Storylining-Training','KursStoryliningNeu.dc.html'),('light','Alle Trainings im Überblick','Slidewriting, Storylining, Storytelling, PowerPoint Essentials und Präsentieren: modular, inhouse oder online.','Trainings ansehen','TrainingNeu.dc.html')],
 'erstellen':[('dark2','Euer Team soll das selbst können?','Im Storylining-Training lernt euer Team, Präsentationen von der Kernbotschaft her aufzubauen.','Zum Storylining-Training','KursStoryliningNeu.dc.html'),('dark',AG[0],AG[1],'Leistungen ansehen','AgenturNeu.dc.html')],
}
STOP_H=('Empfohlen von','Mehr als schöne Folien','Das könnte euch auch interessieren','Lest auch unsere weiteren')
SKIPBLOCK=('Lernt uns kennen!','Hinterlasst eure Präsentations-Visitenkarte!')
SKIPP=re.compile(r'^(👉|Dann lasst uns reden|Wir freuen uns darauf|Full Name|Email\*|Message\*|I agree|Send Message|Enable JavaScript|Ich benötige|Ich möchte|Ich sehe mir|Ich wähle|Wir benötigen persönliche|Neugierig|Entdeckt unsere|Inhaltliche Empfehlungen|Entdeckt alle)')
FIX=[(r'seit über zehn Jahren','seit über 15 Jahren'),(r'mit seiner jahrzehntelangen Erfahrung','mit über 15 Jahren Erfahrung'),(r'jahrzehntelange','langjährige'),(r'250 Millionen Euro','231,6 Mio. €'),(r'15 Jahren? Erfahrung','15 Jahren Erfahrung')]
def fix(x):
    for a,b in FIX: x=re.sub(a,b,x)
    return x
def parse(v):
    txt=v['txt']; out={'date':'','time':'','blocks':[]}
    k=1
    while k<len(txt) and len(out['blocks'])==0 and k<8:
        t,x=txt[k]
        if re.match(r'^\d{1,2}\. \w+ \d{4}$',x): out['date']=x
        elif re.match(r'^\d+ mins?$',x): out['time']=x.split()[0]
        elif t=='H3' and k<5: pass
        else: break
        k+=1
    skip=False
    while k<len(txt):
        t,x=txt[k]
        if any(x.startswith(s) for s in STOP_H): break
        if t=='H2':
            skip = x in SKIPBLOCK
            if not skip: out['blocks'].append(('h2',fix(x)))
        elif skip: pass
        elif t in('H3','H4'): out['blocks'].append(('h3',fix(x)))
        elif t=='P' and not SKIPP.match(x): out['blocks'].append(('p',fix(x)))
        elif t=='LI' and not SKIPP.match(x): out['blocks'].append(('li',fix(x)))
        k+=1
    return out
arrow='<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" stroke="#FFFFFF" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
def btn(l,h): return f'<a href="{h}" class="btn" style="height:52px;box-sizing:border-box;display:inline-flex;align-items:center;gap:16px;background:#FF5A1A;color:#FFFFFF;text-decoration:none;font-size:16px;font-weight:600;border-radius:999px;padding:0 6px 0 24px;align-self:flex-start">{l}<span class="btn-chip" style="width:40px;height:40px;border-radius:50%;background:#1B1B1E;display:flex;align-items:center;justify-content:center">{arrow}</span></a>'
def cta(kind,t,d,l,h,img):
    if kind=='light':
        return f'<aside class="ad-cta" style="background:#FFFFFF;border-radius:20px;padding:32px;display:flex;flex-direction:column;gap:14px;margin:16px 0"><p style="margin:0;font-size:24px;line-height:1.2;font-weight:500;letter-spacing:-0.02em">{t}</p><p style="margin:0 0 6px;font-size:16px;line-height:1.55;color:rgba(27,27,30,0.7)">{d}</p>{btn(l,h)}</aside>'
    pic=f'<img src="/_blob/{img}" alt="" loading="lazy" style="display:block;width:100%;height:100%;object-fit:cover;border-radius:14px">' if kind=='dark' else ''
    return (f'<aside class="ad-cta" style="background:#1B1B1E;color:#FFFFFF;border-radius:20px;padding:12px;display:grid;grid-template-columns:{"1fr 200px" if pic else "1fr"};gap:24px;margin:16px 0"><div style="padding:24px 20px 24px 24px;display:flex;flex-direction:column;gap:14px"><p style="margin:0;font-size:24px;line-height:1.2;font-weight:500;letter-spacing:-0.02em">{t}</p><p style="margin:0 0 6px;font-size:16px;line-height:1.55;color:rgba(255,255,255,0.72)">{d}</p>{btn(l,h)}</div>{pic}</aside>')
def slug(x): return re.sub(r'[^a-z0-9]+','-',x.lower().replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')).strip('-')[:40]
MONTH={'Januar':'Januar'}
def build(key, base):
    v=D[key]; p=parse(v); bl=p['blocks']
    h2s=[i for i,(t,x) in enumerate(bl) if t=='h2']
    use_h3 = len(h2s)<4
    toc=[]; html_parts=[]; ids=set()
    # CTA insertion points
    secs=[i for i,(t,x) in enumerate(bl) if t=='h2' or (use_h3 and t=='h3')]
    ins={}
    if len(secs)>=3: ins[secs[min(2,len(secs)-1)]]=0; ins[secs[max(3,int(len(secs)*0.7))] if len(secs)>4 else secs[-1]]=1
    faq=[]
    li_buf=[]
    def flush():
        if li_buf: html_parts.append('<ul class="ad-ul">'+''.join(f'<li>{E(x)}</li>' for x in li_buf)+'</ul>'); li_buf.clear()
    for i,(t,x) in enumerate(bl):
        if t!='li': flush()
        if i in ins:
            c=CTAS[key][ins[i]]; html_parts.append(cta(*c,IMG[key]))
        if t=='h2' or (t=='h3' and use_h3):
            sid=slug(x); 
            while sid in ids: sid+='-x'
            ids.add(sid); toc.append((sid,x))
            tag='h2' if t=='h2' else 'h2'
            html_parts.append(f'<{tag} id="{sid}" class="ad-h2">{E(x)}</{tag}>')
            if x.endswith('?'):
                nxt=next((y for tt,y in bl[i+1:i+3] if tt=='p'),None)
                if nxt and len(faq)<3: faq.append((x,nxt))
        elif t=='h3': html_parts.append(f'<h3 class="ad-h3">{E(x)}</h3>')
        elif t=='p': html_parts.append(f'<p class="ad-p">{E(x)}</p>')
        elif t=='li':
            m=re.match(r'^([^:]{3,60}):\s*(.*)$',x)
            li_buf.append(x)
    flush()
    if faq:
        toc.append(('faq','Häufige Fragen'))
        html_parts.append('<h2 id="faq" class="ad-h2">Häufige Fragen</h2><div class="ad-faq" style="display:flex;flex-direction:column">'+''.join(f'<details style="border-top:1px solid rgba(27,27,30,0.14);padding:20px 0"><summary style="cursor:pointer;font-size:19px;font-weight:500;list-style:none;display:flex;justify-content:space-between;gap:24px">{E(q)}<span aria-hidden="true" style="color:#FF5A1A">+</span></summary><p class="ad-p" style="margin-top:12px">{E(a)}</p></details>' for q,a in faq)+'</div>')
    summ=f'<div class="ad-sum" style="background:#FFFFFF;border-radius:20px;padding:28px 32px;margin-bottom:16px"><p style="margin:0 0 10px;font-size:17px;font-weight:600">Kurz gesagt</p><p style="margin:0;font-size:17px;line-height:1.6;color:rgba(27,27,30,0.8)">{E(fix(v["desc"]))}</p></div>'
    author='<div class="ad-author" style="margin-top:40px;background:#FFFFFF;border-radius:20px;padding:24px;display:flex;gap:20px;align-items:center"><img src="/_blob/b8e0b04828219323fd62ce5b547dce35" alt="Benjamin Ehrhardt" loading="lazy" style="width:72px;height:72px;border-radius:50%;object-fit:cover;object-position:52% 18%;flex:0 0 72px"><div style="display:flex;flex-direction:column;gap:4px"><span style="font-size:17px;font-weight:600">Benjamin Ehrhardt</span><span style="font-size:15px;line-height:1.5;color:rgba(27,27,30,0.65)">Gründer von Pitch Experts. Seit über 15 Jahren baut er Präsentationen für Beratungen, Banken und Unternehmen und trainiert Teams darin.</span></div></div>'
    toc_html='<nav class="ad-toc" aria-label="Inhalt"><p style="margin:0 0 14px;font-size:14px;font-weight:600;color:rgba(27,27,30,0.55)">Inhalt</p>'+''.join(f'<a href="#{i}">{E(t if len(t)<60 else t[:57]+"…")}</a>' for i,t in toc[:9])+'</nav>'
    meta=' · '.join(['Benjamin Ehrhardt']+[x for x in [p['date'], (p['time']+' Min. Lesezeit') if p['time'] else ''] if x])
    hero=('<section style="position:relative;background:#1B1B1E;color:#FFFFFF;overflow:hidden"><div class="ad-hero" style="max-width:1360px;margin:0 auto;padding:170px 40px 96px;box-sizing:border-box;display:grid;grid-template-columns:6fr 5fr;gap:64px;align-items:center">'
      '<div style="display:flex;flex-direction:column;align-items:flex-start;gap:24px"><a href="ArtikelNeu.dc.html" style="font-size:15px;color:rgba(255,255,255,0.65);text-decoration:none">← Alle Artikel</a>'
      f'<span style="display:inline-flex;align-items:center;height:30px;padding:0 12px;border-radius:999px;border:1px solid rgba(255,255,255,0.25);font-size:14px;color:rgba(255,255,255,0.8)">{CAT[key]}</span>'
      f'<h1 style="margin:0;font-size:56px;line-height:1.05;font-weight:500;letter-spacing:-0.04em">{E(TITLE[key])}</h1>'
      f'<div style="font-size:15px;color:rgba(255,255,255,0.65)">{meta.replace(" · "," <span aria-hidden=true>·</span> ")}</div></div>'
      f'<img src="/_blob/{IMG[key]}" alt="" style="display:block;width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:20px"></div></section>')
    main=('<section class="rs" style="padding:96px 0 120px;background:#F3F3E9;color:#1B1B1E"><div class="ad-wrap" style="max-width:1360px;margin:0 auto;padding:0 40px;box-sizing:border-box;display:grid;grid-template-columns:260px minmax(0,760px);gap:96px;justify-content:center;align-items:start">'
      '<div class="ad-side" style="position:sticky;top:120px;display:flex;flex-direction:column;gap:32px">'+toc_html+'</div>'
      '<article style="display:flex;flex-direction:column;gap:22px;min-width:0">'+summ+''.join(html_parts)+author+'</article></div></section>')
    order=['vertrieb','produkt','unternehmen','master','upraes','aufbau','erstellen']
    i=order.index(key); rel=[order[(i+k)%7] for k in (1,2,3)]
    related=('<section class="rs" style="padding:112px 0 140px;background:#EAEADF;color:#1B1B1E"><div style="max-width:1360px;margin:0 auto;padding:0 40px;box-sizing:border-box;display:flex;flex-direction:column;gap:48px"><div style="display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap"><h2 style="margin:0;font-size:48px;line-height:1.1;font-weight:500;letter-spacing:-0.03em">Weitere Artikel</h2><a href="ArtikelNeu.dc.html" class="btn-ghost" style="height:52px;box-sizing:border-box;display:inline-flex;align-items:center;border:1.5px solid #1B1B1E;color:#1B1B1E;text-decoration:none;font-size:16px;font-weight:600;border-radius:999px;padding:0 24px">Alle Artikel</a></div>'
      '<div class="art-grid" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px">'+''.join(f'<a href="{PAGE[r]}.dc.html" class="art-card" style="text-decoration:none;color:#1B1B1E;display:flex;flex-direction:column;gap:16px"><div style="border-radius:16px;overflow:hidden"><img src="/_blob/{IMG[r]}" alt="" loading="lazy" style="display:block;width:100%;aspect-ratio:16/10;object-fit:cover"></div><span style="font-size:14px;color:rgba(27,27,30,0.6)">{CAT[r]}</span><h3 style="margin:0;font-size:22px;line-height:1.25;font-weight:500;letter-spacing:-0.02em">{E(TITLE[r])}</h3></a>' for r in rel)+'</div></div></section>')
    a=base.find('<section style="position:relative;background:#1B1B1E;color:#FFFFFF;overflow:hidden"><div class="ad-hero"')
    j=base.find('Lasst uns über eure Präsentation sprechen'); b=base.rfind('<section',0,j)
    assert a>0 and b>a
    return base[:a]+hero+main+related+base[b:], len(toc), len(faq), sum(1 for t,_ in bl if t=='p')
if __name__=='__main__':
    base=open('/home/claude/live21/ArtikelDetailNeu.dc.html').read()
    if '.ad-ul{' not in base:
        base=base.replace('<style>\n','<style>\n.ad-ul{margin:0;padding-left:22px;display:flex;flex-direction:column;gap:10px;font-size:18px;line-height:1.65}\n',1)
    open('/home/claude/live21/ArtikelDetailNeu.dc.html','w').write(base)
    for k in ['produkt','unternehmen','master','upraes','aufbau','erstellen']:
        out,nt,nf,np=build(k,base); open(f'/home/claude/live21/{PAGE[k]}.dc.html','w').write(out); print(k,PAGE[k],'toc',nt,'faq',nf,'p',np)
