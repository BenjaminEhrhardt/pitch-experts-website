"""Hilfsfunktionen: SEO-Textabschnitte, FAQ-Einträge, Title/Description in fertigen Seiten ergänzen (idempotent)."""
import re, json, html as H

ROOT = '/home/claude/pitch-experts-website/site/'

def load(p): return open(ROOT + p + '/index.html', encoding='utf-8').read()
def save(p, s): open(ROOT + p + '/index.html', 'w', encoding='utf-8').write(s)

def set_meta(s, title=None, desc=None):
    if title:
        s = re.sub(r'<title>.*?</title>', '<title>' + H.escape(title, quote=False) + '</title>', s, count=1, flags=re.S)
        for k in ('og:title', 'twitter:title'):
            s = re.sub(r'(<meta (?:property|name)="' + k + r'" content=")[^"]*(")', lambda m: m.group(1) + H.escape(title) + m.group(2), s)
    if desc:
        for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            s = re.sub(r'(<meta ' + k + r' content=")[^"]*(")', lambda m: m.group(1) + H.escape(desc) + m.group(2), s)
    return s

A = 'style="color:inherit;text-decoration:underline;text-underline-offset:3px"'

def link(href, text): return f'<a href="{href}" {A}>{text}</a>'

def section(key, h2, paras):
    ps = ''.join(f'<p style="margin:0;font-size:18px;line-height:1.65;color:rgba(27,27,30,0.78)">{p}</p>' for p in paras)
    return (f'<!--seo2:{key}--><section class="rs" style="padding:120px 0 0; background: #F3F3E9">\n'
            '<div style="max-width: 1360px; margin: 0 auto; padding: 0 40px; box-sizing: border-box; display: grid; grid-template-columns: 2fr 3fr; gap: 64px; align-items: start">\n'
            f'<h2 style="margin: 0; font-size: 48px; line-height: 1.1; font-weight: 500; letter-spacing: -0.02em">{h2}</h2>\n'
            f'<div style="display:flex;flex-direction:column;gap:20px;max-width:760px">{ps}</div>\n</div>\n</section><!--/seo2:{key}-->\n')

FAQ_SEC = re.compile(r'<section class="rs" style="padding:120px 0 140px; background: #F3F3E9">\s*<div[^>]*>\s*<h2[^>]*>Häufige Fragen</h2>')

def add_section_before_faq(s, key, h2, paras):
    s = re.sub(r'<!--seo2:' + key + r'-->.*?<!--/seo2:' + key + r'-->\n', '', s, flags=re.S)
    m = FAQ_SEC.search(s); assert m, 'FAQ-Abschnitt nicht gefunden'
    return s[:m.start()] + section(key, h2, paras) + s[m.start():]

def add_section_before(s, marker_regex, key, h2, paras):
    s = re.sub(r'<!--seo2:' + key + r'-->.*?<!--/seo2:' + key + r'-->\n', '', s, flags=re.S)
    m = re.search(marker_regex, s); assert m, marker_regex
    return s[:m.start()] + section(key, h2, paras) + s[m.start():]

DET = ('<details style="border-top: 1px solid rgba(27,27,30,0.12); padding: 24px 0">\n'
       '<summary style="list-style: none; cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 24px; font-size: 20px; font-weight: 600">{q}<span aria-hidden="true" style="font-size: 24px; font-weight: 400; color: #FF5A1A">+</span></summary>\n'
       '<p style="margin: 16px 0 0; font-size: 17px; line-height: 1.6; color: rgba(27,27,30,0.72)">{a}</p>\n</details>\n')

def add_faqs(s, items):
    """items: [(frage, antwort_html)]; hängt an die FAQ-Liste und an FAQPage im JSON-LD an."""
    m = FAQ_SEC.search(s); assert m
    me = re.compile(r'</details>\s*</div>\s*</div>\s*</section>').search(s, m.end()); assert me
    end = me.start() + len('</details>')
    block = s[m.end():end]
    add = ''
    for q, a in items:
        if H.escape(q, quote=False) in block or q in block: continue
        add += '\n' + DET.format(q=H.escape(q, quote=False), a=a)
    s = s[:end] + add + s[end:]
    def fix_ld(mm):
        data = json.loads(mm.group(1))
        g = data.get('@graph', [data])
        fp = next((x for x in g if x.get('@type') == 'FAQPage'), None)
        if fp is None:
            fp = {'@type': 'FAQPage', 'mainEntity': []}
            if '@graph' in data: g.append(fp)
        names = {e['name'] for e in fp['mainEntity']}
        for q, a in items:
            if q not in names:
                fp['mainEntity'].append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}})
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'
    s, n = re.subn(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@graph".*?)</script>', fix_ld, s, count=1, flags=re.S)
    assert n == 1, 'JSON-LD nicht gefunden'
    return s


def section_after(key, h2, paras):
    return section(key, h2, paras).replace('padding:120px 0 0; background: #F3F3E9', 'padding:0 0 140px; background: #F3F3E9', 1)

def add_section_after_faq(s, key, h2, paras):
    """Abschnitt direkt hinter die FAQ setzen; FAQ-Abstand unten verkleinern."""
    s = re.sub(r'<!--seo2:' + key + r'-->.*?<!--/seo2:' + key + r'-->\n', '', s, flags=re.S)
    s = s.replace('<section class="rs" style="padding:120px 0 80px; background: #F3F3E9">', '<section class="rs" style="padding:120px 0 140px; background: #F3F3E9">')
    m = FAQ_SEC.search(s); assert m, 'FAQ-Abschnitt nicht gefunden'
    end = s.find('</section>', m.end()) + len('</section>')
    s = s[:end] + '\n' + section_after(key, h2, paras) + s[end:]
    s = s[:m.start()] + s[m.start():].replace('padding:120px 0 140px; background: #F3F3E9', 'padding:120px 0 80px; background: #F3F3E9', 1)
    return s

FAQ_SEC = re.compile(r'<section class="rs" style="padding:120px 0 (?:140|80)px; background: #F3F3E9">\s*<div[^>]*>\s*<h2[^>]*>Häufige Fragen</h2>')

def set_intro(s, old, new):
    if new in s: return s
    assert old in s, 'Intro nicht gefunden: ' + old[:40]
    return s.replace(old, new, 1)
