# KI-Sichtbarkeit (15.12.2026, von Ben freigegeben): zusätzliche FAQ und ausführlichere Antworten.
# Klont das vorhandene <details>-Element der jeweiligen Seite (gleiches Markup), pflegt FAQPage im JSON-LD mit. Idempotent.
import re, json, html as H
ROOT = '/home/claude/pitch-experts-website/site/'
def load(p): return open(ROOT + p, encoding='utf-8').read()
def save(p, s): open(ROOT + p, 'w', encoding='utf-8').write(s)

def _block(s, q):
    b = s.find('<body'); i = s.find(q, b); assert i > 0, q
    return s.rfind('<details', 0, i), s.find('</details>', i) + len('</details>')

def _set_p(d, a):
    ps = d.find('<p'); pe = d.find('>', ps) + 1; pc = d.find('</p>', pe)
    return d[:pe] + a + d[pc:]

def _ld(s, fn):
    def rep(m):
        data = json.loads(m.group(1)); g = data.get('@graph', [data])
        fp = next(x for x in g if x.get('@type') == 'FAQPage'); fn(fp['mainEntity'])
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
    s, n = re.subn(r'<script type="application/ld\+json">(\{"@context".*?"FAQPage".*?)</script>', rep, s, count=1, flags=re.S)
    assert n == 1; return s

def add_faq(p, after_q, q, a):
    s = load(p)
    if H.escape(q, quote=False) in s[s.find('<body'):]: return
    st, en = _block(s, after_q); d = s[st:en]
    d = d.replace(H.escape(after_q, quote=False) if H.escape(after_q, quote=False) in d else after_q, H.escape(q, quote=False), 1)
    d = _set_p(d, H.escape(a, quote=False))
    s = s[:en] + '\n' + d + s[en:]
    s = _ld(s, lambda me: me.append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}) if q not in {e['name'] for e in me} else None)
    save(p, s)

def set_answer(p, q, a):
    s = load(p); st, en = _block(s, q)
    s = s[:st] + _set_p(s[st:en], H.escape(a, quote=False)) + s[en:]
    def fn(me):
        for e in me:
            if e['name'] == q: e['acceptedAnswer']['text'] = a
    s = _ld(s, fn); save(p, s)

T = 'praesentationstraining/index.html'
add_faq(T, 'Kommt ihr für ein Inhouse-Training zu uns?', 'Welche Themen deckt das Training ab?', 'Sechs Kurse, einzeln oder kombiniert: PowerPoint Essentials, Slidewriting, Storylining, Daten & Diagramme, Storytelling und Online präsentieren.')
add_faq(T, 'Kommt ihr für ein Inhouse-Training zu uns?', 'Für wen sind eure Trainings?', 'Für Teams, die regelmäßig Management-, Kunden- und Entscheidungsvorlagen bauen, zum Beispiel in Beratung, Wirtschaftsprüfung, Banken und Konzernen. Zu unseren Trainingskunden gehören Forvis Mazars, UBS und der vdp.')
add_faq('powerpoint-agentur/index.html', 'Arbeitet ihr auch langfristig mit uns?', 'Wie lange dauert ein Projekt?', 'Kleinere Aufträge setzen wir in drei bis vier Werktagen um, komplexe Präsentationen in wenigen Wochen. Mastervorlagen brauchen ab zehn Tagen.')
M = 'powerpoint-agentur/powerpoint-master-erstellen-lassen/index.html'
set_answer(M, 'Was kostet eine Mastervorlage?', 'Ab 5.000 € zzgl. MwSt. Der genaue Preis hängt vom Umfang ab, zum Beispiel von der Zahl der Layouts und davon, ob eine Folienbibliothek dazukommt.')
set_answer(M, 'Wie lange dauert es?', 'Ab 10 Tagen. Wie lange genau, hängt vom Umfang und von euren Abstimmungsrunden ab.')
H0 = 'index.html'
set_answer(H0, 'Welche Preismodelle gibt es?', 'Festpreise, Stundenpakete oder ein monatlicher Retainer, wenn regelmäßig Folien anfallen. Zur Orientierung: Proposals ab 3.000 €, Mastervorlagen ab 5.000 €, Inhouse-Trainings ab 4.000 € pro Tag, Module der offenen Online-Kurse 249 €, jeweils zzgl. MwSt.')
add_faq(H0, 'Welche Preismodelle gibt es?', 'Wer steckt hinter Pitch Experts?', 'Gegründet von Benjamin Ehrhardt, der vorher Pitch Decks bei Credit Suisse und Morgan Stanley gebaut und bei Roland Berger als Strategieberater gearbeitet hat. Heute arbeitet ein Team in Deutschland und Budapest für Kunden wie Forvis Mazars, UBS und METYCLE.')
# Investor-FAQ „Was kostet ein Investor Deck?“ folgt, sobald Ben den Preis nennt.
print('ok')
