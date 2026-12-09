import sys; sys.path.insert(0, '/home/claude/pitch-experts-website/tools/seo2')
from lib import *
L = link

# Übersicht Präsentationstraining
p = 'praesentationstraining'; s = load(p)
s = set_meta(s, 'Präsentationstraining für Unternehmen: inhouse und online | Pitch Experts',
 'Präsentationstraining, Präsentationsseminar oder 1:1-Coaching: Storylining, Slidewriting, PowerPoint und Daten. Inhouse in eurem Folienmaster oder online.')
s = add_section_before_faq(s, 'pt-formate', 'Training, Seminar oder Coaching?', [
 'Ein Präsentationstraining ist bei uns ein Workshop, kein Vortrag. Ihr arbeitet an euren eigenen Folien, und am Ende habt ihr Seiten, die ihr am nächsten Tag verschicken könnt. Die Beispiele kommen aus unseren Projekten für Beratungen, Banken und Wirtschaftsprüfer, nicht aus dem Lehrbuch.',
 'Das ' + L('#seminare', 'Präsentationsseminar') + ' ist die offene Variante: Die Online-Kurse kann jeder einzeln buchen, live über Teams, mit höchstens 20 Teilnehmenden. Beim ' + L('#coaching', 'Präsentationscoaching') + ' setzen wir uns zu zweit an eure Präsentation, 90 Minuten, mit direktem Feedback.',
 'Für ein ' + L('/praesentationstraining/inhouse-praesentationstraining', 'Inhouse-Präsentationstraining') + ' kommen wir zu euch, zum Beispiel nach Berlin, Frankfurt, ' + L('/praesentationstraining/praesentationstraining-hamburg', 'Hamburg') + ', ' + L('/praesentationstraining/praesentationstraining-munchen', 'München') + ', ' + L('/praesentationstraining/koln', 'Köln') + ' oder ' + L('/praesentationstraining/wien', 'Wien') + '. Halbtags oder ganztags, auf Deutsch oder ' + L('/praesentationstraining/englisch', 'Englisch') + ', immer in eurem Folienmaster.',
])
s = add_faqs(s, [
 ('Was kostet ein Präsentationstraining?', 'Ein Modul der offenen Online-Kurse kostet 249 €, ein ganzer Kurs ab 498 €. Das 1:1-Coaching kostet 399 € für 90 Minuten. Inhouse-Seminare gibt es ab 4.000 € pro Tag. Alle Preise zzgl. MwSt.'),
 ('Was ist der Unterschied zwischen Präsentationstraining und Präsentationscoaching?', 'Im Training lernt eine Gruppe die Methoden, mit Übungen und Beispielen. Im Coaching arbeiten wir 1:1 an eurer konkreten Präsentation und bauen die Folien gemeinsam um.'),
 ('Kommt ihr für ein Inhouse-Training zu uns?', 'Ja, in ganz Deutschland, Österreich und der Schweiz. Für Inhouse-Seminare empfehlen wir höchstens zwölf Teilnehmende.'),
])
save(p, s)

import re as _re
s = load('praesentationstraining')
i = s.find('1:1-Coaching</h2>'); j = s.rfind('<section class="rs" style', 0, i)
if 'id="coaching"' not in s: s = s[:j] + '<section class="rs" id="coaching" style' + s[j+len('<section class="rs" style'):]
save('praesentationstraining', s)

# PowerPoint-Schulung
p = 'praesentationstraining/powerpoint-schulung'; s = load(p)
s = set_meta(s, 'PowerPoint-Schulung online und inhouse | Pitch Experts',
 'PowerPoint-Schulung für Einzelne und Teams: Vorlage und Layouts richtig nutzen, Texte formatieren, Shortcuts. Live online in 2 × 90 Minuten oder inhouse.')
s = add_section_before_faq(s, 'pp-schulung', 'PowerPoint-Schulung für Teams', [
 'Die meisten verlieren in PowerPoint keine Zeit mit dem Inhalt, sondern mit dem Werkzeug: Textfelder ausrichten, Farben nachbauen, Folien aus alten Decks zusammenkopieren. In der Schulung lernst du, die Vorlage so zu nutzen, wie sie gebaut ist. Dann passt jede Folie zum Corporate Design, ohne dass du nachbessern musst.',
 'Für Firmen gibt es die PowerPoint-Schulung als geschlossenes Online-Seminar oder inhouse. Dann üben wir direkt in eurem ' + L('/powerpoint-agentur/powerpoint-folienmaster', 'Folienmaster') + ' und an euren eigenen Präsentationen. Ist der Master selbst das Problem, ' + L('/powerpoint-agentur/powerpoint-master-erstellen-lassen', 'bauen wir ihn neu') + '.',
 'Wer danach weiter will: ' + L('/praesentationstraining/slidewriting', 'Slidewriting') + ' zeigt, wie aus Text eine klare Folie wird, ' + L('/praesentationstraining/data-storytelling', 'Daten & Diagramme') + ', wie Zahlen auf die Folie kommen.',
])
s = add_faqs(s, [
 ('Für wen ist die PowerPoint-Schulung?', 'Für alle, die regelmäßig Präsentationen bauen und schneller und einheitlicher arbeiten wollen. Grundkenntnisse in PowerPoint reichen.'),
 ('Was kostet die PowerPoint-Schulung?', 'Der ganze Kurs (2 × 90 Minuten) kostet 498 €, ein einzelnes Modul 249 €, jeweils zzgl. MwSt. Für Teams sprechen wir vorher kurz über euren Bedarf.'),
])
save(p, s)

# Storytelling
p = 'praesentationstraining/storytelling-workshop'; s = load(p)
s = set_meta(s, 'Storytelling-Workshop für Präsentationen | Pitch Experts',
 'Storytelling-Workshop und -Seminar für Business-Präsentationen: Methoden, Hero’s Journey, Data Storytelling und Personal Storytelling. Live online oder inhouse.')
s = add_section_before_faq(s, 'st-workshop', 'Storytelling im Business', [
 'Zahlen und Fakten allein überzeugen selten. Eine gute Geschichte gibt ihnen Richtung: Wo stehen wir, was steht auf dem Spiel, was schlagen wir vor. Im Workshop lernst du, diese Struktur für Pitches, Vorstandsvorlagen und Vorträge zu nutzen, ohne dass es nach Märchenstunde klingt.',
 'Der Kurs läuft als offenes Online-Seminar in drei Modulen. Für Teams gibt es ihn als geschlossenen Storytelling-Workshop oder inhouse, auf Deutsch oder Englisch.',
 'Storytelling ist nicht dasselbe wie ' + L('/praesentationstraining/storylining', 'Storylining') + '. Beim Storylining baust du die logische Struktur einer Präsentation, Folie für Folie. Storytelling sorgt dafür, dass diese Struktur beim Publikum ankommt. Am besten wirken beide zusammen.',
])
s = add_faqs(s, [
 ('Was ist der Unterschied zwischen Storytelling und Storylining?', 'Storylining ist die logische Struktur einer Präsentation, nach dem Pyramid Principle. Storytelling macht daraus eine Geschichte, die das Publikum mitnimmt.'),
 ('Was kostet der Storytelling-Workshop?', 'Der ganze Kurs (3 × 90 Minuten) kostet 649 €, ein einzelnes Modul 249 €, jeweils zzgl. MwSt.'),
])
save(p, s)
print('ok')
