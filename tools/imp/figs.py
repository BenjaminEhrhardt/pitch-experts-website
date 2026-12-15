# Setzt eigene Bilder in den Fließtext der importierten Seiten (vor die 2. und eine spätere H2). Wiederholbar.
import json,re,glob,os
L='/home/claude/live21/'
AM=json.load(open('/home/claude/build/altmap.json')); PA=json.load(open('/home/claude/imp/photo_alts.json'))
ALT={h:(v.get('de'),v.get('en')) for h,v in AM.items()}; ALT.update({h:tuple(v) for h,v in PA.items()})
def H(p):
    c=[h for h in ALT if h.startswith(p)]; assert len(c)==1,(p,c); return c[0]
PH=[H(x) for x in 'a4d6d04f bcf1fbdb d5dc0550 04a3d12c 86155d28 9ac3d7c8 e6fe13e7 71003e1c 6888f102 a0f69fc1 4efbb2a5 9effd785'.split()]
SL=lambda *xs:[H(x) for x in xs]
PLAN={ # Schlüssel -> Bilder
 'ImpPoPowerpointAgenturBerlin':SL('9c00ae','5c6fe6b7'),'ImpPoHamburg':SL('47768b','91273cc6'),'ImpPoMunchen':SL('8070b5','d99c6fb2'),'ImpPoKoln':SL('5673c8','3cdb8001'),
 'ImpPoKommunikationsmodelle':SL('0be127','28e0cf'),'ImpPoMusterfolienPowerpoint':SL('ad52db','4dbe6c'),
 'ImpPrInhousePraesentationstraining':SL('3a3a2c3e','bcf1fbdb'),'ImpPrEnglisch':SL('d5dc0550','f2832752'),
 'ImpEnPiHowToBuildAModernBusinessPlaybook':SL('5673c8','0be127'),'ImpEnPiWhyYouNeedAPitchDeckDesignAgency':SL('ff0eca','9c00ae'),
 'ImpEnPiExecutiveSummaryExample':SL('f66c92','cf2821'),'ImpEnPiAirbnbPitchDeck':SL('4dbe6c','66f9d9'),'ImpEnPiUberPitchDeck':SL('75576d','c899c0'),
 'ImpEnPiWhatIsAPitchDeck':SL('74f80a','cf2821'),'ImpEnPiProductPresentation':SL('8070b5','66f9d9'),
}
SLIDE=re.compile(r'^(Folie aus|Slide from)')
def cap(a,en):
    a=a.replace('Folie aus der Pitch-Deck-Vorlage:','Aus unserer Pitch-Deck-Vorlage:').replace('Slide from the pitch deck template:','From our pitch deck template:')
    a=a.replace('Folie aus der Diagramm-Vorlage für PowerPoint:','Aus unserer Diagramm-Vorlage:').replace('Folie aus dem Playbook für Blue Energy Consulting:','Aus dem Playbook für Blue Energy Consulting:').replace('Slide from the playbook for Blue Energy Consulting:','From the playbook for Blue Energy Consulting:')
    return a
n=0; i=0
for f in sorted(glob.glob(L+'Imp*.dc.html')):
    k=os.path.basename(f).replace('.dc.html',''); 
    if 'Impressum' in k: continue
    en=k.endswith('EN'); key=re.sub(r'(Neu|EN)$','',k)
    s=open(f).read(); s=re.sub(r'<figure class="ad-img".*?</figure>','',s,flags=re.S)
    hero=re.search(r'/_blob/([0-9a-f]+)',s).group(1)
    imgs=PLAN.get(key)
    if not imgs: imgs=[PH[(2*i)%len(PH)],PH[(2*i+1)%len(PH)]]; i+=1
    imgs=[h for h in imgs if h!=hero]
    hs=[m.start() for m in re.finditer(r'<h2 id="[^"]*" class="ad-h2"',s)]
    if hs and 'id="faq"' in s[hs[-1]:hs[-1]+40]: hs=hs[:-1]
    pos=[]
    if len(hs)>=2: pos.append(hs[1])
    if len(hs)>=5 and len(imgs)>1: pos.append(hs[max(3,round(len(hs)*0.65))] if max(3,round(len(hs)*0.65))<len(hs) else hs[-1])
    for p,h in sorted(zip(pos,imgs),reverse=True):
        a=ALT[h][1 if en else 0]; assert a,(k,h)
        slide=bool(SLIDE.match(a)); a2=a.replace('"','&quot;')
        from PIL import Image as _I
        _w,_h=_I.open('/home/claude/build/assets_img/'+h+'.webp').size; _r=_w/_h
        if slide and abs(_r-16/9)<0.02: st='display:block;width:100%;border-radius:16px;aspect-ratio:16/9;object-fit:cover;border:1px solid rgba(27,27,30,0.08)'
        elif (not slide) and 1.45<=_r<=1.65 or (not slide and _r<0.8): st='display:block;width:100%;border-radius:16px;aspect-ratio:16/10;object-fit:cover'
        else: st='display:block;width:100%;height:auto;border-radius:16px'+(';max-width:520px;margin:0 auto' if _r<1 else '')  # ganze Folie/Collage zeigen, nie beschneiden
        fc='<figcaption style="margin-top:10px;font-size:14px;line-height:1.4;color:rgba(27,27,30,0.6)">'+cap(a,en)+'</figcaption>' if slide else ''
        fig='<figure class="ad-img" style="margin:24px 0 0"><img src="/_blob/'+h+'" alt="'+a2+'" loading="lazy" style="'+st+'">'+fc+'</figure>'
        s=s[:p]+fig+s[p:]; n+=1
    open(f,'w').write(s)
print('Bilder gesetzt',n)
