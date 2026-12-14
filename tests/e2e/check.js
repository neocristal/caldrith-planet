#!/usr/bin/env node
/* Caldrith redaktoriaus patikra naršyklėje (Playwright: Chromium, Firefox, WebKit).
   Naudojimas:  cd app && python3 -m http.server 8000   ir kitame lange:  node tests/e2e/check.js http://localhost:8000/
   Kita naršyklė:  BROWSER=firefox node tests/e2e/check.js …   (chromium – numatytoji, firefox, webkit)
   Kiekvienas patikrinimas spausdina OK arba KLAIDA; išėjimo kodas 1, jei bent vienas nepavyko. */
const { chromium, firefox, webkit, devices } = require('playwright');
const BROWSER = process.env.BROWSER || 'chromium';
const engine = { chromium, firefox, webkit }[BROWSER];
if (!engine) { console.error('Nežinoma naršyklė: ' + BROWSER); process.exit(2); }
const phone = { ...devices['iPhone 13'] }; delete phone.defaultBrowserType;
if (BROWSER === 'firefox') delete phone.isMobile;   // Firefox nepalaiko isMobile
const URL = process.argv[2] || 'http://localhost:8000/';
const OUT = process.argv[3] || '';
const results = [];
const ok = (name, cond, info = '') => { results.push([cond ? 'OK' : 'KLAIDA', name, info]); };

async function fresh(browser, ctxOpts = {}) {
  const ctx = await browser.newContext({ viewport: { width: 1400, height: 1000 }, ...ctxOpts });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto(URL); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats, null, { timeout: 20000 }); await p.waitForTimeout(1500);
  return { ctx, p, errs };
}

