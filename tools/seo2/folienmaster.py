import sys, re, json, html as H
sys.path.insert(0, '/home/claude/pitch-experts-website/tools/seo2')
from lib import load, save, set_meta
p = 'powerpoint-agentur/powerpoint-folienmaster'; s = load(p)
s = set_meta(s, 'PowerPoint-Folienmaster bearbeiten und richtig aufbauen | Pitch Experts',
 'Wo ihr den Folienmaster in PowerPoint findet, wie ihr ihn bearbeitet und auf bestehende Folien übertragt und welche Fehler Vorlagen unbrauchbar machen.')
A = lambda h, t: f'<a href="{h}" style="color:#FF5A1A">{t}</a>'
LI = '<li style="display:flex;gap:12px;align-items:baseline;font-size:19px;line-height:1.7"><span aria-hidden="true" style="color:#FF5A1A;font-weight:700;flex:0 0 14px">•</span><span>{}</span></li>'
OLI = '<li style="display:flex;gap:12px;align-items:baseline;font-size:19px;line-height:1.7"><span style="color:#FF5A1A;font-weight:700;flex:0 0 22px">{}.</span><span>{}</span></li>'
UL = '<ul class="ad-ul" style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px">{}</ul>'
P = lambda t: f'<p class="ad-p">{t}</p>'
H2 = lambda i, t: f'<h2 id="{i}" class="ad-h2">{t}</h2>'
SECS = [
 ('folienmaster-oeffnen-und-bearbeiten', 'Folienmaster in PowerPoint öffnen und bearbeiten'),
 ('folienmaster-uebernehmen', 'Folienmaster auf bestehende Folien übertragen'),
 ('haeufige-fehler-im-folienmaster', 'Die häufigsten Fehler im Folienmaster'),
]
new = (H2(*SECS[0]) +
 P('Den Folienmaster findet ihr unter Ansicht › Folienmaster. Links erscheint dann eine Liste: ganz oben die große Masterfolie, darunter, leicht eingerückt, die einzelnen Layouts.') +
 UL.format(''.join(OLI.format(n + 1, t) for n, t in enumerate([
  'Die Masterfolie ganz oben: Was ihr hier ändert, zum Beispiel Schrift, Logo oder Fußzeile, gilt für alle Layouts darunter.',
  'Die Layouts darunter: eines pro Folienart, etwa Titel, Kapitel, Inhalt oder zwei Spalten. Hier legt ihr fest, wo Titel, Text und Bilder stehen.',
  'Platzhalter einfügen: Folienmaster › Platzhalter einfügen. Nur was in einem Platzhalter steht, übernimmt beim Wechsel des Layouts die richtige Formatierung.',
  'Farben und Schriften festlegen: Folienmaster › Farben bzw. Schriftarten › anpassen. Dann sind sie im Design hinterlegt und erscheinen in jeder Farbauswahl.',
  'Fertig: Masteransicht schließen und die Datei über Datei › Speichern unter als PowerPoint-Vorlage (*.potx) sichern.']))) +
 H2(*SECS[1]) +
 P('Ihr habt einen neuen Master und wollt alte Präsentationen umstellen? Öffnet die alte Datei und wählt Entwurf › Designs › Nach Designs suchen. Dort wählt ihr die neue Vorlage aus. PowerPoint ordnet die Folien den neuen Layouts zu, am zuverlässigsten, wenn die Layouts gleich heißen.') +
 P('Danach markiert ihr die Folien, die noch schief aussehen, und klickt auf Start › Zurücksetzen. Damit springen Platzhalter zurück an ihre Position im Layout. Was in losen Textfeldern steht statt in Platzhaltern, müsst ihr von Hand anpassen. Beim Kopieren von Folien aus anderen Präsentationen wählt ihr „Zieldesign verwenden“, sonst landet ein zweiter Master in eurer Datei.') +
 H2(*SECS[2]) +
 UL.format(''.join(LI.format(t) for t in [
  'Zu viele Layouts, die fast gleich aussehen. Niemand findet das richtige, und am Ende nimmt jeder „Titel und Inhalt“.',
  'Layouts ohne klare Namen, etwa „Layout 7“ oder „1_Benutzerdefiniertes Layout“.',
  'Text in Textfeldern statt in Platzhaltern. Beim Wechsel des Layouts bleibt er einfach stehen.',
  'Farben und Schriften von Hand auf den Folien gesetzt statt im Design.',
  'Mehrere Master in einer Datei, weil Folien aus anderen Präsentationen hineinkopiert wurden.',
  'Ein Master, der leer schön aussieht, aber bei langen Titeln oder Tabellen auseinanderbricht.'])) +
 P('Ein Master ohne diese Fehler funktioniert auch mit KI deutlich besser. Worauf es bei Copilot ankommt, zeigen wir im Artikel ' + A('/powerpoint-agentur/copilot-powerpoint', 'Copilot in PowerPoint') + '.'))
