import re,json,glob,os
SRC='/home/claude/live21'
PAGES=['NavNeu','FooterNeu','TrainingNeu','KursNeu','KursStoryliningNeu','KursStorytellingNeu','KursDatenNeu','KursEssentialsNeu','KursOnlineNeu',
'AgenturNeu','InvestorNeu','StrategieNeu','PlaybookNeu','EventsNeu','VertriebNeu','VorlagenNeu','UeberUnsNeu','KontaktNeu','UseCasesNeu',
'UseCaseDetailNeu','UseCaseMazarsNeu','UseCaseCapnamicNeu','UseCaseGovRadarNeu','UseCaseZuckerNeu','UseCaseMetycleVertriebNeu','UseCaseMilenceNeu','UseCaseThammNeu','UseCaseDevelopXNeu','UseCaseMetycleNeu','UseCaseGeniooNeu','UseCaseGetmobilNeu','UseCaseAirtimeNeu','UseCaseODSNeu','UseCaseS4DNeu','UseCaseViolettNeu','UseCaseChristNeu','UseCaseBlueEnergyNeu','UseCaseZorroNeu',
'DownloadsNeu','VorlageChartsNeu','VorlageGanttNeu','VorlageOKRNeu','VorlageChangeNeu','VorlageConsultingNeu','VorlageFinanceNeu','VorlageHRNeu','VorlageProzessNeu',
'ImpressumNeu','HomeKompaktNeu','HomeNeu']
def en(name): return name[:-3]+'EN' if name.endswith('Neu') else name+'EN'
GER=re.compile(r'[A-Za-zÄÖÜäöüß]{2}')
SKIPJS=re.compile(r'(\.dc\.html|/_blob|^#|px|rgba?\(|^[a-z-]+$|cubic|translate|^\s*$|=>|\bvar\b|function|querySelector|^[\w.-]+$(?<=[a-z]))')
def split(s):
    """returns list of (kind, start, end, text) for translatable segments"""
    out=[]
    # protect regions
    m=re.search(r'<script type="text/x-dc" data-dc-script.*?</script>',s,re.S)
    js=(m.start(),m.end()) if m else (len(s),len(s))
    blocked=[(a.start(),a.end()) for a in re.finditer(r'<style.*?</style>|<script(?! type="text/x-dc" data-dc-script).*?</script>|<svg.*?</svg>|<head>.*?</head>',s,re.S)]
    def isblk(i): return any(a<=i<b for a,b in blocked)
    # text nodes
    for t in re.finditer(r'>([^<>]+)<',s):
        if t.start()>=js[0]: break
        if isblk(t.start(1)): continue
        txt=t.group(1)
        if GER.search(txt) and '{{' not in txt and txt.strip():
            out.append(('t',t.start(1),t.end(1),txt))
    for t in re.finditer(r'\b(alt|aria-label|placeholder|title)="([^"]*)"',s):
        if t.start()>=js[0] or isblk(t.start()): continue
        v=t.group(2)
        if GER.search(v) and '{{' not in v: out.append(('a',t.start(2),t.end(2),v))
    # title / meta in head
    for t in re.finditer(r'<title>([^<]*)</title>|<meta name="description" content="([^"]*)">',s):
        g=1 if t.group(1) is not None else 2
        out.append(('h',t.start(g),t.end(g),t.group(g)))
    # js strings
    for t in re.finditer(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"",s[js[0]:js[1]]):
        g=1 if t.group(1) is not None else 2
        v=t.group(g)
        if not GER.search(v): continue
        if re.search(r'\.dc\.html|/_blob|rgba|px\b|=>|\{|\}|<|querySelector|^[a-z][a-zA-Z0-9_-]*$|^[A-Z_]+$|^[a-z]+(-[a-z]+)+$',v): continue
        if ' ' not in v and not re.search(r'[A-ZÄÖÜ]',v[:1]): continue
        out.append(('j'+("'" if g==1 else '"'),js[0]+t.start(g),js[0]+t.end(g),v))
    out.sort(key=lambda x:x[1])
    return out
