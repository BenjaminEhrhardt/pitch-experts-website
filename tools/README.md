# Werkzeuge für pitch-experts.com

Nicht Teil der Website (Cloudflare veröffentlicht nur `site/`). Hier liegt alles, was Claude braucht, um die Seite aus den Canvas-Seiten neu zu bauen.

- `live21/` – Schnappschuss der Canvas-Seiten (`*.dc.html`). Quelle der Wahrheit ist das Artefakt „Pitch Experts Website“ (slug 381470de-ac1d-4b11-9141-562d23889e3f), Dateien `project/<Name>.dc.html`.
- `build/` – `build.js` (Canvas → HTML in `out/`), `pack.sh` (setzt `site/` zusammen, Bilder, `seo.py`, `sitemap.py`), `map.json` (Seite → Adresse DE/EN), `redir/gen.py` (erzeugt `static/_redirects`), `static/` (site.js, Schriften, Header, Icons), `form.js` (Kontaktformular), `altmap.json` (Alt-Texte), `repo/worker/index.js` (Cloudflare Worker, Kopie von `worker/index.js`).
- `tr/` – Englisch: `segs.json` (deutsche Segmente) + `T.json` (Übersetzungen), `apply.py` erzeugt `*EN.dc.html`, danach `postfix.py`.
- `resp/` – Responsive-CSS (`resp.css`), per `inject.py` in die Navigation eingesetzt.
- `imp/` – Import der 27 Framer-Seiten (`gen2.py`, dann `figs.py` für die Bilder im Text).
- `edit/` – Generatoren für Teilnahmebedingungen und Datenschutz.
- `audit1.py`, `audit2.js` – Prüfungen (statisch / Playwright, 3 Breiten).

Ablauf: Canvas-Seiten ändern → `cd /home/claude/tr && python3 apply.py && python3 postfix.py` → `cd /home/claude/build && node build.js && ./pack.sh` → `python3 /home/claude/audit1.py` → `site/` ins Repo kopieren → Ben pusht.
Wiederherstellen in neuer Sitzung: `restore.sh <tools> <site>`.