(async () => {
  const b = await engine.launch();
  console.log('Naršyklė: ' + BROWSER + ' ' + b.version());

  // 1. Įkėlimas ir trys vaizdai
  { const { ctx, p, errs } = await fresh(b);
    for (const v of ['vWorld', 'vFlat', 'vGlobe']) { await p.click('#' + v); await p.waitForTimeout(400); }
    ok('Puslapis ir trys vaizdai be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 2. Telefonas: išdėstymas, palietimas, dviejų pirštų artinimas
  { const { ctx, p, errs } = await fresh(b, phone);
    const lay = await p.evaluate(() => { const c = document.getElementById('cv').getBoundingClientRect(), a = document.querySelector('aside').getBoundingClientRect(); return [Math.round(c.width), Math.round(c.height), Math.round(a.top), innerWidth, document.documentElement.scrollWidth]; });
    ok('Telefone žemėlapis matomas, puslapis neslenka į šoną', lay[0] > 300 && lay[1] > 200 && lay[4] <= lay[3] + 1, 'drobė ' + lay[0] + '×' + lay[1] + ', plotis ' + lay[4] + '/' + lay[3]);
    await p.click('#vFlat'); await p.waitForTimeout(300);
    const before = await p.evaluate(() => fs);
    await p.evaluate(() => {                         // du pirštai: pradžia 100 px, pabaiga 250 px
      const c = document.getElementById('cv'), r = c.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const ev = (t, id, x, y) => c.dispatchEvent(new PointerEvent(t, { pointerId: id, pointerType: 'touch', clientX: x, clientY: y, bubbles: true, isPrimary: id === 1, button: 0 }));
      ev('pointerdown', 1, cx - 50, cy); ev('pointerdown', 2, cx + 50, cy);
      for (let i = 1; i <= 10; i++) { ev('pointermove', 1, cx - 50 - i * 7.5, cy); ev('pointermove', 2, cx + 50 + i * 7.5, cy); }
      ev('pointerup', 1, cx - 125, cy); ev('pointerup', 2, cx + 125, cy);
    });
    const after = await p.evaluate(() => fs);
    ok('Dviejų pirštų artinimas', after / before > 2, '×' + (after / before).toFixed(2));
    await p.click('#vGlobe'); await p.waitForTimeout(300);
    const g0 = await p.evaluate(() => glam);
    await p.evaluate(() => { const c = document.getElementById('cv'), r = c.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const ev = (t, x) => c.dispatchEvent(new PointerEvent(t, { pointerId: 7, pointerType: 'touch', clientX: x, clientY: cy, bubbles: true, isPrimary: true, button: 0 }));
      ev('pointerdown', cx); for (let i = 1; i <= 8; i++) ev('pointermove', cx - i * 12); ev('pointerup', cx - 96); });
    ok('Gaublio sukimas pirštu', (await p.evaluate(() => glam)) !== g0);
    if (OUT) await p.screenshot({ path: OUT + '/mobile.png' });
    ok('Telefone be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 3. Importas, eksportas, seni duomenys
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(() => {
      const n0 = S.feats.length;
      // Leaflet data.json (kaip pradinis)
      document.getElementById('dTa').value = JSON.stringify({ base_locations: [{ name: 'Testas', type: 'city', x: 7000, y: 7000, color: 'black', icon: null }], user_areas: [{ name: 'Zona', type: 'empire', points: [[7000, 7000], [7100, 7000], [7100, 7100]] }] });
      document.getElementById('dLoad').click();
      const n1 = S.feats.length;
      // GeoJSON eksportas -> importas
      const gj = JSON.parse(expGeo()), polys = gj.features.filter(f => f.geometry.type === 'Polygon').length;
      document.getElementById('dTa').value = JSON.stringify(gj); document.getElementById('dLoad').click();
      return [n0, n1, polys, S.feats.length];
    });
    ok('Leaflet data.json importas', r[1] === r[0] + 2, r[0] + ' → ' + r[1]);
    ok('GeoJSON eksportas → importas', r[3] > r[1] + r[2] * 0.9, 'daugiakampių ' + r[2] + ', objektų ' + r[3]);
    // senas išsaugotas žemėlapis be naujų laukų
    await p.evaluate(() => { const o = fresh(); for (const k of Object.keys(o)) if (/^fix|^carto$|^cities$|^added$|^ctr$/.test(k)) delete o[k]; o.layers = o.layers.filter(l => !['states', 'war', 'currents', 'phys', 'nature', 'winds', 'trails'].includes(l.id)); localStorage.setItem(KEY, JSON.stringify(o)); });
    await p.reload(); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats); await p.waitForTimeout(2500);
    const lay = await p.evaluate(() => S.layers.map(l => l.id));
    ok('Senas išsaugotas žemėlapis pasikrauna', errs.length === 0 && lay.includes('land'), errs.join('; '));
    await ctx.close(); }

  // 4. Versijos: išsaugoti, pakeisti, atkurti
  { const { ctx, p, errs } = await fresh(b);
    await p.fill('#vName', 'testas'); await p.click('#vSave'); await p.waitForTimeout(400);
    const n0 = await p.evaluate(() => S.feats.length);
    await p.evaluate(() => { S.feats = S.feats.slice(0, 10); changed(); });
    await p.evaluate(() => { const v = [...document.querySelectorAll('#vList .ver')].find(d => d.textContent.includes('testas')); v.querySelector('button').click(); });
    await p.waitForTimeout(800);
    ok('Versija atkuriama', (await p.evaluate(() => S.feats.length)) === n0 && errs.length === 0);
    await ctx.close(); }

  // 5. Didelis žemėlapis: 20 000 ženklų, piešimo greitis, saugojimas kai localStorage pilnas
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(() => {
      const kinds = ['forest', 'mountain', 'hills', 'conifer', 'swamp', 'desert'];
      for (let i = 0; i < 20000; i++) { const x = 3000 + Math.random() * 9000, y = 3000 + Math.random() * 8000; S.feats.push({ id: S.nid++, l: 'relief', t: 'pt', p: [[Math.round(x), Math.round(y)]], n: '', ic: 'sym:' + kinds[i % 6], u: 3 + Math.random() * 2, g: 'big' + (i % 300) }); }
      ensureLayer('relief', { name: 'Reljefas', stroke: '#2b2620', fill: '#7fae6b', fo: 0, w: 1 });
      const t = {}; for (const v of ['flat', 'world', 'globe']) { view = v; fit(); const a = performance.now(); for (let k = 0; k < 3; k++) { v === 'flat' ? drawFlat() : v === 'world' ? drawWorld() : drawGlobe(); } t[v] = Math.round((performance.now() - a) / 3); }
      view = 'flat'; return [S.feats.length, t, JSON.stringify(S).length];
    });
    ok('20 000 ženklų – piešimas', Math.max(...Object.values(r[1])) < 400, 'ms: ' + JSON.stringify(r[1]) + ', dydis ' + Math.round(r[2] / 1024) + ' KB');
    await p.evaluate(() => { Storage.prototype.setItem = function () { throw new DOMException('kvota', 'QuotaExceededError'); }; S.feats.push({ id: S.nid++, l: 'user', t: 'pt', p: [[7000, 7000]], n: 'ŽYMA', ic: 'sym:city' }); save(); });
    await p.waitForTimeout(2000);
    const msg = await p.textContent('#ssave');
    await p.reload(); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats); await p.waitForTimeout(3000);
    const back = await p.evaluate(() => S.feats.some(f => f.n === 'ŽYMA'));
    ok('Kai localStorage pilnas – saugoma ir atkuriama iš IndexedDB', back, msg);
    ok('Didelis žemėlapis be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 6. Valstybė per 180° dienovidinį ir prie ašigalio; SVG su piešiniais; lapo centras
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(() => {
      const ring = []; for (let lo = 160; lo <= 200; lo += 5) ring.push(fromLonLat(lo > 180 ? lo - 360 : lo, 20)); for (let lo = 200; lo >= 160; lo -= 5) ring.push(fromLonLat(lo > 180 ? lo - 360 : lo, -10));
      ensureRegion('states'); S.feats.push({ id: S.nid++, l: 'states', t: 'poly', p: ring, n: 'Dienovidinija', c: '#3f6fa0' });
      const pole = []; for (let lo = -180; lo < 180; lo += 20) pole.push(fromLonLat(lo, 80)); S.feats.push({ id: S.nid++, l: 'war', t: 'poly', p: pole, st: 'battle' });
      S.feats.push({ id: S.nid++, l: 'user', t: 'pt', p: [fromLonLat(5, 5)], n: '', ic: 'sym:mountain', u: 4 }, { id: S.nid++, l: 'user', t: 'pt', p: [fromLonLat(8, 5)], n: 'Miestas', ic: 'sym:city' });
      ensureRegion('war'); view = 'world'; fit(); drawWorld(); view = 'globe'; drawGlobe(); view = 'flat'; drawFlat();
      const svg = expSvg(); return [svg.includes('<symbol'), (svg.match(/<use /g) || []).length];
    });
    await p.click('#vWorld'); await p.waitForTimeout(400); if (OUT) await p.screenshot({ path: OUT + '/dateline.png', clip: { x: 0, y: 46, width: 1100, height: 926 } });
    ok('Valstybė per 180° ir zona ties ašigaliu – be klaidų', errs.length === 0, errs.join('; '));
    ok('SVG eksportas su ikonų piešiniais', r[0] && r[1] > 0, '<use>: ' + r[1]);
    const c = await p.evaluate(() => { const ll0 = lonlat(W / 2, H / 2); S.ctr = [45, 20]; PH.eqc = null; const ll1 = lonlat(W / 2, H / 2), xy = ll2xy(ll1[0], ll1[1]), q = fromLonLat(-100, 33), back = lonlat(q[0], q[1]); return [ll0, ll1, xy, back]; });
    ok('Lapo centras perkeliamas į 45° Š, 20° R', Math.abs(c[1][1] - 45) < 0.01 && Math.abs(c[1][0] - 20) < 0.01, JSON.stringify(c[1].map(v => +v.toFixed(2))));
    ok('Koordinatės pirmyn ir atgal sutampa', Math.abs(c[2][0] - 7368) < 2 && Math.abs(c[3][0] + 100) < 0.05 && Math.abs(c[3][1] - 33) < 0.05, JSON.stringify(c[3].map(v => +v.toFixed(3))));
    await ctx.close(); }

  // 7. Failas kompiuteryje: kiekvienas pakeitimas įrašomas į pasirinktą failą (File System Access API pakeičiamas netikru failu)
  { const ctx = await b.newContext({ viewport: { width: 1400, height: 1000 } });
    await ctx.addInitScript(() => {
      window.__fileWrites = [];
      const h = { name: 'testas.json', kind: 'file',
        createWritable: async () => { let buf = ''; return { write: async d => { buf += d; }, close: async () => { window.__fileWrites.push(buf); } }; },
        queryPermission: async () => 'granted', requestPermission: async () => 'granted', getFile: async () => new File([window.__fileWrites.at(-1) || '{}'], 'testas.json') };
      window.showSaveFilePicker = async () => h; window.showOpenFilePicker = async () => [h];
    });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    await p.goto(URL); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats, null, { timeout: 20000 }); await p.waitForTimeout(800);
    await p.click('#fSave'); await p.waitForTimeout(300);
    await p.evaluate(() => { S.feats.push({ id: S.nid++, l: 'user', t: 'pt', p: [[7100, 7100]], n: 'FAILE', ic: 'sym:city' }); changed(); });
    await p.waitForTimeout(1500);
    const r = await p.evaluate(() => { const w = window.__fileWrites, last = w.length ? JSON.parse(w.at(-1)) : null; return [w.length, !!last && last.feats.some(f => f.n === 'FAILE'), document.getElementById('fMsg').textContent]; });
    ok('Išsaugoti į failą – pakeitimas įrašomas į failą', r[0] >= 2 && r[1], 'įrašų ' + r[0] + '; ' + r[2]);
    await p.click('#fUnlink');                       // atsiejus failas nebekeičiamas
    await p.evaluate(() => { S.feats = S.feats.filter(f => f.n !== 'FAILE'); changed(); }); await p.waitForTimeout(1500);
    await p.click('#fOpen'); await p.waitForTimeout(1500);
    const n = await p.evaluate(() => [S.feats.filter(f => f.n === 'FAILE').length, FILE.live]);
    ok('Atidaryti failą – žemėlapis įkeliamas iš failo ir vėl susiejamas', n[0] === 1 && n[1] && errs.length === 0, 'FAILE: ' + n[0] + (errs.length ? '; ' + errs.join('; ') : ''));
    await ctx.close(); }

  await b.close();
  const w = Math.max(...results.map(r => r[1].length));
  for (const [s, n, i] of results) console.log((s === 'OK' ? '  OK     ' : '  KLAIDA ') + n.padEnd(w) + (i ? '  ' + i : ''));
  const bad = results.filter(r => r[0] !== 'OK').length;
  console.log(`\n${results.length - bad}/${results.length} patikrinimų sėkmingi`);
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
