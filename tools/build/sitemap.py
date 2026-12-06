import json,datetime
m=json.load(open('/home/claude/build/map.json'));O='https://www.pitch-experts.com';today=datetime.date.today().isoformat()
skip={'ButtonVarianten','Styleguide','FounderStoryAnimiert','FounderStoryRealistisch'}
out=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
n=0
for k,(de,en) in sorted(m.items()):
    if k in skip or not (de or en): continue
    for loc in [de,en]:
        if not loc: continue
        out.append('<url><loc>%s%s</loc><lastmod>%s</lastmod>'%(O,loc,today))
        if en and de:
            out.append('<xhtml:link rel="alternate" hreflang="de" href="%s%s"/><xhtml:link rel="alternate" hreflang="en" href="%s%s"/><xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>'%(O,de,O,en,O,de))
        out.append('</url>'); n+=1
out.append('</urlset>')
open('/home/claude/build/site/sitemap.xml','w').write('\n'.join(out)); print('sitemap urls',n)
