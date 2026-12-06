import re
css=open('/home/claude/resp/resp.css').read()
for f in ['NavNeu.dc.html','NavEN.dc.html']:
    p='/home/claude/live21/'+f; s=open(p).read()
    s=re.sub(r'/\*pe-resp:start\*/.*?/\*pe-resp:end\*/\n?',lambda m:css,s,flags=re.S)
    open(p,'w').write(s)
print('ok')
