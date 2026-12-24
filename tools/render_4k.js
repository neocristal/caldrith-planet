#!/usr/bin/env node
/* 4K žemėlapiai (3840×2160 WebP) iš redaktoriaus: visas pasaulis ir artinami etapai.
 *
 *   python3 tools/serve.py &            (prievadas 31101)
 *   node tools/render_4k.js http://localhost:31101/ maps/4k
 *
 * Etapai: L0 – visas pasaulis; L1 – 2×2; L2 – 4×4 kadrai, kuriuose yra sausumos (ne daugiau --max2);
 * papildomos vietos – maps/4k/plan.json masyve "extra": [{"name":"…","lon":…,"lat":…,"span":…}]
 * Pagal nutylėjimą prieš piešiant perkuriama tapyta kartografija (kaip „🎨 Perkurti kartografiją“): reljefas, upės,
 * kalnų grandinės, miškai, gyvenvietės, keliai, srovės; --icons – senasis ikonų stilius, --no-nature – nieko neperkurti; --q=0.88 – WebP kokybė.
 * (span – kadro plotis ilgumos laipsniais; 360 = visas pasaulis, 45 = 8 kartus artimiau).
 * Lapo (skeno) projekcija: {"name":…,"view":"flat","cx":…,"cy":…,"mw":…,"pw":2880,"ph":3840} – centras ir plotis lapo taškais, kadro dydis px. */
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const URL = process.argv[2] || 'http://localhost:31101/', OUT = process.argv[3] || 'maps/4k';
const MAX2 = +(process.argv.find(a => a.startsWith('--max2=')) || '--max2=8').slice(7);
const Q = +(process.argv.find(a => a.startsWith('--q=')) || '--q=0.88').slice(4), PAINT = !process.argv.includes('--icons');
const slug = s => String(s).normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^0-9A-Za-z]+/g, '_').replace(/^_|_$/g, '').toLowerCase();
function grid(level) {                       // kadrų centrai: 2^L stulpelių, eilučių – kiek reikia 180° uždengti
  const span = 360 / 2 ** level, h = span * 9 / 16, rows = Math.max(1, Math.ceil(180 / h - 1e-9)), out = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c < 2 ** level; c++) {
    const lat = rows === 1 ? 0 : (90 - h / 2) - r * (180 - h) / (rows - 1);
    out.push({ lon: -180 + span / 2 + c * span, lat, span, r, c });
  }
  return out;
}
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const planF = path.join(OUT, 'plan.json'), plan = (() => { try { return JSON.parse(fs.readFileSync(planF, 'utf8')); } catch (e) { if (e.code === 'ENOENT') return {}; throw e; } })();   // be „patikrink, tada skaityk“ lenktynių
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1600, height: 900 } });
  await p.goto(URL); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats && window.EG4K, null, { timeout: 30000 });
  await p.waitForTimeout(2500);
  if (!process.argv.includes('--no-nature')) {     // reljefas, upės, gamta, gyvenvietės, keliai, srovės – kaip redaktoriaus „Perkurti viską“
    await p.evaluate(pt => rebuildAll({ paint: pt }), PAINT);
    console.log(await p.evaluate(() => document.getElementById('clrMsg').textContent));
  }
  const jobs = [{ name: 'Pasaulis', lon: 0, lat: 0, span: 360 }];
  for (const g of grid(1)) jobs.push({ name: [['Šiaurės vakarai', 'Šiaurės rytai'], ['Pietvakariai', 'Pietryčiai']][g.r][g.c], ...g });
  const l2 = [];
  for (const g of grid(2)) { const land = await p.evaluate(o => EG4K.land(o), g); if (land > 0) l2.push({ ...g, land }); }
  l2.sort((a, b) => b.land - a.land);
  for (const g of l2.slice(0, MAX2)) jobs.push({ name: (await p.evaluate(o => EG4K.name(o), g)) || (Math.abs(g.lat).toFixed(0) + '° ' + (g.lat >= 0 ? 'Š' : 'P') + ' ' + Math.abs(g.lon).toFixed(0) + '° ' + (g.lon >= 0 ? 'R' : 'V')), ...g });
  for (const e of plan.extra || []) jobs.push(e);
  const items = [], used = new Set();
  for (const j of jobs) {
    const meta = await p.evaluate(o => EG4K.meta(o), j);
    let file = 'L' + meta.level + '_' + slug(j.name); while (used.has(file)) file += '_' + (j.c ?? used.size); used.add(file); file += '.webp';
    const t0 = Date.now(), bytes = await p.evaluate(async ([o, q]) => Array.from(await EG4K.webp(o, q)), [j, Q]);
    fs.writeFileSync(path.join(OUT, file), Buffer.from(bytes));
    const par = items.filter(it => it.view !== 'flat' && it.span_deg > meta.span_deg * 1.01 && (() => { let lo = meta.center[0]; const bb = it.bounds_deg; while (lo < bb[0]) lo += 360; while (lo > bb[2]) lo -= 360; return lo >= bb[0] && meta.center[1] >= bb[1] && meta.center[1] <= bb[3]; })()).sort((a, b) => a.span_deg - b.span_deg)[0];
    items.push({ ...meta, file, name: j.name, parent: meta.view === 'flat' ? null : par ? par.file : null, created: undefined });
    console.log(file.padEnd(40), (bytes.length / 1048576).toFixed(2) + ' MB', (Date.now() - t0) + ' ms');
  }
  await b.close();
  fs.writeFileSync(path.join(OUT, 'manifest.json'), JSON.stringify({ planet: 'Caldrith', radius_km: +(6371 * 1.3).toFixed(1), projection: 'equirectangular (lon/lat)', size_px: [3840, 2160], style: 'viduramžių pergamentas', generated: new Date().toISOString().slice(0, 10), items }, null, 2) + '\n');
  try { fs.writeFileSync(planF, JSON.stringify({ note: 'Papildomos vietos 4K kadrams: name, lon, lat (laipsniais), span – kadro plotis ilgumos laipsniais.', extra: [] }, null, 2) + '\n', { flag: 'wx' }); } catch (e) { if (e.code !== 'EEXIST') throw e; }   // sukuriamas tik jei dar nėra (atominiu būdu)
})().catch(e => { console.error(e); process.exit(1); });
