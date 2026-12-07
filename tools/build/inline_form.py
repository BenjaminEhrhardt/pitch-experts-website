# Setzt ein kompaktes Anfrageformular in den Abschluss-Bereich (pe-cta) aller
# Artikel- und SEO-Seiten (erkennbar an der Autorbox .ad-author).
# Läuft in pack.sh nach seo.py. Aufruf: python3 inline_form.py <site-ordner>
# Versand, Mail-Routing und Conversion laufen über dasselbe Skript wie /kontakt
# (form.cf in assets/site.js, Worker /api/contact).
import hashlib, os, re, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/build/site'

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inline_form.css')).read()

T = {
 'de': dict(legend='Worum geht es?', topics=[('training', 'Training für unser Team'), ('praesentation', 'Präsentation oder Pitch Deck'), ('vorlage', 'PowerPoint-Vorlage'), ('sonstiges', 'Etwas anderes')],
   fn='Vorname*', ln='Nachname*', em='E-Mail*', co='Unternehmen', msg='Nachricht', msgPh='Worum geht es, bis wann?',
   consent=('Ich stimme der ', '/datenschutz', 'Datenschutzerklärung', ' zu'), send='Anfrage senden', sending='Wird gesendet …',
   req='Bitte fülle die markierten Felder aus.', err='Das hat leider nicht geklappt. Bitte versuch es noch einmal oder schreib uns an hello@pitch-experts.com.',
   okT='Danke, deine Anfrage ist angekommen.', okP='Wir melden uns in der Regel innerhalb eines Werktags. Eine Bestätigung ist unterwegs an deine E-Mail-Adresse.', web='Website'),
 'en': dict(legend='What is it about?', topics=[('training', 'Training for our team'), ('praesentation', 'Presentation or pitch deck'), ('vorlage', 'PowerPoint template'), ('sonstiges', 'Something else')],
   fn='First name*', ln='Last name*', em='Email*', co='Company', msg='Message', msgPh='What do you need, and by when?',
   consent=('I agree to the ', '/en/privacy', 'privacy policy', ''), send='Send request', sending='Sending …',
   req='Please fill in the highlighted fields.', err='Something went wrong. Please try again or email us at hello@pitch-experts.com.',
   okT='Thanks, your request has arrived.', okP='We usually reply within one working day. A confirmation is on its way to your inbox.', web='Website'),
}

def topic_for(path):
    if '/praesentationstraining/' in path or '/presentation-training/' in path: return 'training'
    if '/powerpoint-vorlagen/' in path or '/presentation-templates/' in path: return 'vorlage'
    return 'praesentation'

def form(lang, sel):
    t = T[lang]
    chips = ''.join(f'<label class="cf-chip"><input type="radio" name="thema" value="{v}"{" checked" if v == sel else ""}><span>{l}</span></label>' for v, l in t['topics'])
    c = t['consent']
    return (f'<form class="cf cf-inline" data-no-motion novalidate data-lang="{lang}" data-send="{t["send"]}" data-sendkurs="{t["send"]}" data-sending="{t["sending"]}" data-req="{t["req"]}" data-err="{t["err"]}" data-co="{t["co"]}" data-coreq="{t["co"]}">'
      f'<fieldset class="cf-topics"><legend>{t["legend"]}</legend><div class="cf-chips">{chips}</div></fieldset>'
      f'<div class="cf-g"><label class="cf-l">{t["fn"]}<input class="cf-i" type="text" name="vorname" data-req autocomplete="given-name"></label>'
      f'<label class="cf-l">{t["ln"]}<input class="cf-i" type="text" name="nachname" data-req autocomplete="family-name"></label>'
      f'<label class="cf-l">{t["em"]}<input class="cf-i" type="email" name="email" data-req autocomplete="email"></label>'
      f'<label class="cf-l"><span class="cf-colabel">{t["co"]}</span><input class="cf-i" type="text" name="unternehmen" autocomplete="organization"></label></div>'
      f'<label class="cf-l">{t["msg"]}<textarea class="cf-i cf-ta" name="nachricht" rows="3" placeholder="{t["msgPh"]}"></textarea></label>'
      f'<div class="cf-hp" aria-hidden="true"><label>{t["web"]}<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>'
      f'<label class="cf-check"><input type="checkbox" name="datenschutz" data-req><span>{c[0]}<a href="{c[1]}">{c[2]}</a>{c[3]}</span></label>'
      f'<p class="cf-msg" role="alert" hidden></p>'
      f'<div><button type="submit" class="btn cf-btn">{t["send"]}</button></div></form>'
      f'<div class="cf-ok" data-no-motion role="status" hidden><strong>{t["okT"]}</strong><p>{t["okP"]}</p></div>')

# Bild-Spalte im Abschluss (Porträt) und Button-Reihe links
IMG_COL = re.compile(r'<div style="align-self:stretch;position:relative"><img [^>]*></div>')
BTN_ROW = re.compile(r'<div style="display:flex;gap:16px;flex-wrap:wrap"><a href="/(?:en/)?(?:kontakt|contact)" class="btn".*?</a><a href="/(?:en/)?(?:kontakt|contact)" class="btn-ghost"[^>]*>[^<]*</a></div>', re.S)

done = skipped = 0
for root, _, files in os.walk(SITE):
    if 'index.html' not in files: continue
    p = os.path.join(root, 'index.html')
    h = open(p, encoding='utf8').read()
    if 'class="ad-author"' not in h or 'cf-inline' in h or 'class="cf"' in h: continue
    i = h.find('<section class="rs pe-cta"')
    if i < 0: skipped += 1; print('kein Abschluss:', p); continue
    j = h.find('</section>', i)
    sec = h[i:j]
    if not IMG_COL.search(sec): skipped += 1; print('Abschluss anders gebaut:', p); continue
    path = '/' + os.path.relpath(root, SITE).replace(os.sep, '/') + '/'
    lang = 'en' if path.startswith('/en/') else 'de'
    sec2 = IMG_COL.sub(lambda m: '<div class="cf-wrap" style="padding:72px 0">' + form(lang, topic_for(path)) + '</div>', sec, 1)
    sec2 = BTN_ROW.sub('', sec2, 1)
    h = h[:i] + sec2 + h[j:]
    h = h.replace('</head>', '<style>' + CSS + '</style>\n</head>', 1)
    open(p, 'w', encoding='utf8').write(h)
    done += 1

# site.js: ein vorausgewähltes Thema behalten (nur /kontakt hat keins) und Cache-Version neu setzen
js = os.path.join(SITE, 'assets', 'site.js')
s = open(js, encoding='utf8').read()
old = "f.querySelector('input[name=thema][value=\"'+(want||'')+'\"]')||f.querySelector('input[name=thema][value=sonstiges]')"
new = "f.querySelector('input[name=thema][value=\"'+(want||'')+'\"]')||f.querySelector('input[name=thema]:checked')||f.querySelector('input[name=thema][value=sonstiges]')"
if old in s:
    s = s.replace(old, new); open(js, 'w', encoding='utf8').write(s)
v = hashlib.md5(s.encode('utf8')).hexdigest()[:8]
for root, _, files in os.walk(SITE):
    for fn in files:
        if not fn.endswith('.html'): continue
        p = os.path.join(root, fn); h = open(p, encoding='utf8').read()
        h2 = re.sub(r'/assets/site\.js\?v=[0-9a-f]+', '/assets/site.js?v=' + v, h)
        if h2 != h: open(p, 'w', encoding='utf8').write(h2)
print(f'Formular eingesetzt: {done}, übersprungen: {skipped}, site.js v={v}')
