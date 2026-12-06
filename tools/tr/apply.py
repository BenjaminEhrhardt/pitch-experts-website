import sys,re,json,html
sys.path.insert(0,'/home/claude/tr')
from common import *
T={int(k):v for k,v in json.load(open('/home/claude/tr/T.json')).items()}
ids={k:i for i,(k,p) in enumerate(json.load(open('/home/claude/tr/segs.json')))}
PSET=set(PAGES)
EXTRA={'Menü':'Menu','Schließen':'Close'}
def tr_of(key):
    if key in EXTRA: return EXTRA[key]
    i=ids.get(key)
    if i is not None and i in T: return T[i]
    m=re.match(r'^Folie (\d+)$',key)
    if m: return 'Slide '+m.group(1)
    return None
def esc_html(t,attr=False):
    t=html.unescape(t).replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    if attr: t=t.replace('"','&quot;')
    return t
def convert(name):
    s=open(f'{SRC}/{name}.dc.html').read()
    segs=split(s); out=s; miss=[]
    for kind,a,b,txt in sorted(segs,key=lambda x:-x[1]):
        key=txt.strip()
        tr=tr_of(key)
        if tr is None: continue
        lead=txt[:len(txt)-len(txt.lstrip())]; trail=txt[len(txt.rstrip()):]
        if kind=='t': new=esc_html(tr)
        elif kind in('a','h'): new=esc_html(tr,attr=True)
        else:
            q=kind[1]
            new=tr if '&amp;' in key else html.unescape(tr)
            if q=="'": new=new.replace("\\'","'").replace("'","\\'")
            else: new=new.replace('"','\\"')
        out=out[:a]+lead+new+trail+out[b:]
    # links
    def rl(m):
        base=m.group(1)
        return base+'EN.dc.html' if base+'Neu' in PSET else m.group(0)
    out=re.sub(r'\b([A-Z][A-Za-z0-9]*)Neu\.dc\.html',rl,out)
    out=re.sub(r'(dc-import name=")(\w+)Neu(")',lambda m: m.group(1)+m.group(2)+'EN'+m.group(3) if m.group(2)+'Neu' in PSET else m.group(0),out)
    out=out.replace('<html lang="de">','<html lang="en">').replace('„','“')
    return out
if __name__=='__main__':
    for p in PAGES:
        o=convert(p)
        open(f'{SRC}/{en(p)}.dc.html','w').write(o)
    print('done',len(PAGES))
