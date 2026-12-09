# Erzeugt static/_redirects aus der URL-Karte. Ziel fehlt noch -> vorläufig 302 auf die nächste bestehende Seite.
import os,sys
R='/home/claude/build/site'; P='/praesentationstraining/'; A='/powerpoint-agentur/'; V='/powerpoint-vorlagen/'
EP='/en/presentation-training/'; ED='/en/pitch-deck-design-agency/'
ex=lambda u: os.path.exists(R+u.rstrip('/')+'/index.html')
M={}  # Ziel -> Quellen
def add(t,*src): M.setdefault(t,[]).extend(src)
p=lambda *xs:[P+x for x in xs]; a=lambda *xs:[A+x for x in xs]
add(P+'praesentationstraining-munchen',*p('presentation-training-munich','praesentationstraining-munchen-warum-es-hier-anders-ist-zu-praesentieren','praesentationsseminar-munchen','praesentationsseminar-muenchen-wissen-kompetenz','muenchen-kommunikation-erleben','komplexe-inhalte-in-muenchen-meistern','muenchen-flexibilitaet','praesentationstraining-in-muenchen-die-geschichte-einer-praesentation','muenchen','praesentationstraining-in-muenchen-die-kunst-zu-ueberzeugen','muenchen-trainingsmodule-auswaehlen','muenchen-businesskultur','rhetorik-seminar/muenchen-flexibilitaet','rhetorik-seminar/komplexe-inhalte-in-muenchen-meistern'))
add(P+'praesentationstraining-hamburg',*p('hamburg','hamburg-im-gedaechtnis-bleiben','praesentationstraining-hamburg-verbindung-schaffen'))
add(P+'inhouse-praesentationstraining',*p('frankfurt','praesentationstraining-berlin','schweiz','hannover','berlin-identitaet','stuttgart','praesentieren-in-frankfurt','berlin','dusseldorf','frankfurt-entscheidung','bremen','frankfurt-kommunikation-erleben','praesentationstraining-berlin-fuer-unternehmen','berlin-rhetorik','praesentationstraining-bremen','rhetorik-training-frankfurt','praesentationstraining-in-frankfurt-wo-praesentationen-den-unterschied-machen','unverwechselbar-praesentieren-in-dusseldorf','professionell-praesentieren-in-stuttgart','die-kunst-der-relevanz-in-hannover','rhetorik-seminar/unverwechselbar-praesentieren-in-dusseldorf','rhetorik-seminar/praesentationstraining-in-frankfurt-wo-praesentationen-den-unterschied-machen','rhetorik-seminar/praesentieren-in-frankfurt','rhetorik-seminar/hannover'))
add(P+'englisch',*p('praesentationstraining-englisch','praesentieren-auf-englisch','praesentation-auf-englisch','englisch-praesentation','englische-praesentationsformulierungen','englisch-praesentation-qa','rhetorik-seminar/praesentieren-auf-englisch'))
add(P+'storytelling-workshop',*p('storytelling','storytelling-seminar','storytelling-training','digital-storytelling','katharsis','rhetorik-seminar/storytelling-training'))
add(P+'wien',*p('praesentationstraining-in-oesterreich','die-kultur-des-konsenses-in-wien','rhetorik-seminar/die-kultur-des-konsenses-in-wien'))
add(P+'inhouse-praesentationstraining',*p('praesentationstraining-fur-fuhrungskraefte','praesentationstraining-fur-geschaeftsfuehrer','fuehrungskraefte-seminare','fur-fuehrungskraefte','fur-fuhrungskraefte'))
add(P+'wie-man-eine-praesentation-haelt',*p('rhetorik-kurs','rhetorikseminare','rhetoriktraining','rhetoriktrainer','rhetorik-seminar'))
add(P+'powerpoint-schulung',*p('powerpoint-kurs','powerpoint-schulung-eine-fallstudie-aus-der-praxis','powerpoint-seminar','praesentationstechniken-powerpoint-essentials','powerpoint-kurs-wenn-eine-praesentation-mehr-ist-als-nur-powerpoint','praesentationstechniken-powerpoint-essentials-wenn-software-beherrschung-zum-wettbewerbsvorteil-wird'))
add(P+'wie-man-eine-praesentation-haelt',*p('angst-vor-praesentation','praesentation-halten-unerwartete-situationen'))
add('/praesentationstraining',*p('fragen-antworten','kommunikationstraining','fur-teams','praesentationstraining-was-wirklich-zaehlt','praesentation-die-funktioniert','praesentation-seminar','optimale-praesentation','was-macht-eine-praesentation-optimal','seminar','die-uralte-technologie-des-mitdenkens','warum-ihr-ein-praesentationstraining-braucht','von-der-praesentation-zur-kompetenz','praesentation-praesenz','praesentationstrainer-kompetenzen','praesentationstraining-universelle-kompetenz','gute-praesentation','die-evolution-zur-kernkompetenz','vom-schnellen-template-bis-zum-nachhaltigen-praesentationstraining','von-der-praesentation-zur','praesentationstraining-fragen-anders-stellen','die-wiederentdeckung-eines-handwerks','technik-wird-kompetenz','praesentation','kunst-des-richtigen-masses','rhetorik-seminar/praesentation-seminar','rhetorik-seminar/die-uralte-technologie-des-mitdenkens','rhetorik-seminar/seminar','rhetorik-seminar/technik-wird-kompetenz','rhetorik-seminar/kunst-des-richtigen-masses','rhetorik-seminar/die-evolution-zur-kernkompetenz'))
add(P+'praesentationstechniken',*p('praesentationstechniken-7-1-geheimnisse-mit-denen-ihr-jedes-publikum-begeistert','praesentationstechniken-im-berufsalltag','praesentationstechniken-seminar','praesentationstechnik-mehr-als-tricks','rhetorik-seminar/praesentationstechniken-7-1-geheimnisse-mit-denen-ihr-jedes-publikum-begeistert'))
add(P+'10-rhetorische-mittel-fur-eure-praesentation',*p('was-ist-rhetorik','rhetorische-frage','was-ist-eine-rhetorische-frage','rhetorik-und-praesentationstraining','rhetorischer-vertrag','rhetorik-verbessern','rhetorik-seminar/rhetorik-und-praesentationstraining'))
add(P+'koln',*p('rhetorikseminar-koeln-vier-wirkungen','die-kunst-der-resonanz-in-koeln','praesentationstraining-koeln-perspektiven'))
add(P+'slidewriting',*p('praesentationstechniken-die-kunst-des-slidewritings','rhetorik-seminar/praesentationstechniken-die-kunst-des-slidewritings'))
add(P+'online-praesentieren',P+'virtuelles-praesentationstraining'); add(P+'inhouse-praesentationstraining',P+'vertriebstraining'); add(P+'storylining',P+'storylining-mit-rhetorischen-fragen'); add(P+'inhouse-praesentationstraining',P+'praesentationscoaching')
add(P+'6-tipps-fur-den-perfekten-aufbau-einer-praesentation',*p('business-praesentationen-planen','business-praesentation-vorbereiten'))
add(EP+'presentation-techniques-training',*p('presentation-techniques','presentation-techniques-7-secrets-to-wow-any-audience','presentation-techniques-the-art-of-powerful-slidewriting','presentation-techniques-seminar','presentation-techniques-how-to-master-powerpoint-essentials'),'/presentation-training/presentation-techniques-training')
add('/en/presentation-training',*p('presentation-skills-essential-tips','public-presentation-tips','real-presentation-techniques','the-art-of-modern-presenting','how-to-improve-presentation-skills','presentation-on-presentations','rhetorik-seminar/the-art-of-modern-presenting'),EP+'presentation-skills-course',EP+'how-can-presentation-training-help-you',EP+'presentation-skills-training',EP+'why-you-need-a-presentation-training')
add(A+'unternehmensvorstellung-so-stellt-ihr-euch-heute-richtig-vor',*a('firmenvorstellung','unternehmensvorstellung','unternehmensvorstellung-so-stellt-ihr-euch-richtig-vor','unternehmensvorstellung-so-stellt-iht-euch-heute-richtig-vor'))
add(V+'objectives-and-key-results',A+'objectives-key-results-eine-praesentationsvorlage-fur-strategische-klarheit'); add(V+'hr-management',A+'hr-management-vorlagen-moderne-kommunikation')
add('/powerpoint-vorlagen',A+'praesentationsvorlagen-das-fundament-fur-erstklassige-kommunikation',V+'wie-nutzt-ihr-eine-powerpoint-vorlage-perfekt',V+'was-eine-gute-vorlage-ausmacht')
add(A+'leitfaden-fuer-unternehmenspraesentation',*a('unternehmenspraesentation','unternehmenspraesentation-struktur-design-vorlagen','unternehmenspraesentation-online'))
add('/investorpraesentation',*a('wie-baut-man-ein-pitch-deck-auf','was-ist-ein-pitch','pitch-deutsch','pitch-praesentation','elevator-presentation-gespraech','pitch','pitch-deck','pitch-balanceakt-wenn-story-und-business-ihren-rhythmus-finden','was-ist-ein-pitch-deck','elevator-presentation-kompetenz','elevator-pitch','elevator-pitch-was-man-heute-nicht-mehr-im-aufzug-erzaehlt','was-macht-einen-pitch-aus','pitch-business-kommunikation'))
add(A+'praesentation-erstellen',*a('gliederung-einer-praesentation','praesentationstool','powerpoint-praesentation','powerpoint-praesentation-als-business-sprache'))
add(A+'produktpraesentation',A+'die-neuen-regeln-der-produktpraesentation')
add('/powerpoint-agentur',*a('unternehmenspraesentation-im-zeitalter-der-ki','warum-ihr-eine-powerpoint-agentur-braucht','unternehmenspraesentation-erstellen-lassen-warum-es-sich-lohnt','frankfurt','bielefeld','agentur-fur-powerpoint-praesentationen','warum-ihr-eine-praesentationsagentur-braucht','praesentation-ai','pitch-deck-erstellen-lassen-leitfaden','bremen','unternehmenspraesentation-erstellen-lassen-warum-es-lohnt'))
add(V+'change-management',A+'change-management-wie-ihr-wandel-in-einen-gesch%C3%A4ftsvorteil-verwandelt',A+'change-management-wie-ihr-wandel-in-einen-geschaeftsvorteil-verwandelt')
add(A+'powerpoint-folienmaster',*a('corporate-identity','canva-alternative','powerpoint-designs'))
add(A+'wie-erstellt-ihr-eine-vertriebspraesentation',A+'warum-braucht-man-eine-vertriebspraesentation')
add(V+'prozessdiagramm',A+'prozessdiagramm-vorlagen-in-business-praesentationen',A+'pitch-vorbereiten-entscheidungsprozess'); add(V+'gantt-diagramm',A+'gantt-diagramm-vorlagen-der-visuelle-fahrplan-zum-projekterfolg')
add('/vertriebspraesentationen','/vertriebspraesentationen%E2%80%8B')
for s in ['uber-pitch-deck','airbnb-pitch-deck','how-to-build-a-modern-business-playbook','product-presentation','why-you-need-a-pitch-deck-design-agency','executive-summary-example','what-is-a-pitch-deck']: add(ED+s,'/pitch-deck-design-agency/'+s)
add(ED+'product-presentation','/pitch-deck-design-agency/the-new-rules-of-product-presentation',ED+'the-new-rules-of-product-presentation')
add(ED+'what-is-a-pitch-deck',*['/pitch-deck-design-agency/'+s for s in('how-to-make-a-pitch-deck','pitch-deck','pitch-deck-agency')],*[ED+s for s in('how-to-make-a-pitch-deck','pitch-deck','pitch-deck-agency')])
for s in ['public-speaking-course','how-to-give-a-great-presentation','rhetorical-question','storytelling-workshop','presentation-skills']: add(EP+s,'/presentation-training/'+s)
add('/en/presentation-agency',*[ED+s for s in('how-to-create-a-sales-pitch','how-to-write-a-sales-pitch','presentation-design-agency','venn-diagram','presentation-tools','powerpoint-designs','corporate-presentation')])
add('/en/presentation-templates','/en/presentation-templates/canva-alternatives','/en/presentation-templates/how-to-use-a-presentation-template-perfectly')
KEEP_MISSING=[A+'powerpoint-agentur-berlin',A+'hamburg',A+'munchen',A+'koln',V+'kommunikationsmodelle',V+'musterfolien-powerpoint',P+'10-rhetorische-mittel-fur-eure-praesentation',P+'praesentationstraining-hamburg',P+'praesentationstraining-munchen',P+'wie-man-eine-praesentation-haelt',P+'wien',P+'koln',P+'praesentationstechniken',P+'englisch',P+'inhouse-praesentationstraining',EP+'rhetorical-question',EP+'how-to-give-a-great-presentation',EP+'presentation-techniques-training',EP+'presentation-skills',EP+'public-speaking-course']+[ED+s for s in('how-to-build-a-modern-business-playbook','why-you-need-a-pitch-deck-design-agency','executive-summary-example','airbnb-pitch-deck','uber-pitch-deck','what-is-a-pitch-deck','product-presentation')]
# Nachschärfung 6.12. anhand der Search-Console-Daten (90 Tage): genaueres Ziel statt Hub, zwei fehlende Regeln
MOVE={P+'presentation-skills-essential-tips':EP+'presentation-skills',P+'how-to-improve-presentation-skills':EP+'presentation-skills',EP+'presentation-skills-course':EP+'presentation-skills',
 P+'public-presentation-tips':EP+'how-to-give-a-great-presentation',P+'real-presentation-techniques':EP+'presentation-techniques-training','/en'+P+'real-presentation-techniques':EP+'presentation-techniques-training',
 '/presentation-training/public-speaking-coach':EP+'public-speaking-course',EP+'public-speaking-coach':EP+'public-speaking-course',
 P+'praesentationscoaching-muenchen':P+'praesentationstraining-munchen',V+'richtig-auswaehlen':'/powerpoint-vorlagen',
 # Nachschärfung 9.12. anhand Semrush (Rankings der alten Adressen)
 A+'praesentation-ai':P+'praesentation-mit-ki','/en'+P+'englische-praesentationsformulierungen':P+'englisch',
 P+'optimale-praesentation':P+'wie-man-eine-praesentation-haelt',P+'was-macht-eine-praesentation-optimal':P+'wie-man-eine-praesentation-haelt'}
