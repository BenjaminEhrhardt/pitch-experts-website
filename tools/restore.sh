#!/bin/bash
# Stellt die Build-Umgebung in einer neuen Claude-Sitzung wieder her.
# Aufruf in der Cloud-Sitzung, nachdem das Repo (bzw. dieser tools-Ordner + site/img) nach /home/claude/repo-copy gebracht wurde:
#   bash restore.sh /pfad/zu/tools /pfad/zu/site
set -e
TOOLS=${1:?tools-Ordner}; SITE=${2:?site-Ordner aus dem Repo}
mkdir -p /home/claude
for d in build tr resp imp art2 edit live21; do mkdir -p /home/claude/$d; cp -r $TOOLS/$d/. /home/claude/$d/; done
cp $TOOLS/audit1.py $TOOLS/audit2.js $TOOLS/sheet.js $TOOLS/tile.py /home/claude/ 2>/dev/null || true
# Bilder: site/img/<id>[-v].<ext> -> build/assets_img/<id>.<ext>
mkdir -p /home/claude/build/assets_img /home/claude/build/site /home/claude/build/out
python3 - "$SITE" <<'P'
import os,re,shutil,sys
S=sys.argv[1]
for f in os.listdir(S+'/img'):
    m=re.match(r'([0-9a-f]{32})(?:-[^.]+)?\.(\w+)$',f)
    if m: shutil.copy2(f'{S}/img/{f}',f'/home/claude/build/assets_img/{m.group(1)}.{m.group(2)}')
P
cp -r "$SITE"/. /home/claude/build/site/
echo "fertig. Canvas-Seiten in /home/claude/live21 sind ein Schnappschuss – vor Änderungen die aktuelle Fassung aus dem Artefakt holen."
