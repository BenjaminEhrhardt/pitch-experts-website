// node build.js [PageKey ...]  -> writes /home/claude/build/out
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const SRC = '/home/claude/live21', OUT = '/home/claude/build/out';
const map = JSON.parse(fs.readFileSync(__dirname + '/map.json'));
const files = {}; for (const f of fs.readdirSync(SRC)) if (f.endsWith('.dc.html') && !f.startsWith('Mobile')) files[f] = fs.readFileSync(path.join(SRC, f), 'utf8');
const url = {}; for (const k in map) { url[k + 'Neu.dc.html'] = map[k][0]; if (map[k][1]) url[k + 'EN.dc.html'] = map[k][1]; }
url['HomeNeu.dc.html'] = '/'; url['HomeEN.dc.html'] = '/en/';
const IMGV = fs.existsSync(__dirname+'/imgver.json')?JSON.parse(fs.readFileSync(__dirname+'/imgver.json')):{};
const EXT = fs.existsSync(__dirname+'/ext.json')?JSON.parse(fs.readFileSync(__dirname+'/ext.json')):{};
const crypto = require('crypto'); const ASSET_V = crypto.createHash('md5').update(fs.readFileSync(__dirname + '/static/assets/site.js')).digest('hex').slice(0, 8); const CSS_V = crypto.createHash('md5').update(fs.readFileSync(__dirname + '/static/assets/fonts.css')).digest('hex').slice(0, 8);
const ORIGIN = 'https://www.pitch-experts.com';
const log = { links: new Set(), blobs: new Set(), on: new Set() };
(async () => {
  const only = process.argv.slice(2);
  const browser = await chromium.launch(); const page = await browser.newPage();
  for (const k in map) for (const li of [0, 1]) {
    if (!map[k][li]) continue; if (only.length && !only.includes(k)) continue;
    const file = k + (li ? 'EN' : 'Neu') + '.dc.html';
    await page.setContent('<!doctype html><html><head></head><body></body></html>');
    const r = await page.evaluate(({ files, file }) => {
      window.__tabsOut = null; window.setTimeout = () => 0; window.requestAnimationFrame = () => 0; window.IntersectionObserver = class { observe() {} disconnect() {} unobserve() {} }; window.MutationObserver = class { observe() {} disconnect() {} };
      class DCLogic { constructor(p) { this.props = p || {}; this.state = {}; } setState(s) { Object.assign(this.state, s); } }
      const used = [], onskip = [];
      function look(scope, p) { p = p.trim(); if (p === 'true') return true; if (p === 'false') return false; let v = scope; for (const k of p.split('.')) { if (v == null) return undefined; v = v[k]; } return v; }
      function interp(str, scope) { return str.replace(/\{\{\s*([^}]+?)\s*\}\}/g, (_, p) => { const v = look(scope, p); return v == null ? '' : (typeof v === 'function' ? '' : v); }); }
      const head = document.createElement('div');
      function compile(name, props) {
        const doc = new DOMParser().parseFromString(files[name], 'text/html');
        const sc = doc.querySelector('script[data-dc-script]');
        if (!used.find(u => u.name === name)) used.push({ name, src: sc.textContent, props });
        const Cls = new Function('DCLogic', sc.textContent + '\nreturn Component;')(DCLogic);
        let inst; try { inst = new Cls(props); } catch (e) { inst = Object.create(Cls.prototype); inst.props = props; inst.state = {}; }
        const vals = Object.assign(Object.create(inst), inst.renderVals());
        try { if (Array.isArray(vals.tabs) && Array.isArray(vals.visible) && vals.tabs[0] && typeof vals.tabs[0].pick === 'function') { const m = {}; const st0 = Object.assign({}, inst.state); for (const t of inst.renderVals().tabs) { t.pick(); m[t.label] = inst.renderVals().visible.map(c => c.href); } inst.state = st0; window.__tabsOut = m; } } catch (e) {}
        const xdc = doc.querySelector('x-dc');
        const helm = xdc.querySelector('helmet'); if (helm) { for (const n of [...helm.children]) head.appendChild(n.cloneNode(true)); helm.remove(); }
        const frag = document.createDocumentFragment();
        for (const n of [...xdc.childNodes]) frag.appendChild(render(n, vals));
        return frag;
      }
      function render(node, scope) {
        if (node.nodeType === 3) return document.createTextNode(interp(node.textContent, scope));
        if (node.nodeType !== 1) return document.createTextNode('');
        const tag = node.tagName.toLowerCase();
        const out = document.createDocumentFragment();
        if (tag === 'sc-for') { const list = look(scope, node.getAttribute('list').replace(/[{}]/g, '')) || []; const as = node.getAttribute('as'); list.forEach((it, i) => { const s2 = Object.assign(Object.create(scope), { [as]: it, $index: i }); for (const c of node.childNodes) out.appendChild(render(c, s2)); }); return out; }
        if (tag === 'sc-if') { if (look(scope, node.getAttribute('value').replace(/[{}]/g, ''))) for (const c of node.childNodes) out.appendChild(render(c, scope)); return out; }
        if (tag === 'dc-import') { const props = {}; for (const a of node.attributes) if (!['name', 'hint-size'].includes(a.name)) props[a.name] = interp(a.value, scope); return compile(node.getAttribute('name') + '.dc.html', props); }
        const e = node.namespaceURI && node.namespaceURI.includes('svg') ? document.createElementNS(node.namespaceURI, node.tagName) : document.createElement(tag);
        for (const a of node.attributes) {
          if (/^on/i.test(a.name)) { if (a.value.includes('{{')) { onskip.push(a.name + '=' + a.value.slice(0, 60)); continue; } }
          try { e.setAttribute(a.name, interp(a.value, scope)); } catch (x) {}
        }
        for (const c of node.childNodes) e.appendChild(render(c, scope));
        return e;
      }
      const body = document.createElement('div'); body.appendChild(compile(file, {}));
      return { head: head.innerHTML, body: body.innerHTML, used, onskip, tabs: window.__tabsOut || null };
    }, { files, file });
    let head = r.head.replace(/<link[^>]*fonts\.g(oogleapis|static)[^>]*>/g, '');
    const srcHead = (files[file].match(/<head>[\s\S]*?<\/head>/) || [''])[0]; const title = (srcHead.match(/<title>[\s\S]*?<\/title>/) || [''])[0]; head = head.replace(/<title>[\s\S]*?<\/title>/g, '');
    const metas = (srcHead.match(/<meta[^>]*>/g) || []).filter(m => !/charset|viewport/.test(m)); head = head.replace(/<meta[^>]*>/g, m => { if (!/charset|viewport/.test(m)) metas.push(m); return ''; });
    const self = map[k][li], other = map[k][1 - li];
    let alt = `<link rel="canonical" href="${ORIGIN}${self}">`;
    if (other) alt += `<link rel="alternate" hreflang="de" href="${ORIGIN}${map[k][0]}"><link rel="alternate" hreflang="en" href="${ORIGIN}${map[k][1]}"><link rel="alternate" hreflang="x-default" href="${ORIGIN}${map[k][0]}">`;
    const scripts = r.used.map(u => `(function(){${u.src}\ntry{new Component(${JSON.stringify(u.props)})}catch(e){console.error(e)}})();`).join('\n');
    let html = `<!DOCTYPE html>\n<html lang="${li ? 'en' : 'de'}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n${title}\n${metas.join('\n')}\n${alt}\n<link rel="preload" href="/assets/fonts/rethink-sans-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="/assets/fonts.css?v=${CSS_V}">\n<style>.cnt.cnt-js{animation:none!important}.cnt.cnt-js::before{content:none!important}.sf-nav{display:none!important}.pe-sc{scrollbar-width:none!important;cursor:grab}.pe-sc::-webkit-scrollbar{display:none!important}.pe-sb{height:3px;border-radius:3px;background:rgba(127,127,127,.3);position:relative;overflow:hidden;margin-top:20px;width:100%;max-width:240px;flex:none}.pe-sb i{position:absolute;top:0;bottom:0;left:0;border-radius:3px;background:currentColor;opacity:.75}</style>\n${head}\n</head>\n<body>\n${r.body}\n<script>class DCLogic{constructor(p){this.props=p||{};this.state={}}setState(s){Object.assign(this.state,s)}}\n${scripts.replace(/<\/script/g, '<\\/script')}</script>\n<script src="/assets/site.js?v=${ASSET_V}" defer></script>\n</body>\n</html>\n`;
    if (k === 'Kontakt') { const mk = require('./form.js'); html = html.replace(/<form[\s\S]*?<\/form>/, mk(li ? 'en' : 'de', 'Datenschutz' + (map.Datenschutz[1] && li ? 'EN' : 'Neu') + '.dc.html')).replace('</head>', '<style>' + mk.css + '</style>\n</head>'); }
    if (r.tabs) html = html.replace('<script src="/assets/site.js', '<script>window.__peTabs=' + JSON.stringify(r.tabs).replace(/</g, '\\u003c') + '</script>\n<script src="/assets/site.js');
    html = html.replace(/(Nächster Termin|Next date): \[[^\]]+\]/g, (m, a) => a === 'Next date' ? 'Dates on request' : 'Termine auf Anfrage');
    html = html.replace(/(["'(=])([A-Za-z0-9]+(?:Neu|EN)\.dc\.html)(#[^"')\s]*)?/g, (m, q, f, h) => { if (url[f] == null) { log.links.add(file + ' -> ' + f); return q + '/' + (h || ''); } return q + url[f] + (h || ''); });
    html = html.split("'/_blob/' + c.dataset.img").join("'/img/' + c.dataset.img + '.webp'");
    html = html.replace(/\/_blob\/([0-9a-f]{16,})/g, (m, id) => { log.blobs.add(id); return '/img/' + id + (IMGV[id]?'-'+IMGV[id]:'') + '.' + (EXT[id]||'webp'); });
    r.onskip.forEach(o => log.on.add(file + ' ' + o));
    const dest = path.join(OUT, self, 'index.html'); fs.mkdirSync(path.dirname(dest), { recursive: true }); fs.writeFileSync(dest, html);
  }
  await browser.close();
  fs.writeFileSync(__dirname + '/blobs_used.txt', [...log.blobs].join('\n'));
  console.log('unmapped links:', [...log.links]); console.log('skipped handlers:', [...log.on]); console.log('blobs', log.blobs.size);
})();