for _s,_t in MOVE.items():
    for _k in M: M[_k]=[x for x in M[_k] if x!=_s]
    M.setdefault(_t,[]).append(_s)
def fallback(t):
    for pre,hub in ((ED,'/en/presentation-agency'),(EP,'/en/presentation-training'),('/en/case-studies/','/en/case-studies'),(P,'/praesentationstraining'),(A,'/powerpoint-agentur'),(V,'/powerpoint-vorlagen'),('/referenzen/','/referenzen')):
        if t.startswith(pre): return hub
    return '/'
base=[l.rstrip('\n') for l in open('/home/claude/build/redir/teil1.txt')]
en_articles_exist=any(ex(ED+s) for s in('uber-pitch-deck','airbnb-pitch-deck'))
out=['# Weiterleitungen alter Framer-Adressen. Erzeugt mit redir/gen.py aus der URL-Karte.','# 301 = endgültig. 302 = vorläufig, weil die Zielseite noch aus Framer übernommen wird.','']
seen=set(); temp=0; n=0
def emit(src,t):
    global temp,n
    if src in seen: return
    assert not ex(src) or src==t, 'Quelle ist bestehende Seite: '+src
    code=301
    if not ex(t): t2=fallback(t); assert ex(t2) or t2=='/',t2; t=t2; code=302; temp+=1
    if src.rstrip('/')==t.rstrip('/'): return
    seen.add(src); out.append(f'{src} {t} {code}'); n+=1
