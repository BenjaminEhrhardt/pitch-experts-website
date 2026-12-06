import re,glob
D='/home/claude/live21/'
R=[('Folien-Mockup {{uc.name}}','Slide mockup {{uc.name}}'),('Bildplatzhalter: Porträt {{t.name}}','Image placeholder: portrait {{t.name}}'),('Bildplatzhalter: {{uc.name}} Mockup','Image placeholder: {{uc.name}} mockup'),('Bildplatzhalter: {{c.name}} Mockup','Image placeholder: {{c.name}} mockup'),('aria-label="Nächste Folie"','aria-label="Next slide"'),('aria-label="Vorherige Folie"','aria-label="Previous slide"'),('alt="Folie vergrößert"','alt="Enlarged slide"'),('aria-label="Schließen"','aria-label="Close"'),
   ('>1.000+<','>1,000+<'),('>9,4 / 10<','>9.4 / 10<'),('>9,5 / 10<','>9.5 / 10<'),('>98 %<','>98%<'),('399 €','€399'),('498 €','€498'),('649 €','€649'),('249 €','€249'),('500.000 €','€500,000'),('>Luxemburg<','>Luxembourg<'),("label: on ? 'empfohlen' : 'nicht im Fokus'","label: on ? 'recommended' : 'not a focus'"),('aria-label="Karte der Stationen"','aria-label="Map of the journey"')]
for f in glob.glob(D+'*EN.dc.html'):
    s=open(f).read();o=s
    for a,b in R: s=s.replace(a,b)
    s=s.replace('Let’s talk about your <span style="color:#FF5A1A">Training</span> .','Let’s talk about your <span style="color:#FF5A1A">training</span>.')
    if s!=o: open(f,'w').write(s)
# nav flags in EN
f=D+'NavEN.dc.html'; s=open(f).read()
s=s.replace('aria-label="Deutsch" title="Deutsch" style="display:block;line-height:0;opacity:1"','aria-label="Deutsch" title="Deutsch" style="display:block;line-height:0;opacity:.6"')
s=s.replace('aria-label="English" title="English" style="display:block;line-height:0;opacity:.6"','aria-label="English" title="English" style="display:block;line-height:0;opacity:1"')
open(f,'w').write(s)
# strategy svg
M={'Strategie':'Strategy','Markt':'Market','Angebot':'Offering','Vertrieb':'Sales','Größe':'Size','Wettbewerb':'Competition','Produkt':'Product','Preis':'Price','Kanäle':'Channels','Ebene 1 – Ebene 2 – Ebene 3':'Level 1 – Level 2 – Level 3','Umsatz':'Revenue','Marge':'Margin','Zielerreichung':'Target achievement','3,4 Mio.':'3.4m','aktive Nutzer':'active users','7 von 10 Kunden empfehlen uns weiter':'7 out of 10 customers recommend us','Aktivität nach Tag und Uhrzeit':'Activity by day and time','Mo':'Mon','Di':'Tue','Mi':'Wed','Do':'Thu','Fr':'Fri','Sa':'Sat','Uhr':'h','niedrig':'low','hoch':'high','Singapur':'Singapore','Europa':'Europe','Nordamerika':'North America','Rest der Welt':'Rest of world','Umsatz nach Region':'Revenue by region'}
f=D+'StrategieEN.dc.html'; s=open(f).read()
s=re.sub(r'<svg.*?</svg>',lambda sv: re.sub(r'>([^<>]*[A-Za-zÄÖÜäöü]{2}[^<>]*)<',lambda m:'>'+M.get(m.group(1).strip(),m.group(1))+'<',sv.group(0)),s,flags=re.S)
open(f,'w').write(s)
f=D+'VorlagenEN.dc.html'; s=open(f).read()
s=s.replace('line-height:1.0">PowerPoint templates</span>','line-height:1.0">templates</span>')
open(f,'w').write(s)
import json,html as _h
_segs=json.load(open('/home/claude/tr/segs.json'));_T=json.load(open('/home/claude/tr/T.json'))
_ids={k:i for i,(k,pp) in enumerate(_segs)}
WHO={"Für Beraterinnen und Berater, Strategieteams und interne Inhouse-Consultants.":"For consultants, strategy teams and in-house consulting units.",
"Für Change-Verantwortliche, Beratung und Geschäftsführung.":"For change leads, consultants and management.",
"Für Finance-Teams, CFOs und alle, die Ergebnisse an Vorstand oder Investoren berichten.":"For finance teams, CFOs and anyone who reports results to the board or to investors.",
"Für Geschäftsführung, Teamleads und alle, die mit OKRs arbeiten.":"For management, team leads and anyone who works with OKRs.",
"Für HR-Teams und Führungskräfte, die Personalthemen intern präsentieren.":"For HR teams and managers who present people topics internally.",
"Für Projektleitung, Operations und Beratung.":"For project leads, operations and consulting.",
"Für Projektmanagement, PMO und alle, die Zeitpläne abstimmen.":"For project management, PMOs and anyone who has to agree on timelines.",
"Für alle, die regelmäßig Zahlen präsentieren: Controlling, Vertrieb, Management-Reports.":"For anyone who presents numbers regularly: controlling, sales, management reports."}
def _d(m):
    v=m.group(2)
    if m.group(1)=='data-who' and v in WHO: return 'data-who="'+WHO[v]+'"'
    i=_ids.get(v,_ids.get(_h.unescape(v)))
    if i is not None and str(i) in _T: return m.group(1)+'="'+_h.unescape(_T[str(i)]).replace('&','&amp;').replace('"','&quot;')+'"'
    return m.group(0)
