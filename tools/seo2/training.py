# Trainingsseiten: Title/Description, Einleitung oben, Abschnitt hinter den FAQ, zusätzliche FAQ.
import sys; sys.path.insert(0, '/home/claude/pitch-experts-website/tools/seo2')
from lib import *
L = link
PT = '/praesentationstraining/'

def page(p, title, desc, sec_key, h2, paras, faqs, intro=None):
    s = load(p)
    s = set_meta(s, title, desc)
    if intro: s = set_intro(s, *intro)
    s = add_faqs(s, faqs)
    s = add_section_after_faq(s, sec_key, h2, paras)
    save(p, s)

# Übersicht
s = load('praesentationstraining')
i = s.find('1:1-Coaching</h2>'); j = s.rfind('<section class="rs" style', 0, i)
if 'id="coaching"' not in s: s = s[:j] + '<section class="rs" id="coaching" style' + s[j+len('<section class="rs" style'):]
save('praesentationstraining', s)
page('praesentationstraining',
 'Präsentationstraining für Unternehmen: inhouse und online | Pitch Experts',
 'Präsentationstraining, Präsentationsseminar oder 1:1-Coaching: Storylining, Slidewriting, PowerPoint und Daten. Inhouse in eurem Folienmaster oder online.',
 'pt-formate', 'Training, Seminar oder Coaching?', [
 'Ein Präsentationstraining ist bei uns ein Workshop, kein Vortrag. Wir mischen Theorie und Praxis: Inhouse arbeitet ihr an euren eigenen Folien in eurem eigenen Folienmaster, in den Online-Kursen mit unserer Übungsdatei. Am Ende habt ihr Folien und Präsentationen, die ihr am nächsten Tag verschicken könnt.',
 'Das ' + L('#seminare', 'Präsentationsseminar') + ' ist die offene Variante: Die Online-Kurse kann jeder einzeln buchen, live über Teams, mit höchstens 20 Teilnehmenden. Beim ' + L('#coaching', 'Präsentationscoaching') + ' setzen wir uns zu zweit an eure Präsentation, 90 Minuten, mit direktem Feedback.',
 'Für ein ' + L(PT + 'inhouse-praesentationstraining', 'Inhouse-Präsentationstraining') + ' kommen wir zu euch, zum Beispiel nach Berlin, Frankfurt, ' + L(PT + 'praesentationstraining-hamburg', 'Hamburg') + ', ' + L(PT + 'praesentationstraining-munchen', 'München') + ', ' + L(PT + 'koln', 'Köln') + ' oder ' + L(PT + 'wien', 'Wien') + '. Halbtags oder ganztags, auf Deutsch oder ' + L(PT + 'englisch', 'Englisch') + '. Auf Wunsch organisieren wir auch die Location.'],
 [('Was kostet ein Präsentationstraining?', 'Ein Modul der offenen Online-Kurse kostet 249 €, ein ganzer Kurs ab 498 €. Das 1:1-Coaching kostet 399 € für 90 Minuten. Inhouse-Seminare gibt es ab 4.000 € pro Tag. Alle Preise zzgl. MwSt.'),
  ('Was ist der Unterschied zwischen Präsentationstraining und Präsentationscoaching?', 'Im Training lernt eine Gruppe die Methoden, mit Übungen und Beispielen. Im Coaching arbeiten wir 1:1 an eurer konkreten Präsentation und bauen die Folien gemeinsam um.'),
  ('Kommt ihr für ein Inhouse-Training zu uns?', 'Ja, in ganz Deutschland, Österreich und der Schweiz. Auf Wunsch organisieren wir auch den Raum. Für Inhouse-Seminare empfehlen wir höchstens zwölf Teilnehmende.')])