out.append('# Teil 2: einzelne Adressen')
for t,srcs in M.items():
    for s in srcs: emit(s,t)
out.append(''); out.append('# Behaltene Seiten, die noch aus Framer übernommen werden (vorläufig)')
for k in KEEP_MISSING:
    if not ex(k): emit(k,k)
out.append(''); out.append('# Teil 1: Ordner und Einzelseiten')
for l in base:
    if not l.strip() or l.startswith('#'): continue
    s,t,c=l.split()
    if '*' in s or ':' in s:
        if en_articles_exist and s in('/en/pitch-deck-design-agency/*',): continue
        out.append(l); continue
    if s in seen: continue
    if ex(s): print('übersprungen (Seite existiert):',s); continue
    seen.add(s); out.append(l); n+=1
# statische Regeln vor Platzhalter-Regeln
stat=[l for l in out if l and not l.startswith('#') and '*' not in l.split()[0] and ':' not in l.split()[0]]; dyn=[l for l in out if l and not l.startswith('#') and ('*' in l.split()[0] or ':' in l.split()[0])]
open('/home/claude/build/static/_redirects','w').write('\n'.join(out[:3]+stat+['','# Platzhalter-Regeln']+dyn)+'\n')
print('Regeln',len(stat),'+',len(dyn),'Platzhalter; vorläufig (302):',temp)