for f in glob.glob(D+'*EN.dc.html'):
    s=open(f).read();o=s
    s=re.sub(r'\b(data-desc|data-who)="([^"]*)"',_d,s)
    s=s.replace('alt="{{c.t}} Trainingsbox"','alt="{{c.t}} training box"').replace("t: 'KI'","t: 'AI'").replace("k:'KI'","k:'AI'")
    if s!=o: open(f,'w').write(s)
f=D+'AgenturEN.dc.html'; s=open(f).read()
s=s.replace('<span class="h-in" style="display:block">Deal-winning</span><span class="h-reveal" style="display:block;color:#FF5A1A;white-space:nowrap','<span class="h-in" style="display:block;color:#FF5A1A">Deal-winning</span><span class="h-reveal" style="display:block;white-space:nowrap')
open(f,'w').write(s)
print('postfix ok')

# EN-Seiten verlinken die englische Datenschutzerklärung
for f in glob.glob(D+'*EN.dc.html'):
    t=open(f).read();u=t.replace('DatenschutzNeu.dc.html','DatenschutzEN.dc.html').replace('TeilnahmeNeu.dc.html','TeilnahmeEN.dc.html')
    if u!=t: open(f,'w').write(u)

# Kurs-Chips: Sprache auf Englisch benennen (Nav-Label "Deutsch" bleibt)
import glob as _g
for _f in _g.glob(D+'Kurs*EN.dc.html'):
    _s=open(_f).read(); _o=_s.replace('padding: 8px 14px">Deutsch</span>','padding: 8px 14px">German</span>').replace('padding:8px 14px">Deutsch</span>','padding:8px 14px">German</span>')
    if _s!=_o: open(_f,'w').write(_o)

# Importierte EN-Artikel (Framer): deutsche Reste im Kontaktblock und in der Leiste unten
for _f in _g.glob(D+'Imp*EN.dc.html'):
    _s=open(_f).read(); _o=_s
    _o=_o.replace('Lasst uns über eure <span style="color:#FF5A1A">Präsentation</span> .','Let’s talk about your <span style="color:#FF5A1A">presentation</span>.')
    _o=_o.replace('>Ihr wollt das nicht alles selbst machen?<','>Would you rather have it built for you?<').replace('>Wir unterstützen euch mit Story, Design und Training.<','>We help with story, design and training.<')
    if _o!=_s: open(_f,'w').write(_o)
_f=D+'UseCaseMetycleVertriebEN.dc.html'; _s=open(_f).read(); _o=_s.replace('Artefakt</a> , with whom','Artefakt</a>, with whom')
if _o!=_s: open(_f,'w').write(_o)
for _f in _g.glob(D+'Imp*EN.dc.html'):
    _s=open(_f).read(); _o=_s.replace('text-underline-offset:3px">Case studies</a>','text-underline-offset:3px">work</a>')
    if _o!=_s: open(_f,'w').write(_o)
