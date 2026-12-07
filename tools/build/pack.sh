#!/bin/bash
# assemble site/ from out/ + static/ + assets_img (versioned names via imgver.json)
set -e
cd /home/claude/build
cp -r out/. site/
cp -r static/. site/
python3 - <<'P'
import json,os,shutil
V=json.load(open('imgver.json')); E=json.load(open('ext.json')) if os.path.exists('ext.json') else {}
for id in open('blobs_used.txt').read().split():
    ext=E.get(id,'webp'); src=f'assets_img/{id}.{ext}'
    dst=f'site/img/{id}'+('-'+V[id] if id in V else '')+'.'+ext
    if not os.path.exists(src): print('MISSING',src); continue
    if not os.path.exists(dst) or os.path.getmtime(src)>os.path.getmtime(dst): shutil.copy2(src,dst)
P
grep -rho '/img/[a-zA-Z0-9-]*\.\(webp\|svg\|png\|jpg\)' site --include=*.html | sort -u | while read p; do [ -f "site$p" ] || echo "MISSING $p"; done
python3 /home/claude/build/seo.py
python3 /home/claude/build/inline_form.py /home/claude/build/site
python3 /home/claude/build/sitemap.py
echo packed