# PowerPoint Essentials
page(PT[1:] + 'powerpoint-schulung',
 'PowerPoint-Schulung: schnell und effizient Folien bauen | Pitch Experts',
 'PowerPoint-Schulung PowerPoint Essentials: PowerPoint schnell bedienen, Vorlage und Layouts richtig nutzen und Folien in hoher Qualität bauen. 2 × 90 Minuten live online.',
 'pp-schulung', 'Schnell und sauber in PowerPoint', [
 'In PowerPoint Essentials geht es um Tempo und Qualität. Du lernst, PowerPoint schnell und sicher zu bedienen und in kurzer Zeit Folien zu bauen, die sauber aussehen. Statt Textfelder von Hand auszurichten und Farben nachzubauen, nutzt du die Vorlage so, wie sie gebaut ist, und arbeitest mit Shortcuts.',
 'Für Firmen gibt es die PowerPoint-Schulung als geschlossenes Online-Seminar oder inhouse. Dann üben wir direkt in eurem ' + L('/powerpoint-agentur/powerpoint-folienmaster', 'Folienmaster') + ' und an euren eigenen Präsentationen. Ist der Master selbst das Problem, ' + L('/powerpoint-agentur/powerpoint-master-erstellen-lassen', 'bauen wir ihn neu') + '.',
 'Wer danach weiter will: ' + L(PT + 'slidewriting', 'Slidewriting') + ' zeigt, wie aus Text eine klare Folie wird, ' + L(PT + 'data-storytelling', 'Daten & Diagramme') + ', wie Zahlen auf die Folie kommen.'],
 [('Für wen ist die PowerPoint-Schulung?', 'Für alle, die regelmäßig Präsentationen bauen und dabei schneller werden wollen, ohne bei der Qualität Abstriche zu machen. Grundkenntnisse in PowerPoint reichen.'),
  ('Was kostet die PowerPoint-Schulung?', 'Der ganze Kurs (2 × 90 Minuten) kostet 498 €, ein einzelnes Modul 249 €, jeweils zzgl. MwSt. Für Teams sprechen wir vorher kurz über euren Bedarf.')],
 intro=('PowerPoint Essentials vermittelt die Grundlagen für den effizienten und konsistenten Umgang mit Präsentationen.',
        'In PowerPoint Essentials lernst du, PowerPoint schnell zu bedienen und Folien in hoher Qualität zu bauen, ohne Umwege.'))

# Slidewriting
page(PT[1:] + 'slidewriting',
 'Slidewriting-Training: Folien mit klarer Kernbotschaft | Pitch Experts',
 'Slidewriting-Training online: Action Titles, die passende Folienart für jeden Inhalt und volle Folien verständlich aufbereiten. 2 × 90 Minuten live, auf Deutsch.',
 'sw-text', 'Eine Botschaft pro Folie', [
 'Die meisten Folien scheitern nicht am Design, sondern am Text: zu viel davon und keine klare Aussage. Im Slidewriting lernst du, für jede Folie die Kernbotschaft als Überschrift zu formulieren, den sogenannten Action Title, und den Inhalt darunter so anzuordnen, dass er diese Botschaft belegt.',
 'Für Teams gibt es den Kurs als geschlossenes Online-Seminar oder inhouse, dann an euren eigenen Präsentationen und in eurem Folienmaster. Wie die Folien zu einer Storyline zusammenkommen, zeigt ' + L(PT + 'storylining', 'Storylining') + ', schnelles Arbeiten in PowerPoint ' + L(PT + 'powerpoint-schulung', 'PowerPoint Essentials') + '.'],
 [('Was ist ein Action Title?', 'Eine Folienüberschrift, die die Kernaussage der Folie als ganzen Satz formuliert, statt nur das Thema zu nennen. Wer nur die Überschriften liest, versteht die ganze Präsentation.')],
 intro=('Das Slidewriting-Training konzentriert sich darauf, Informationen und Daten in visuell überzeugende Folien zu übersetzen.',
        'Im Slidewriting-Training lernst du, Informationen und Daten in klare Folien mit einer Kernbotschaft zu übersetzen.'))

# Storylining
page(PT[1:] + 'storylining',
 'Storylining-Training: Pyramid Principle und SCQA | Pitch Experts',
 'Storylining-Training online: Präsentationen nach Pyramid Principle und SCQA strukturieren, von den Schlüsselfragen bis zur fertigen Storyline. 3 × 90 Minuten live.',
 'sl-pyramide', 'Erst die Storyline, dann die Folien', [
 'Bevor die erste Folie entsteht, steht die Storyline: Was ist die Kernaussage, welche Argumente stützen sie, in welcher Reihenfolge? Wir arbeiten mit dem Pyramid Principle und SCQA, den Methoden, mit denen Strategieberatungen seit Jahrzehnten Präsentationen aufbauen. Diese Arbeit kann einem keine KI abnehmen.',
 'Für Teams gibt es den Kurs als geschlossenes Online-Seminar oder inhouse, an euren echten Projekten. Wie aus der Storyline klare Folien werden, zeigt ' + L(PT + 'slidewriting', 'Slidewriting') + ', wie sie beim Publikum ankommt, ' + L(PT + 'storytelling-workshop', 'Storytelling') + '.'],
 [('Was ist das Pyramid Principle?', 'Eine Methode von Barbara Minto: Oben steht die Kernaussage, darunter die Argumente, die sie stützen, darunter die Belege. So versteht das Publikum sofort, worum es geht.')],
 intro=('Im Storylining-Training strukturieren wir komplexe Präsentationen und Inhalte.',
        'Im Storylining-Training baust du für komplexe Inhalte eine klare Storyline, nach Pyramid Principle und SCQA.'))