s = re.sub(r'<!--seo2:fm-->.*?<!--/seo2:fm-->', '', s, flags=re.S)
i = s.find('<h2 id="selber-machen-oder-vom-profi-erstellen-l"'); assert i > 0
s = s[:i] + '<!--seo2:fm-->' + new + '<!--/seo2:fm-->' + s[i:]
# Inhaltsverzeichnis
def toc(m):
    nav = m.group(0)
    if 'folienmaster-oeffnen' in nav: return nav
    first = re.search(r'<a href="#', nav).start()
    add = ''.join(f'<a href="#{i}">{H.escape(t if len(t) <= 58 else t[:57] + "…", quote=False)}</a>' for i, t in SECS)
    return nav[:first] + add + nav[first:]
s = re.sub(r'<nav class="ad-toc" aria-label="Inhalt">.*?</nav>', toc, s, count=1, flags=re.S)
# FAQ
FAQ = [
 ('Wo finde ich den Folienmaster in PowerPoint?', 'Unter Ansicht › Folienmaster. Links seht ihr oben die Masterfolie und darunter die Layouts. Mit Masteransicht schließen kommt ihr zurück zu euren Folien.'),
 ('Was ist der Unterschied zwischen Folienmaster und Layout?', 'Die Masterfolie legt fest, was für alle Folien gilt: Schriften, Farben, Logo, Fußzeile. Die Layouts darunter bestimmen, wie eine bestimmte Folienart aufgebaut ist, also wo Titel, Text und Bilder stehen.'),
 ('Wie übertrage ich einen Folienmaster auf eine bestehende Präsentation?', 'Über Entwurf › Designs › Nach Designs suchen die neue Vorlage auswählen. Danach die Folien markieren und mit Start › Zurücksetzen die Platzhalter an ihre Position im Layout holen.'),
 ('Warum ändern sich meine Folien nicht, wenn ich den Master bearbeite?', 'Meist steht der Text in losen Textfeldern statt in Platzhaltern oder wurde auf der Folie von Hand formatiert. Start › Zurücksetzen hilft bei Platzhaltern, Textfelder müsst ihr selbst anpassen.'),
 ('Selber machen oder vom Profi erstellen lassen?', 'Einen einfachen Master baut ihr mit dieser Anleitung selbst. Wenn viele Leute täglich mit der Vorlage arbeiten, lohnt sich ein professionell gebauter Master mit Folienbibliothek, weil er über Jahre Zeit spart.'),
]
i = s.find('<h2 id="faq"'); j = s.find('<div class="ad-author"', i)
blk = s[i:j]
tpl = re.search(r'<details.*?</details>', blk, re.S).group(0)
items = ''
for q, a in FAQ:
    f = re.sub(r'(list-style:none;display:flex;justify-content:space-between;gap:24px">).*?(<span aria-hidden)', lambda m: m.group(1) + H.escape(q, quote=False) + m.group(2), tpl, count=1, flags=re.S)
    f = re.sub(r'(margin-top:12px">).*?(</p>)', lambda m: m.group(1) + H.escape(a, quote=False) + m.group(2), f, count=1, flags=re.S)
    items += f
blk2 = re.sub(r'(<div class="ad-faq"[^>]*>).*?(</div>\s*)$', lambda m: m.group(1) + items + '</div>', blk, count=1, flags=re.S)
assert blk2 != blk or items in blk
s = s[:i] + blk2 + s[j:]
# Strukturierte Daten
def ld(m):
    d = json.loads(m.group(1)); g = d['@graph']
    g[:] = [x for x in g if x.get('@type') != 'FAQPage']
    for x in g:
        if x.get('@type') == 'Article': x['dateModified'] = '2026-12-09'
    g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]})
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, count=1, flags=re.S)
save(p, s); print('ok')