# Daten & Diagramme
page(PT[1:] + 'data-storytelling',
 'Training Datenvisualisierung: Daten & Diagramme | Pitch Experts',
 'Datenvisualisierung in PowerPoint: das passende Diagramm für jede Aussage, sauber formatierte Charts und Tabellen. 2 × 90 Minuten live online, auf Deutsch.',
 'dd-visual', 'Datenvisualisierung in PowerPoint', [
 'Gute Datenvisualisierung beginnt mit der Aussage, nicht mit dem Diagramm. Erst steht fest, was die Zahlen zeigen sollen, dann folgt das passende Diagramm. Im Kurs lernst du, Diagramme und Tabellen in PowerPoint so aufzubauen und zu formatieren, dass man sie auf einen Blick versteht.',
 'Für Teams gibt es den Kurs als geschlossenes Online-Seminar oder inhouse, mit euren eigenen Zahlen und in eurem Folienmaster. Wie die Aussage dazu als Folienüberschrift formuliert wird, zeigt ' + L(PT + 'slidewriting', 'Slidewriting') + '.'],
 [('Welches Diagramm passt zu welcher Aussage?', 'Für Vergleiche Balken, für Entwicklungen über die Zeit Linien, für Anteile gestapelte Balken, für den Weg von einem Wert zum anderen ein Wasserfall. Kreisdiagramme nur bei sehr wenigen Anteilen.')],
 intro=('Im Training Daten &amp; Diagramme lernst du, Zahlen so aufzubereiten, dass sie deine Kernbotschaft tragen.',
        'Im Training Daten &amp; Diagramme lernst du, Zahlen so zu visualisieren, dass sie deine Kernbotschaft tragen.'))

# Online präsentieren
page(PT[1:] + 'online-praesentieren',
 'Online präsentieren in Teams und Zoom: Training | Pitch Experts',
 'Training Online präsentieren: Technik, Kamera, Stimme und Interaktion in Teams und Zoom im Griff. 90 Minuten live online, für alle Ebenen.',
 'op-online', 'Online präsentieren in Teams und Zoom', [
 'Online verliert ihr euer Publikum schneller als im Raum: Kamera aus, Mails nebenbei. Im Training geht es um die drei Dinge, die online den Unterschied machen: Technik und Setup, Präsenz vor der Kamera und ein Publikum, das mitmacht.',
 'Für Teams gibt es das Training als geschlossenes Online-Seminar, gern auch als Ergänzung zu einem Inhouse-Präsentationstraining.'],
 [('Brauche ich dafür spezielle Technik?', 'Nein. Eine ordentliche Webcam, ein Headset und Licht von vorne reichen. Im Kurs zeigen wir, wie du aus dem, was du hast, das Beste machst.')])

# Storytelling
page(PT[1:] + 'storytelling-workshop',
 'Storytelling-Workshop für Business-Präsentationen | Pitch Experts',
 'Storytelling-Workshop: Storytelling-Methoden direkt auf Folien übersetzen, mit Daten erzählen und die persönliche Story finden. 3 × 90 Minuten live online oder inhouse.',
 'st-workshop', 'Storytelling im Business', [
 'Zahlen und Fakten allein überzeugen selten. Eine gute Geschichte gibt ihnen Richtung: Wo stehen wir, was steht auf dem Spiel, was schlagen wir vor. Im Workshop lernst du, diese Struktur für Pitches, Vorstandsvorlagen und Vorträge zu nutzen, ohne dass es nach Märchenstunde klingt.',
 'Dabei bleibt es nicht bei der Theorie. Wir übersetzen die Elemente des Storytellings direkt auf Folien und zeigen, mit welchen Folien du sie in einer Business-Präsentation umsetzt, vom Einstieg über den Konflikt bis zur Entscheidung.',
 'Storytelling ist nicht dasselbe wie ' + L(PT + 'storylining', 'Storylining') + '. Beim Storylining baust du die logische Struktur einer Präsentation. Storytelling sorgt dafür, dass sie beim Publikum ankommt. Für Teams gibt es den Workshop auch geschlossen oder inhouse, auf Deutsch oder Englisch.'],
 [('Was ist der Unterschied zwischen Storytelling und Storylining?', 'Storylining ist die logische Struktur einer Präsentation, nach dem Pyramid Principle. Storytelling macht daraus eine Geschichte, die das Publikum mitnimmt.'),
  ('Was kostet der Storytelling-Workshop?', 'Der ganze Kurs (3 × 90 Minuten) kostet 649 €, ein einzelnes Modul 249 €, jeweils zzgl. MwSt.')],
 intro=('Das Storytelling-Training zeigt moderne Techniken und Methoden für Präsentationen und Kommunikation.',
        'Im Storytelling-Workshop lernst du moderne Storytelling-Methoden und wie du sie direkt auf Folien umsetzt.'))
print('ok')
