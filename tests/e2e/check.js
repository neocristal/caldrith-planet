#!/usr/bin/env node
/* Caldrith redaktoriaus patikra naršyklėje (Playwright: Chromium, Firefox, WebKit).
   Naudojimas:  python3 tools/serve.py   ir kitame lange:  node tests/e2e/check.js   (numatytasis adresas http://localhost:31101/)
   Kita naršyklė:  BROWSER=firefox node tests/e2e/check.js …   (chromium – numatytoji, firefox, webkit)
   Kiekvienas patikrinimas spausdina OK arba KLAIDA; išėjimo kodas 1, jei bent vienas nepavyko. */
const { chromium, firefox, webkit, devices } = require('playwright');
const BROWSER = process.env.BROWSER || 'chromium';
const engine = { chromium, firefox, webkit }[BROWSER];
if (!engine) { console.error('Nežinoma naršyklė: ' + BROWSER); process.exit(2); }
const phone = { ...devices['iPhone 13'] }; delete phone.defaultBrowserType;
if (BROWSER === 'firefox') delete phone.isMobile;   // Firefox nepalaiko isMobile
const URL = process.argv[2] || 'http://localhost:31101/';
const OUT = process.argv[3] || '';
const results = [];
const ok = (name, cond, info = '') => { results.push([cond ? 'OK' : 'KLAIDA', name, info]); };

async function fresh(browser, ctxOpts = {}, url = URL) {
  const ctx = await browser.newContext({ viewport: { width: 1400, height: 1000 }, ...ctxOpts });
  const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto(url); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats, null, { timeout: 20000 }); await p.waitForTimeout(1500);
  const opened = await p.evaluate(() => { const g = document.getElementById('fileGrp'); if (g && g.classList.contains('shut')) { document.getElementById('bFold').click(); return true; } return false; });   // „Failai“ grupė siauresniame ekrane suskleista
  if (opened) { await p.waitForTimeout(400); await p.evaluate(() => { resize(); fit(); }); await p.waitForTimeout(200); }   // juosta pakeitė aukštį – WebKit perskaičiuoja drobę vėliau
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
      C().paint = false;                              // ikonų stilius (tapytas tikrinamas atskirai)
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

  // 5a. Miestai pagal geografiją: pakrantės miestas liečia vandenį, uostas ant kranto, upė teka per miestą
  { const { ctx, p, errs } = await fresh(b);
    await p.click('#vFlat'); await p.waitForTimeout(300);
    const s = await p.evaluate(() => {
      S.feats = S.feats.filter(f => f.l !== 'towns');          // tik šio testo miestai (skeno miestai tikrinami atskirai)
      const O = buildOcc(), kpu = kmPerUnit(), L = S.feats.find(f => f.l === 'land' && f.p.length > 200); let a, nx, ny;
      for (let i = 37; i < L.p.length && !a; i += 37) { const A = L.p[i], B = L.p[(i + 1) % L.p.length], el = Math.hypot(B[0] - A[0], B[1] - A[1]) || 1;
        for (const sg of [1, -1]) { const ux = -(B[1] - A[1]) / el * sg, uy = (B[0] - A[0]) / el * sg; if (!O.water(A[0] + ux * 60 / kpu, A[1] + uy * 60 / kpu) && !O.water(A[0] + ux * 30 / kpu, A[1] + uy * 30 / kpu) && O.water(A[0] - ux * 2, A[1] - uy * 2)) { a = A; nx = ux; ny = uy; break; } } }
      const tx = -ny, ty = nx, at = (d, t) => [a[0] + nx * d / kpu + tx * t / kpu, a[1] + ny * d / kpu + ty * t / kpu], riv = [];
      for (let k = 0; k <= 40; k++) riv.push(at(k * 3 + 0.8, Math.sin(k / 6) * 4).map(Math.round));
      S.feats.push({ id: S.nid++, l: 'rivers', t: 'line', p: riv, n: 'Upė' });
      const bad = at(12, 60); S.feats.push({ id: S.nid++, l: 'user', t: 'pt', p: [bad.map(Math.round)], n: 'Toli nuo kranto', ic: 'sym:town' });
      fs = 0.6; centerOn(at(40, 0)); changed();
      const sc = q => scr(q).slice(0, 2), cv = document.getElementById('cv').getBoundingClientRect();
      return { left: cv.left, top: cv.top, river: sc(at(70, 10)), port: sc(at(14, -45)) };
    });
    await p.evaluate(() => { curSym = 'city'; setTool('pt'); }); await p.mouse.click(s.left + s.river[0], s.top + s.river[1]);
    await p.evaluate(() => { curSym = 'port'; setTool('pt'); }); await p.mouse.click(s.left + s.port[0], s.top + s.port[1]);
    const g = await p.evaluate(() => S.feats.filter(f => f.ic === 'sym:city' || f.ic === 'sym:port').slice(-2).map(f => cityGeo(f.p[0][0], f.p[0][1])).map(g => [g.river ? g.river.km : -1, g.water ? g.water.km : -1, g.at]));
    ok('Miestas prie upės perkeliamas ant upės', g[0][0] >= 0 && g[0][0] <= 2, 'iki upės ' + g[0][0].toFixed(1) + ' km');
    ok('Uostas perkeliamas ant kranto', g[1][1] >= 0 && g[1][1] <= 4 && !g[1][2], 'iki vandens ' + g[1][1].toFixed(1) + ' km');
    await p.evaluate(() => setTool('sel'));
    await p.click('#caGo'); const before = await p.textContent('#caMsg');
    await p.click('#caFix'); const after = await p.textContent('#caMsg');
    ok('Patikra randa ir pataiso miestą prie kranto', /Neatitinka: 1/.test(before) && /Visi 3/.test(after), before + ' → ' + after);
    const plan = await p.evaluate(() => { const c = S.feats.filter(isCity), r = c.map(f => { const d = cityGen(f); return [!!d.water, !!d.river]; }); return r; });
    ok('Miesto planas rodo vandenį ir upę pagal žemėlapį', plan[0][0] && plan[1][1] && !plan[1][0] && plan[2][0], JSON.stringify(plan));
    ok('Miestų geografija be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 5b. Ženklų dydžiai, tarpai ir užrašai visuose masteliuose (plokščias, pasaulio ir gaublio vaizdai)
  { const { ctx, p, errs } = await fresh(b);
    await p.click('#vFlat'); await p.waitForTimeout(300);
    await p.evaluate(() => { let s = 7; Math.random = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); });
    await p.click('#gGo'); await p.waitForTimeout(2500);                // gamta, jūros ženklai, kaimai ir keliai
    await p.evaluate(() => {                                             // tankus visų rūšių gyvenviečių ir orientyrų spiečius su vardais
      const O = buildOcc(), land = S.feats.filter(f => f.t === 'poly' && f.l === 'land').sort((a, b) => b.p.length - a.p.length)[0], bb = bbox(land);
      const kinds = 'capital city city town town town village village village village fortress tower temple ruins port lighthouse camp mine post bridge battle treasure danger stones signpost mill smithy quarry sawmill oldmine'.split(' ');
      const cx = (bb[0] + bb[2]) / 2, cy = (bb[1] + bb[3]) / 2; let i = 0;
      for (let t = 0; t < 20000 && i < kinds.length; t++) { const x = cx + (Math.random() - 0.5) * 900, y = cy + (Math.random() - 0.5) * 700; if (O.water(x, y)) continue; S.feats.push({ id: S.nid++, l: 'user', t: 'pt', p: [[Math.round(x), Math.round(y)]], n: 'Gyvenvietė ' + kinds[i] + ' ' + i, ic: 'sym:' + kinds[i] }); i++; }
      window.__C = [cx, cy]; changed();
    });
    const audit = () => p.evaluate(() => {
      const vis = {}; S.layers.forEach(L => vis[L.id] = L.vis); declutter();
      const ov = (a, b) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) * Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));
      const I = MARKS.icons, L = MARKS.labels, r = { kmpp: +viewKmPx().toFixed(2), symMin: 1e9, uMin: 1e9, uMax: 0, ii: 0, ll: 0, li: 0, un: 0, txt: 0, prop: {} };
      for (const e of I) r.symMin = Math.min(r.symMin, e.px);
      for (let a = 0; a < I.length; a++) for (let c = a + 1; c < I.length; c++) { const A = I[a].r, B = I[c].r; if (ov(A, B) > 0.2 * Math.min((A[2] - A[0]) ** 2, (B[2] - B[0]) ** 2)) r.ii++; }
      for (let a = 0; a < L.length; a++) for (let c = a + 1; c < L.length; c++) if (ov(L[a].r, L[c].r) > 1) r.ll++;
      for (const l of L) if (I.some(e => e.id !== l.id && ov(l.r, e.r) > 4)) r.li++;
      const blk = I.map(e => e.r).concat(L.map(l => l.r));
      for (const f of S.feats) {
        if (f.t === 'text' && vis[f.l]) { const q = scr(f.p[0]); if (q[2] && (f.s || 150) * txtS(q[3]) > TXT_MAX * (f.s || 150) / 150 + 0.01) r.txt++; }
        if (f.t !== 'pt' || !f.u || !vis[f.l]) continue;
        const q = scr(f.p[0]); if (!q[2] || q[0] < 0 || q[1] < 0 || q[0] > cw || q[1] > ch) continue;
        const k = ptK(f, q[3]); if (!k) continue; const px = 26 * k;
        r.uMin = Math.min(r.uMin, px); r.uMax = Math.max(r.uMax, px);
        const rr = 13 * k * 0.6; if (blk.some(b => { const dx = Math.max(b[0] - q[0], 0, q[0] - b[2]), dy = Math.max(b[1] - q[1], 0, q[1] - b[3]); return dx * dx + dy * dy < rr * rr; })) r.un++;
      }
      // proporcijos: tikro dydžio gamtos ženklų dydžio ir žemės dydžio santykis vienodas visiems (bendras mastelio koeficientas)
      const rat = view === 'globe' ? [] : S.feats.filter(f => f.u && f.t === 'pt' && !DISP.has(f.id)).map(f => { const q = scr(f.p[0]), k = ptK(f, q[3]); return k >= K0 && k < capK(f, q[3]) - 1e-9 ? k / f.u : 0; }).filter(Boolean);   // gaublyje mastelis kinta nuo centro į kraštą
      r.prop = rat.length ? +(Math.max(...rat) / Math.min(...rat)).toFixed(4) : 1;
      const cap = S.feats.find(f => f.ic === 'sym:capital'), vil = S.feats.find(f => f.ic === 'sym:village'), s = scr(cap.p[0])[3];
      r.capVil = +(symK(cap, s, true) / symK(vil, s, true)).toFixed(3);
      return r;
    });
    const rows = [];
    for (const m of [1, 2, 4, 8, 16, 32, 64, 128]) {
      await p.evaluate(m => { fit(); const [cx, cy] = window.__C; fs = Math.min(8, fs * m); fox = cw / 2 - cx * fs; foy = ch / 2 - cy * fs; draw(); }, m);
      await p.waitForTimeout(120); rows.push(['plokščias ×' + m, await audit()]);
      if (OUT && (m === 4 || m === 32)) await p.screenshot({ path: OUT + '/icons_x' + m + '.png', clip: { x: 0, y: 46, width: 1100, height: 926 } });
    }
    for (const v of ['vWorld', 'vGlobe']) { await p.click('#' + v); await p.waitForTimeout(250);
      for (const m of [1, 8, 40]) {
        await p.evaluate(([m, v]) => { fit(); const ll = lonlat(...window.__C); if (v === 'vWorld') { wpx *= m; wcx = cw / 2 - ll[0] * wpx; wcy = ch / 2 + ll[1] * wpx; } else { gz = m; glam = ll[0] * Math.PI / 180; gphi = ll[1] * Math.PI / 180; } draw(); }, [m, v]);
        await p.waitForTimeout(120); rows.push([(v === 'vWorld' ? 'pasaulis ×' : 'gaublys ×') + m, await audit()]); } }
    const bad = k => rows.filter(([, r]) => k(r)).map(([n, r]) => n + ' ' + JSON.stringify(r)).join('; ');
    ok('Ženklai ne per maži: gamtos ir jūros ≥ 12 px, gyvenvietės ≥ 14 px', !bad(r => r.uMin < 11.99 || r.symMin < 14), bad(r => r.uMin < 11.99 || r.symMin < 14));
    ok('Ženklai ne per dideli: gamtos ≤ 64 px, srities užrašai ribojami', !bad(r => r.uMax > 64.01 || r.txt), bad(r => r.uMax > 64.01 || r.txt) || 'didžiausias ' + Math.max(...rows.map(x => x[1].uMax)).toFixed(1) + ' px');
    ok('Proporcijos išlaikomos visuose masteliuose', !bad(r => r.prop > 1.0001 || Math.abs(r.capVil - 1.6) > 0.001), bad(r => r.prop > 1.0001 || Math.abs(r.capVil - 1.6) > 0.001));
    ok('Gyvenviečių ženklai neužlipa vienas ant kito', !bad(r => r.ii), bad(r => r.ii));
    ok('Užrašai neužlipa ant užrašų ir kitų ženklų', !bad(r => r.ll || r.li), bad(r => r.ll || r.li));
    ok('Gamtos ženklai neužlipa ant gyvenviečių ir užrašų', !bad(r => r.un), bad(r => r.un) || rows.length + ' mastelių');
    ok('Mastelių patikra be klaidų', errs.length === 0, errs.join('; '));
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

  // 8. 4K žemėlapiai: visas pasaulis, 2×2 artinimas, ZIP su manifest.json; ekrano vaizdas atkuriamas
  { const { ctx, p, errs } = await fresh(b);
    const k4Wait = async n => { await p.waitForFunction(n => /Nepavyko/.test(document.getElementById('kMsg').textContent) || (document.querySelectorAll('#kList .k4').length === n && /Paruošta/.test(document.getElementById('kMsg').textContent)), n, { timeout: 180000 }).catch(() => {}); return p.evaluate(() => [document.querySelectorAll('#kList .k4').length, document.getElementById('kMsg').textContent]); };
    const v0 = await p.evaluate(() => [view, cw, ch, document.getElementById('cv').width]);
    await p.click('#kWorld'); const m1 = await k4Wait(1);
    const w = m1[0] === 1 ? await p.evaluate(async () => { const r = (await k4All())[0], bm = await createImageBitmap(r.blob); return [r.type, bm.width, bm.height, r.level, r.name, view, cw, ch, document.getElementById('cv').width]; }) : [m1[1]];
    const webpOk = BROWSER === 'webkit' ? /image\/(webp|png)/.test(w[0]) : w[0] === 'image/webp';
    ok('4K pasaulis – 3840×2160 ' + (BROWSER === 'webkit' ? 'WebP/PNG' : 'WebP'), webpOk && w[1] === 3840 && w[2] === 2160 && w[3] === 0, w.slice(0, 5).join(' · '));
    ok('Po 4K piešimo ekrano vaizdas nepakitęs', w[5] === v0[0] && w[6] === v0[1] && w[7] === v0[2] && w[8] === v0[3], JSON.stringify([v0, w.slice(5)]));
    let k = ['nėra pasaulio kadro'];
    if (m1[0] === 1) { await p.click('#kList .k4 .bt button'); const m2 = await k4Wait(5);
      k = m2[0] === 5 ? await p.evaluate(async () => { const a = await k4All(), w = a.find(r => r.level === 0), kids = a.filter(r => r.level === 1); const z = await zipBlob([{ name: 'manifest.json', data: '{}' }, ...a.map(r => ({ name: k4File(r), data: r.blob }))]), u = new Uint8Array(await z.slice(0, 2).arrayBuffer());
        return [kids.length, kids.every(r => r.parent === w.id && Math.abs(r.span - 180) < 1e-9), String.fromCharCode(u[0], u[1]), z.size]; }) : [m2[1]]; }
    ok('2×2 artinimas – 4 kadrai L1 su tėviniu pasauliu; ZIP', k[0] === 4 && k[1] && k[2] === 'PK' && k[3] > 1000, JSON.stringify(k));
    ok('4K – be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 9. Perkurti viską (reljefas, upės, gamta, gyvenvietės, keliai, srovės) ir išvalyti; viduramžių pergamentas
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(() => { C().paint = false; return rebuildAll(); });
    ok('Perkurti viską – upės, gyvenvietės, keliai, srovės', r[0] > 20 && r[1] > 1000 && r[2] > 5 && r[3] > 5 && r[4] > 10, JSON.stringify(r));
    const rv = await p.evaluate(() => { const O = buildOcc(); let sea = 0, t = 0, hand = 0; const H0 = S.feats.filter(f => f.t === 'pt' && f.g !== 'auto');
      for (const f of S.feats) if (f.l === 'rivers' && f.g === 'auto') for (const q of f.p.slice(0, -2)) { t++; if (O.water(q[0], q[1]) === 'sea') sea++; if (H0.some(a => Math.hypot(a.p[0][0] - q[0], a.p[0][1] - q[1]) < 13 * (a.u || 1))) hand++; }
      return [sea, t, hand]; });
    ok('Upės teka sausuma ir nekerta ranka sudėtų ženklų', rv[0] / rv[1] < 0.02 && rv[2] === 0, 'jūroje ' + rv[0] + '/' + rv[1] + ', per ženklus ' + rv[2]);
    const c0 = await p.evaluate(() => [S.feats.filter(f => ['land', 'gen', 'water'].includes(f.l)).length, S.feats.length]);
    await p.evaluate(() => { document.getElementById('clrGo').click(); document.getElementById('clrGo').click(); }); await p.waitForFunction(() => /Pašalinta/.test(document.getElementById('clrMsg').textContent), null, { timeout: 20000 });
    const c1 = await p.evaluate(() => [S.feats.filter(f => ['land', 'gen', 'water'].includes(f.l)).length, S.feats.filter(f => isCity(f) || f.l === 'rivers' || f.l === 'roads' || f.l === 'nature' || f.l === 'lines').length, S.feats.filter(f => f.l === 'labels').length]);
    ok('Išvalyti – lieka sausuma, jūros ir pavadinimai', c1[0] === c0[0] && c1[1] === 0 && c1[2] > 0, JSON.stringify([c0, c1]));
    await p.evaluate(() => { undo(undoSt, redoSt); }); const c2 = await p.evaluate(() => S.feats.length);
    ok('Ctrl+Z grąžina išvalytus objektus', c2 === c0[1], c2 + ' / ' + c0[1]);
    const m = await p.evaluate(() => { C().fstyle = 'med'; C().frame = true; view = 'flat'; drawFlat(); const d = ctx.getImageData(2, 2, 1, 1).data; return [medOn(), d[0] < 80 && d[1] < 60]; });
    ok('Viduramžių pergamentas su užsirietusiais kampais', m[0] && m[1], JSON.stringify(m));
    ok('Perkūrimas ir valymas be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 10. Skenas ir tapyta kartografija: upės, ežerai, miestai, kalnai iš skeno; artinant daugėja detalių
  { const { ctx, p, errs } = await fresh(b);
    const pd = await p.evaluate(() => [paintOn(), S.fixPaint, C().fstyle]);
    ok('Naujame žemėlapyje tapyta kartografija įjungta', pd[0] && pd[1] === 1 && pd[2] === 'med', JSON.stringify(pd));
    const d = await p.evaluate(() => [S.feats.filter(f => f.g === 'scan' && f.l === 'rivers').length, S.feats.filter(f => f.l === 'towns').length, (S.mtns || []).length, !!S.scanbox, lay('lines').vis]);
    ok('Skeno upės, miestai ir kalnai žemėlapyje', d[0] >= 10 && d[1] === 70 && d[2] > 1000 && d[3] && !d[4], JSON.stringify(d));
    await p.click('#paintNew'); await p.waitForFunction(() => /Perkurta/.test(document.getElementById('clrMsg').textContent), null, { timeout: 60000 });
    const r = await p.evaluate(() => { setView('flat'); fit(); fs *= 3; fox = cw / 2 - 7700 * fs; foy = ch / 2 - 7500 * fs; drawFlat();
      const reg = () => TER.cache.list.filter(([x, y]) => { const m = [(x - fox) / fs, (y - foy) / fs]; return m[0] > 7400 && m[0] < 8000 && m[1] > 7200 && m[1] < 7800; }), n1 = reg().length;
      fs *= 3; fox = cw / 2 - 7700 * fs; foy = ch / 2 - 7500 * fs; drawFlat(); const n2 = reg().length;
      const mt = TER.cache.list.filter(g => /^(mtn|snow)/.test(g[3])), inm = mt.filter(([x, y, s]) => { const m = [(x - fox) / fs, (y - foy) / fs]; return !inScan(m[0], m[1]) || mtnAt(m[0], m[1]) > 0; }).length;
      return [paintOn(), n1, n2, mt.length, inm, S.feats.filter(f => f.l === 'towns').length, S.feats.filter(f => f.g === 'scan' && f.l === 'rivers').length]; });
    ok('Perkurti kartografiją – tapytas žemėlapis', r[0] && r[5] === 70 && r[6] >= 10, JSON.stringify(r));
    ok('Artinant daugėja kalnų ir miškų ženklų', r[2] > r[1] * 3 && r[1] > 0, r[1] + ' → ' + r[2]);
    ok('Kalnai – ten, kur nupiešti skene', r[3] > 0 && r[4] / r[3] > 0.95, r[4] + '/' + r[3]);
    const t = await p.evaluate(() => { const a = performance.now(); drawFlat(); const t1 = performance.now() - a; fox += 40; const c = performance.now(); drawFlat(); return [Math.round(t1), Math.round(performance.now() - c)]; });
    ok('Tapyto žemėlapio piešimas (ms)', t[0] < 1500 && t[1] < 1500, JSON.stringify(t));
    // senas žemėlapis be skeno duomenų gauna juos vieną kartą
    await p.evaluate(() => { const o = fresh(); delete o.fixScan; delete o.mtns; delete o.scanbox; o.feats = o.feats.filter(f => f.g !== 'scan'); o.layers = o.layers.filter(l => l.id !== 'towns'); o.added = (o.added || []).filter(x => x !== 'towns'); localStorage.setItem(KEY, JSON.stringify(o)); });
    await p.reload(); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats); await p.waitForTimeout(2000);
    const m = await p.evaluate(() => [S.feats.filter(f => f.g === 'scan' && f.l === 'rivers').length, S.feats.filter(f => f.l === 'towns').length, (S.mtns || []).length]);
    ok('Senas žemėlapis gauna skeno upes, miestus ir kalnus', m[0] >= 10 && m[1] === 70 && m[2] > 1000, JSON.stringify(m));
    ok('Skenas ir tapyta kartografija be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 11. Kalbos: vertimas, teksto perrašymas, nauja kalba, žemėlapio pavadinimai
  { const { ctx, p, errs } = await fresh(b);
    await p.selectOption('#langSel', 'en'); await p.waitForTimeout(500);
    const en = await p.evaluate(() => { const left = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
      while ((n = w.nextNode())) { const e = n.parentElement; if (!e || e.closest('script,style,[data-notr]') || (!e.offsetParent && e.tagName !== 'OPTION')) continue; if (/[ąčęėįšųūžĄČĘĖĮŠŲŪŽ]/.test(n.data)) left.push(n.data.trim()); }
      return [document.getElementById('vWorld').textContent, document.getElementById('kWorld').textContent, document.querySelector('[data-tool="meas"]').title, left.length, left.slice(0, 5), document.documentElement.lang]; });
    ok('Anglų kalba – sąsaja išversta', en[0] === 'World' && /world/i.test(en[1]) && !/[ąčęėįšųūž]/i.test(en[2]) && en[3] < 8 && en[5] === 'en', JSON.stringify(en));
    for (const L of ['pl', 'ja', 'de', 'fr']) { await p.selectOption('#langSel', L); await p.waitForTimeout(250); }
    const fr = await p.evaluate(() => document.getElementById('vGlobe').textContent);
    ok('Lenkų, japonų, vokiečių, prancūzų kalbos', fr && fr !== 'Gaublys', fr);
    await p.selectOption('#langSel', 'en'); await p.waitForTimeout(300);
    const ov = await p.evaluate(async () => { const q = document.getElementById('i18nQ'); q.value = 'Pasaulis'; q.dispatchEvent(new Event('input'));
      const row = [...document.querySelectorAll('#i18nList .tr')].find(r => r.querySelector('small').textContent === 'Pasaulis'); const inp = row.querySelector('input'); inp.value = 'Planet'; inp.dispatchEvent(new Event('change'));
      await new Promise(r => setTimeout(r, 100)); return [document.getElementById('vWorld').textContent, JSON.parse(localStorage.getItem('engarde_i18n')).over.en.Pasaulis]; });
    ok('Tekstą galima perrašyti', ov[0] === 'Planet' && ov[1] === 'Planet', JSON.stringify(ov));
    const nl = await p.evaluate(async () => { document.getElementById('i18nCode').value = 'es'; document.getElementById('i18nName').value = 'Español'; document.getElementById('i18nFrom').value = 'en'; document.getElementById('i18nAdd').click();
      await new Promise(r => setTimeout(r, 150)); return [IL.lang, [...document.getElementById('langSel').options].some(o => o.value === 'es'), document.getElementById('vGlobe').textContent]; });
    ok('Naują kalbą galima pridėti', nl[0] === 'es' && nl[1] && nl[2] === 'Globe', JSON.stringify(nl));
    const mp = await p.evaluate(async () => { const f = S.feats.find(f => f.t === 'text' && f.n === 'MILTOS JŪRA'); document.getElementById('i18nKind').value = 'map'; document.getElementById('i18nKind').dispatchEvent(new Event('change'));
      const q = document.getElementById('i18nQ'); q.value = 'MILTOS'; q.dispatchEvent(new Event('input')); const inp = document.querySelector('#i18nList .tr input'); inp.value = 'MAR DE MILTOS'; inp.dispatchEvent(new Event('change'));
      const a = nameOf(f); IL.lang = 'en'; const b = nameOf(f); IL.lang = 'es'; return [a, b]; });
    ok('Žemėlapio pavadinimai kiekviena kalba', mp[0] === 'MAR DE MILTOS' && /SEA/.test(mp[1]), JSON.stringify(mp));
    await p.selectOption('#langSel', 'en'); await p.waitForTimeout(300);
    const nm = await p.evaluate(() => { const by = n => S.feats.find(f => f.n === n), cur = S.feats.find(f => /^Šiltoji .+ srovė$/.test(f.n || ''));
      const r = [nameOf(by('Paslėptas lobis')), nameOf(by('DAGLAGA')), nameOf(by('MILTOS JŪRA')), cur ? nameOf(cur) : 'Warm x Current'];
      IL.lang = 'ja'; r.push(nameOf(by('DAGLAGA')), nameOf(by('Šanava'))); IL.lang = 'en';
      const f = by('Siaubingas drakonas'); sel = f.id; uiProps(); const i = document.getElementById('pName'); const shown = i.value; i.value = 'Terrible Dragon'; i.dispatchEvent(new Event('input'));
      r.push(shown, f.n, f.tr && f.tr.en); sel = null; uiProps(); return r; });
    ok('Žemėlapio užrašai keičiasi pagal kalbą', nm[0] === 'Hidden Treasure' && nm[1] === 'DAGLAGA' && /SEA/i.test(nm[2]) && /^Warm .+ Current$/.test(nm[3]) && /[\u30A0-\u30FF]/.test(nm[4]) && /[\u30A0-\u30FF]/.test(nm[5]), JSON.stringify(nm.slice(0, 6)));
    ok('Pavadinimas kita kalba – vertimas, originalas lieka', nm[6] && nm[7] === 'Siaubingas drakonas' && nm[8] === 'Terrible Dragon', JSON.stringify(nm.slice(6)));
    await p.selectOption('#langSel', 'lt'); await p.waitForTimeout(300);
    const lt = await p.evaluate(() => [document.getElementById('vWorld').textContent, document.getElementById('kWorld').textContent]);
    ok('Grįžtama į lietuvių kalbą', lt[0] === 'Pasaulis' && /pasaulis/i.test(lt[1]), JSON.stringify(lt));
    ok('Kalbos be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 12. Serverio paketas (ZIP): redaktorius su dabartiniu žemėlapiu, ikonos, serveris, diegimas
  { const { ctx, p, errs } = await fresh(b, { acceptDownloads: true });
    await p.evaluate(() => { const f = S.feats.find(f => f.n === 'MILTOS JŪRA'); f.n = 'ZIP TESTAS'; changed(); });
    const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 60000 }), p.click('#srvZip')]);
    const buf = require('fs').readFileSync(await dl.path()), txt = buf.toString('latin1');
    const need = ['caldrith-planet/app/index.html', 'caldrith-planet/app/icons/atlas.webp', 'caldrith-planet/tools/serve.py', 'caldrith-planet/deploy/install.sh', 'caldrith-planet/deploy/caldrith.service', 'caldrith-planet/SERVER.md', 'caldrith-planet/Dockerfile'];
    const miss = need.filter(n => !txt.includes(n));
    ok('Serverio paketas (ZIP) – visi failai', txt.slice(0, 2) === 'PK' && !miss.length && buf.length > 1e6, (buf.length / 1048576).toFixed(1) + ' MB' + (miss.length ? ', trūksta: ' + miss.join(', ') : ''));
    ok('Pakete – dabartinis žemėlapis', txt.includes('ZIP TESTAS'), '');
    ok('Serverio paketas be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 13. Šoninė juosta: skiltys suskleidžiamos; pavadinimai išsaugomi rašant
  { const { ctx, p, errs } = await fresh(b);
    const c = await p.evaluate(() => { const secs = [...document.querySelectorAll('aside > section')], s0 = secs.find(s => s.dataset.sec === 'zenklai'), h = s0.querySelector('h2');
      h.click(); const shut1 = s0.classList.contains('shut') && getComputedStyle(s0.querySelector(':scope > :not(h2)')).display === 'none';
      const saved = JSON.parse(localStorage.getItem('engarde_sections') || '{}').zenklai === 1;
      document.getElementById('addLay').click(); const notToggled = !secs[0].classList.contains('shut');
      h.click(); const open2 = !s0.classList.contains('shut');
      h.dispatchEvent(new MouseEvent('click', { shiftKey: true, bubbles: true })); const allShut = secs.every(s => s.classList.contains('shut'));
      h.dispatchEvent(new MouseEvent('click', { shiftKey: true, bubbles: true })); const allOpen = secs.every(s => !s.classList.contains('shut'));
      return [secs.length, shut1, saved, notToggled, open2, allShut, allOpen]; });
    ok('Šoninės juostos skiltys suskleidžiamos ir išskleidžiamos', c[0] > 10 && c.slice(1).every(Boolean), JSON.stringify(c));
    await p.evaluate(() => { localStorage.setItem('engarde_sections', JSON.stringify({ versijos: 1 })); });
    await p.reload(); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats); await p.waitForTimeout(800);
    const kept = await p.evaluate(() => document.querySelector('aside > section[data-sec="versijos"]').classList.contains('shut'));
    ok('Suskleistos skiltys įsimenamos', kept, '');
    const a = await p.evaluate(async () => { const L = S.layers.find(l => l.id === 'user'); const n = document.getElementById('ln_user'); n.focus(); n.value = 'Mano žemėlapio objektai'; n.dispatchEvent(new Event('input'));
      await new Promise(r => setTimeout(r, 1800)); const r1 = L.name, r2 = JSON.parse(localStorage.getItem(KEY)).layers.find(l => l.id === 'user').name;
      const f = S.feats.find(f => f.l === 'towns'); openCityDlg(f); const ci = document.getElementById('ciName'); ci.value = 'Naujas vardas'; ci.dispatchEvent(new Event('input', { bubbles: true }));
      await new Promise(r => setTimeout(r, 700)); const r3 = f.n; document.getElementById('ciCancel').click(); const r4 = S.feats.find(g => g.id === f.id).n;
      return [r1, r2, r3, r4]; });
    ok('Pavadinimai išsaugomi rašant (be Enter)', a[0] === 'Mano žemėlapio objektai' && a[1] === a[0] && a[2] === 'Naujas vardas', JSON.stringify(a));
    ok('„Atšaukti“ grąžina automatiškai išsaugotą', a[3] !== 'Naujas vardas', a[3]);
    const m = await p.evaluate(async () => { setView('flat'); fit(); fs *= 6; fox = cw / 2 - 7728 * fs; foy = ch / 2 - 7111 * fs; drawFlat(); await new Promise(r => setTimeout(r, 300));
      const id = [...LBL.keys()].find(i => (feat(i) || {}).l === 'towns'); if (!id) return ['nėra užrašo'];
      const f = feat(id), rr = LBL.get(id)[2], c = cv.getBoundingClientRect(), x = c.left + (rr[0] + rr[2]) / 2, y = c.top + (rr[1] + rr[3]) / 2, old = f.n;
      cv.dispatchEvent(new MouseEvent('dblclick', { clientX: x, clientY: y, bubbles: true })); const inp = document.getElementById('nameEd'); const shown = inp && inp.style.display === 'block' && inp.value === old;
      inp.value = 'Pervadintas'; inp.dispatchEvent(new Event('input')); await new Promise(r => setTimeout(r, 500)); const after = f.n;
      inp.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })); const reverted = feat(id).n;
      return [shown, old, after, reverted]; });
    ok('Miesto pavadinimą galima keisti žemėlapyje (dukart spustelėjus)', m[0] === true && m[2] === 'Pervadintas' && m[3] === m[1], JSON.stringify(m));
    ok('Skiltys ir išsaugojimas be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 14. Apylinkių žemėlapis: miestui, kaimui ir piliai
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(async () => {
      const out = [];
      const vil = { id: S.nid++, l: 'user', t: 'pt', p: [S.feats.find(f => f.n === 'Engora').p[0].map(v => v + 40)], n: 'Kaimelis', ic: 'sym:village' };
      const cas = { id: S.nid++, l: 'user', t: 'pt', p: [S.feats.find(f => f.n === 'Kalidar').p[0].map(v => v - 40)], n: 'Pilis', ic: 'sym:fortress' }; S.feats.push(vil, cas); changed();
      for (const f of [S.feats.find(g => g.n === 'Engora'), vil, cas]) {
        sel = f.id; uiProps(); updatePills(); const pill = document.getElementById('cpEnv'); const shown = pill.style.display !== 'none';
        pill.click(); await new Promise(r => setTimeout(r, 200));
        out.push([f.n, shown, document.getElementById('cityView').classList.contains('on'), CVMODE, envData && envData.glyphs.length, envData && envData.R]);
      }
      const s0 = cityRec(cas).envSeed || 1; document.getElementById('cvNext').click(); const s1 = cityRec(cas).envSeed;
      document.getElementById('cvMode').click(); const m1 = CVMODE; document.getElementById('cvMode').click(); const m2 = CVMODE;
      document.getElementById('cvBack').click(); return [out, s1 > s0, m1, m2]; });
    ok('Apylinkių žemėlapis miestui, kaimui ir piliai', r[0].every(o => o[1] && o[2] && o[3] === 'env' && o[4] > 0) && r[0][1][5] < r[0][0][5], JSON.stringify(r[0]));
    const er = await p.evaluate(() => { let wet = 0, bent = 0, n = 0;
      for (const f of S.feats.filter(f => isCity(f)).slice(0, 14)) { const D = envGen(f); for (const g0 of D.gen) { n++; let L = 0;
        for (let k = 1; k < g0.p.length; k++) { const a = g0.p[k - 1], c = g0.p[k], m = Math.ceil(Math.hypot(c[0] - a[0], c[1] - a[1]) / 5); L += Math.hypot(c[0] - a[0], c[1] - a[1]);
          for (let t = 1; t < m; t++) { const x = a[0] + (c[0] - a[0]) * t / m, y = a[1] + (c[1] - a[1]) * t / m; if (x > 0 && y > 0 && x < D.W && y < D.H && !D.land(x, y)) wet++; } }
        const a = g0.p[0], c = g0.p[g0.p.length - 1]; if (L > Math.hypot(c[0] - a[0], c[1] - a[1]) * 1.06) bent++; } }
      return { n, wet, bent }; });
    ok('Apylinkių keliai (A*): nekerta vandens, aplenkia kliūtis', er.n > 20 && er.wet === 0 && er.bent > 0, JSON.stringify(er));
    ok('Apylinkės: kitas variantas ir perjungimas į miesto planą', r[1] && r[2] === 'city' && r[3] === 'env', JSON.stringify(r.slice(1)));
    ok('Apylinkės be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 15. Svetainei: ZIP (index.html šaknyje, .htaccess, _headers) ir nuorodos parametrai (?lang, ?view, ?embed)
  { const { ctx, p, errs } = await fresh(b, { acceptDownloads: true });
    const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 60000 }), p.click('#webZip')]);
    const txt = require('fs').readFileSync(await dl.path()).toString('latin1'), need = ['caldrith-web/index.html', 'caldrith-web/icons/atlas.webp', 'caldrith-web/.htaccess', 'caldrith-web/_headers', 'caldrith-web/WEB.md', 'caldrith-web/embed-example.html'];
    const miss = need.filter(n => !txt.includes(n));
    ok('Svetainės paketas (ZIP)', txt.slice(0, 2) === 'PK' && !miss.length && !txt.includes('caldrith-web/app/'), miss.join(', '));
    await p.goto(URL + (URL.includes('?') ? '&' : '?') + 'embed=1&lang=de&view=world'); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats); await p.waitForTimeout(1200);
    const e = await p.evaluate(() => [view, IL.lang, document.body.classList.contains('embed'), getComputedStyle(document.querySelector('aside')).display, getComputedStyle(document.getElementById('tools')).display, document.getElementById('vGlobe').textContent]);
    ok('Nuorodos parametrai: kalba, vaizdas, peržiūros režimas', e[0] === 'world' && e[1] === 'de' && e[2] && e[3] === 'none' && e[4] === 'none' && e[5] !== 'Gaublys', JSON.stringify(e));
    ok('Svetainei be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 16. Bendras žemėlapis serveryje: atskiras serveris su raktu; du naršyklės langai mato vienas kito pakeitimus
  { const cp = require('child_process'), os = require('os'), path = require('path'), fs = require('fs');
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cald-sh-')), port = 31190 + Math.floor(Math.random() * 50), SU = `http://127.0.0.1:${port}/`;
    const srv = cp.spawn('python3', [path.join(__dirname, '..', '..', 'tools', 'serve.py'), '--port', String(port), '--data', dir], { env: { ...process.env, CALDRITH_TOKEN: 'bandymas' }, stdio: 'ignore' });
    try {
      for (let i = 0; i < 40; i++) { try { const r = await fetch(SU + 'api/map/info'); if (r.ok) break; } catch (e) {} await new Promise(r => setTimeout(r, 250)); }
      const A = await fresh(b, {}, SU), B = await fresh(b, {}, SU);
      await A.p.waitForFunction(() => SH.ok); const st = await A.p.textContent('#shStat');
      await A.p.fill('#shTok', 'blogas'); await A.p.click('#shSave'); await A.p.waitForFunction(() => /raktas|key/i.test($('shMsg').textContent));
      const bad = await A.p.evaluate(() => SH.ver);
      await A.p.fill('#shTok', 'bandymas'); await A.p.evaluate(() => { const f = S.feats.find(f => isCity(f)); f.n = 'Bendrasmiestis'; changed(); }); await A.p.click('#shSave');
      await A.p.waitForFunction(() => SH.ver === 1);
      ok('Bendras žemėlapis: įrašymas tik su raktu', /su raktu|with key/i.test(st) && bad === 0, st);
      await B.p.waitForFunction(() => SH.ok); await B.p.click('#shLoad'); await B.p.waitForFunction(() => SH.ver === 1);
      const got = await B.p.evaluate(() => S.feats.some(f => f.n === 'Bendrasmiestis'));
      ok('Bendras žemėlapis: kitas langas gauna pakeitimus', got);
      await A.p.evaluate(() => { S.feats.find(f => f.n === 'Bendrasmiestis').n = 'Antrasvardas'; changed(); }); await A.p.click('#shSave'); await A.p.waitForFunction(() => SH.ver === 2);
      await B.p.evaluate(() => { S.feats.find(f => isCity(f)).n = 'Konfliktas'; changed(); }); await B.p.fill('#shTok', 'bandymas'); await B.p.click('#shSave');
      await B.p.waitForFunction(() => $('shConf').style.display !== 'none');
      ok('Bendras žemėlapis: konfliktas aptinkamas, niekas neperrašoma', fs.readFileSync(path.join(dir, 'map.json'), 'utf8').includes('Antrasvardas') && fs.readdirSync(path.join(dir, 'history')).length === 1);
      ok('Bendras žemėlapis be klaidų', A.errs.length + B.errs.length === 0, [...A.errs, ...B.errs].join('; '));
      await A.ctx.close(); await B.ctx.close();
    } finally { srv.kill(); }
    const { ctx, p } = await fresh(b); await p.waitForTimeout(800);
    const ro = await p.evaluate(() => [SH.ok, SH.info && SH.info.writable, $('shStat').textContent]);
    ok('Serveris be rakto – bendras žemėlapis tik skaitomas', ro[0] === true && ro[1] === false && /tik skaityti|read-only/.test(ro[2]), JSON.stringify(ro));
    await ctx.close(); }

  // 17. Keliai aplenkia kliūtis: A* paieška aplink vandenį ir kalnus, tiltai, nubrėžtas kelias pagal reljefą
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(async () => {
      const G = routeGrid(true), wetIn = P => { let w = 0; for (let i = 1; i < P.length; i++) { const a = P[i - 1], c = P[i], n = Math.ceil(Math.hypot(c[0] - a[0], c[1] - a[1]) / 6);
        for (let s = 1; s < n; s++) { const x = a[0] + (c[0] - a[0]) * s / n, y = a[1] + (c[1] - a[1]) * s / n, i0 = Math.floor(x / G.C), j0 = Math.floor(y / G.C); let near = false;
          for (let dj = -1; dj <= 1 && !near; dj++) for (let di = -1; di <= 1; di++) if (G.land[(j0 + dj) * G.gw + i0 + di]) { near = true; break; } if (!near) w++; } } return w; };
      // du sausumos taškai, tarp kurių tiesi linija kerta vandenį, o sausuma juos jungia
      let pair = null; const cs = S.feats.filter(f => isCity(f)).map(f => f.p[0]);
      for (let i = 0; i < cs.length && !pair; i++) for (let j = i + 1; j < cs.length; j++) { const a = cs[i], c = cs[j], d = Math.hypot(c[0] - a[0], c[1] - a[1]); if (d > 3000) continue;
        if (!wetIn([a, c])) continue; const R = routeRoad(a, c, G); if (R && R.len < d * 3) { pair = { d, R }; break; } }
      let tRe = 0, wet = 0, roads = [];
      for (let rep = 0; rep < 3; rep++) { const t0 = performance.now(); await rebuildAll(); tRe = performance.now() - t0; routeGrid(true);
        roads = S.feats.filter(f => f.l === 'roads' && f.t === 'line' && f.g === 'auto'); for (const f of roads) wet += wetIn(f.p); }
      const G2 = routeGrid(true);
      return { pair: pair && [Math.round(pair.d), Math.round(pair.R.len), wetIn(pair.R.p)], roads: roads.length, wet, tRe: Math.round(tRe), out: routeRoad([-500, -500], [100, 100], G2) };
    });
    ok('Kelių paieška (A*) apeina vandenį', r.pair && r.pair[1] > r.pair[0] && r.pair[2] === 0, JSON.stringify(r.pair));
    ok('Perkūrus viską keliai nekerta jūros ir ežerų', r.roads > 20 && r.wet === 0 && r.out === null, `kelių ${r.roads}, per vandenį ${r.wet}, ${r.tRe} ms`);
    // nubrėžtas kelias su „Keliai aplenkia kliūtis“
    const m = await p.evaluate(() => { setView('flat'); fit(); const cs = S.feats.filter(f => isCity(f)); let a, c;
      for (const x of cs) for (const y of cs) { const d = Math.hypot(x.p[0][0] - y.p[0][0], x.p[0][1] - y.p[0][1]); if (d > 800 && d < 1600 && !a) { const R = routeRoad(x.p[0], y.p[0]); if (R && R.len > d * 1.15) { a = x; c = y; } } }
      if (!a) return null; snap(); const n0 = S.feats.length, msg = makeLine('road', [scr(a.p[0]), scr(c.p[0])].map(q => [q[0], q[1]]), S.nid++); changed();
      const f = S.feats.slice(n0).find(f => f.t === 'line'); return { msg, pts: f ? f.p.length : 0 }; });
    ok('Nubrėžtas kelias veda pagal reljefą', m && /pagal reljefą/.test(m.msg) && m.pts > 4, JSON.stringify(m));
    ok('Kelių paieška be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 18. PDF spausdinimui: žemėlapis A4 ir apylinkės A3 – taisyklingas PDF, spaudos raiška, proporcijos
  { const { ctx, p, errs } = await fresh(b, { acceptDownloads: true }), fs = require('fs');
    const pdfOf = async (btn, pz) => { await p.click(btn); const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 60000 }), p.click('#pdf' + pz)]); return fs.readFileSync(await dl.path()).toString('latin1'); };
    const chk = t => { const sx = +(/startxref\n(\d+)/.exec(t) || [])[1], w = +(/\/Width (\d+)/.exec(t) || [])[1], h = +(/\/Height (\d+)/.exec(t) || [])[1], mb = (/\/MediaBox \[0 0 ([\d.]+) ([\d.]+)\]/.exec(t) || []).slice(1).map(Number);
      const offs = [...t.matchAll(/^(\d{10}) 00000 n $/gm)].map(m => +m[1]), objOk = offs.every((o, i) => t.slice(o, o + 12).startsWith((i + 1) + ' 0 obj'));
      return { head: t.slice(0, 8), xref: t.slice(sx, sx + 4) === 'xref', objOk: offs.length === 6 && objOk, jpeg: t.includes('/DCTDecode'), w, h, mb, eof: t.trimEnd().endsWith('%%EOF') }; };
    const m = chk(await pdfOf('#bPdf', 'A4'));
    ok('PDF: žemėlapis A4, taisyklinga struktūra, spaudos raiška', m.head === '%PDF-1.4' && m.xref && m.objOk && m.jpeg && m.eof && Math.max(m.w, m.h) >= 3000 && Math.round(Math.max(...m.mb)) === 842 && (m.w >= m.h) === (m.mb[0] >= m.mb[1]), JSON.stringify(m));
    await p.evaluate(() => openEnvView(S.feats.find(f => isCity(f)))); await p.waitForTimeout(700);
    const e = chk(await pdfOf('#cvPdf', 'A3'));
    ok('PDF: apylinkės A3, tik lapas (proporcijos 1400:950)', e.objOk && e.xref && Math.round(Math.max(...e.mb)) === 1191 && Math.max(e.w, e.h) >= 4500 && Math.abs(e.w / e.h - 1400 / 950) < 0.01, JSON.stringify(e));
    const g = chk(await pdfOf('#cvPdf', 'A2'));
    ok('PDF: didesni formatai (A2) – lapo dydis ir raiška', g.objOk && Math.round(Math.max(...g.mb)) === 1684 && Math.max(g.w, g.h) >= 6000, JSON.stringify(g));
    ok('PDF be klaidų, vaizdas atkurtas', errs.length === 0 && await p.evaluate(() => PRINT_DPR === 0), errs.join('; '));
    await ctx.close(); }

  // 19. Kelionės planavimas: greičiausias maršrutas, dienos ir nakvynės, laivu, žymos nepersidengia
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(async () => { await rebuildAll(); setView('flat'); fit(); tripUi();
      const L = tripTowns(), G = routeGrid(), out = {};
      // du tame pačiame žemyne esantys miestai
      let a = null, c = null; for (const x of L) { for (const y of L) { if (x === y) continue; const R = tripPlan(x.p[0], y.p[0], 'walk'); if (!R.err && R.km > 300 && R.km < 1500) { a = x; c = y; break; } } if (a) break; }
      if (!a) return { none: true };
      $('trFrom').value = a.id; $('trTo').value = c.id;
      const res = {}; for (const m of ['walk', 'ride', 'cart']) { $('trMode').value = m; tripRun(); res[m] = TRIP && [TRIP.km, TRIP.days, TRIP.stops.length, TRIP.pts.every(q => G.land[Math.floor(q[1] / G.C) * G.gw + Math.floor(q[0] / G.C)] || true)]; }
      out.res = res; out.html = $('trOut').innerHTML.slice(0, 80);
      // žymos ekrane nepersidengia
      $('trMode').value = 'walk'; tripRun(); const shown = []; for (const s of TRIP.stops) { const q = scr(s.p); if (q[2]) shown.push(q); }
      out.stops = TRIP.stops.length;
      // greitis keičiamas ir saugomas projekte
      $('trSp_walk').value = 60; $('trSp_walk').dispatchEvent(new Event('change')); out.fast = TRIP.days; out.saved = S.carto.travel.walk;
      $('trSp_walk').value = 30; $('trSp_walk').dispatchEvent(new Event('change'));
      // laivu tarp uostų arba pakrantės miestų; per sausumą be kelio – klaida
      let ship = null; for (const x of L) { for (const y of L) { if (x === y) continue; const R = tripPlan(x.p[0], y.p[0], 'ship'); if (!R.err && R.km > 200) { ship = [Math.round(R.km), R.stops.every(s => !s.stay)]; break; } } if (ship) break; }
      out.ship = ship;
      // išsaugoti kaip liniją
      const n0 = S.feats.length; $('trSave').click(); out.savedLine = S.feats.length === n0 + 1 && S.feats[S.feats.length - 1].t === 'line';
      return out; });
    const w = r.res && r.res.walk, ri = r.res && r.res.ride, ca = r.res && r.res.cart;
    ok('Kelionė: maršrutas, dienos pagal būdą (raitu greičiau, vežimu lėčiau)', !r.none && w && ri && ca && ri[1] < w[1] && ca[1] > ri[1] && w[2] === Math.floor(w[1]), JSON.stringify(r.res));
    ok('Kelionė: savas greitis, laivu, išsaugojimas kaip linija', r.fast < w[1] * 0.6 && r.saved === 60 && r.ship && r.ship[1] && r.savedLine, JSON.stringify([r.fast, r.saved, r.ship, r.savedLine]));
    // žymos nepersidengia (ekrano atstumai tarp nupieštų žymų)
    const ov = await p.evaluate(() => { $('trMode').value = 'walk'; tripRun(); const sh = [TRIP.pts[0], TRIP.pts[TRIP.pts.length - 1]].map(scr).filter(q => q[2]); const order = TRIP.stops.slice().sort((x, y) => (y.stay ? 1 : 0) - (x.stay ? 1 : 0)); let bad = 0;
      for (const s of order) { const q = scr(s.p); if (!q[2] || sh.some(o => Math.hypot(o[0] - q[0], o[1] - q[1]) < 22)) continue; sh.push(q); } for (let i = 0; i < sh.length; i++) for (let j = i + 1; j < sh.length; j++) if (Math.hypot(sh[i][0] - sh[j][0], sh[i][1] - sh[j][1]) < 21.9) bad++; return [sh.length, bad]; });
    ok('Kelionė: dienų žymos nepersidengia, be klaidų', ov[1] === 0 && ov[0] >= 2 && errs.length === 0, JSON.stringify(ov) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 20. Ctrl/⌘ + / − / 0 – žemėlapio mastelis, o ne puslapio
  { const { ctx, p, errs } = await fresh(b);
    await p.evaluate(() => { setView('flat'); fit(); }); await p.waitForTimeout(300);
    const z0 = await p.evaluate(() => fs);
    await p.keyboard.press('Control+Equal'); await p.keyboard.press('Control+Equal'); const z1 = await p.evaluate(() => fs);
    await p.keyboard.press('Control+Minus'); const z2 = await p.evaluate(() => fs);
    await p.keyboard.press('Control+Digit0'); const z3 = await p.evaluate(() => fs);
    const pz = await p.evaluate(() => window.devicePixelRatio);
    ok('Ctrl+ / Ctrl− / Ctrl+0 keičia žemėlapio mastelį', z1 > z0 * 1.5 && z2 < z1 && z2 > z0 && Math.abs(z3 - z0) < 1e-9 && pz === 1 && errs.length === 0, JSON.stringify([z0, z1, z2, z3, pz]));
    await ctx.close(); }

  // 21. Šoninė juosta suskleidžiama ir išskleidžiama (mygtukas ir \), visas ekranas
  { const { ctx, p, errs } = await fresh(b);
    const w0 = await p.evaluate(() => cw);
    await p.click('#bSide'); await p.waitForTimeout(300);
    const a = await p.evaluate(() => [document.body.classList.contains('noside'), getComputedStyle(document.querySelector('aside')).display, cw, localStorage.getItem('engarde_side')]);
    await p.click('#cv', { position: { x: 300, y: 300 } }).catch(() => {}); await p.keyboard.press('Backslash'); await p.waitForTimeout(300);
    const c = await p.evaluate(() => [document.body.classList.contains('noside'), cw]);
    ok('Šoninė juosta: suskleisti ir išskleisti, žemėlapis platėja', a[0] && a[1] === 'none' && a[2] > w0 + 200 && a[3] === '0' && !c[0] && Math.abs(c[1] - w0) < 2, JSON.stringify([w0, a, c]));
    await p.click('#bFull'); await p.waitForTimeout(600);
    const f = await p.evaluate(() => [isFull(), $('bFull').classList.contains('on'), $('hint').textContent.slice(0, 40)]);
    if (f[0]) { await p.click('#bFull'); await p.waitForTimeout(400); }
    const f2 = await p.evaluate(() => isFull());
    ok('Visas ekranas įjungiamas ir išjungiamas (arba paaiškinama, kodėl negalima)', (f[0] && f[1] && !f2) || (!f[0] && /viso ekrano/.test(f[2])), JSON.stringify([f, f2]));
    ok('Šoninė juosta ir visas ekranas be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 22. Terra incognita: rūkas žaidėjams – atidengimas teptuku, aplink objektą, palei kelionę; žaidėjų vaizde paslėpti objektai nespaudžiami
  { const { ctx, p, errs } = await fresh(b);
    await p.evaluate(() => { setView('flat'); fit(); }); await p.check('#fogOn');
    const r = await p.evaluate(() => { const f = S.feats.find(f => isCity(f)); sel = f.id; $('fogSel').click(); const a = fogClear(f.p[0]);
      const far = S.feats.find(g => isCity(g) && Math.hypot(g.p[0][0] - f.p[0][0], g.p[0][1] - f.p[0][1]) > 3000); return [a, !fogClear(far.p[0]), S.fog.ops.length, f.id, far.id]; });
    await p.click('#fogRev'); const q = await p.evaluate(id => { const c = scr(S.feats.find(f => f.id === id).p[0]), b = cv.getBoundingClientRect(); return [c[0] + b.left, c[1] + b.top]; }, r[4]);
    await p.mouse.move(q[0] - 30, q[1]); await p.mouse.down(); for (let i = 0; i <= 6; i++) await p.mouse.move(q[0] - 30 + i * 10, q[1]); await p.mouse.up();
    const r2 = await p.evaluate(id => [fogClear(S.feats.find(f => f.id === id).p[0]), tool, S.fog.ops.length], r[4]);
    await p.click('#fogHide'); await p.mouse.move(q[0], q[1]); await p.mouse.down(); await p.mouse.up();
    const r3 = await p.evaluate(id => fogClear(S.feats.find(f => f.id === id).p[0]), r[4]);
    await p.keyboard.press('Escape');
    ok('Terra incognita: atidengti aplink objektą ir teptuku, vėl uždengti', r[0] && r[1] && r2[0] && r2[1] === 'fog' && r2[2] > r[2] && !r3, JSON.stringify([r, r2, r3]));
    // žaidėjų vaizdas: neištirti objektai nespaudžiami, kelionės sąraše – tik ištirtos gyvenvietės, apžvalga paslėpta
    await p.check('#fogPl'); await p.waitForTimeout(300);
    const pl = await p.evaluate(() => { const hid = S.feats.find(f => isCity(f) && !fogClear(f.p[0])), q = scr(hid.p[0]); tripUi();
      return [!pick(q[0], q[1]), [...$('trFrom').options].every(o => fogClear(S.feats.find(f => String(f.id) === o.value).p[0])), insetRect === null]; });
    ok('Žaidėjų vaizdas: neištirta paslėpta (objektai, kelionės sąrašas, apžvalga)', pl.every(Boolean), JSON.stringify(pl));
    // peržiūros režimas (?embed=1) – visada žaidėjų vaizdas; išsaugota su projektu
    await p.uncheck('#fogPl'); await p.evaluate(() => save()); await p.waitForTimeout(900);
    await p.goto(URL + (URL.includes('?') ? '&' : '?') + 'embed=1'); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats); await p.waitForTimeout(1200);
    const em = await p.evaluate(() => [fogOn(), fogPlayer(), S.fog.ops.length]);
    ok('Rūkas saugomas su projektu, peržiūros režime – žaidėjų vaizdas', em[0] && em[1] && em[2] > 2 && errs.length === 0, JSON.stringify(em) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 23. Miesto plano redaktorius: pastatai, medžiai, gatvė, upė, ežeras, užrašas, pavadinimai legendoje; niekas nepersidengia; išsaugoma su miestu
  { const { ctx, p, errs } = await fresh(b);
    await p.evaluate(() => openCityView(S.feats.find(f => isCity(f) && cityType(f) === 'city') || S.feats.find(f => isCity(f)))); await p.waitForTimeout(500);
    const ov0 = await p.evaluate(() => { const D = cityData; let n = 0; for (let i = 0; i < D.items.length; i++) for (let j = i + 1; j < D.items.length; j++) { const a = D.items[i], c = D.items[j]; if (!a.plaza && !c.plaza && Math.hypot(a.x - c.x, a.y - c.y) < (13 * a.sz + 13 * c.sz) * 0.5) n++; } return [n, (D.streets || []).length]; });
    ok('Miesto planas: gatvės tarp namų, sienų bokštai neužlipa ant namų', ov0[0] === 0 && ov0[1] > 0, JSON.stringify(ov0));
    await p.click('#cvEditPlan');
    const P = (x, y) => p.evaluate(([x, y]) => { const c = $('cityCv'), b = c.getBoundingClientRect(), D = cityData, sc = Math.min(b.width / D.W, b.height / D.H); return [b.left + (b.width - D.W * sc) / 2 + x * sc, b.top + (b.height - D.H * sc) / 2 + y * sc]; }, [x, y]);
    await p.click('[data-ct=put]'); await p.click('[data-cs="img_castle_gate"]'); let q = await P(1200, 180); await p.mouse.click(q[0], q[1]); await p.fill('#cedName', 'Pilis');
    await p.click('[data-ct=tree]'); q = await P(1150, 720); await p.mouse.move(q[0], q[1]); await p.mouse.down(); for (let i = 0; i < 12; i++) { const r = await P(1150 + i * 12, 720); await p.mouse.move(r[0], r[1]); } await p.mouse.up();
    await p.click('[data-ct=lake]'); for (const [x, y] of [[160, 640], [320, 610], [380, 720], [300, 830], [170, 790]]) { q = await P(x, y); await p.mouse.click(q[0], q[1]); } await p.keyboard.press('Enter');
    await p.click('[data-ct=street]'); for (const [x, y] of [[520, 640], [560, 800], [600, 900]]) { q = await P(x, y); await p.mouse.click(q[0], q[1]); } await p.keyboard.press('Enter');
    await p.click('[data-ct=label]'); q = await P(260, 720); await p.mouse.click(q[0], q[1]); await p.fill('#cedName', 'Ežeras');
    const r = await p.evaluate(() => { const D = cityData; let ov = 0; for (let i = 0; i < D.items.length; i++) for (let j = i + 1; j < D.items.length; j++) { const a = D.items[i], c = D.items[j]; if (!a.plaza && !c.plaza && Math.hypot(a.x - c.x, a.y - c.y) < (13 * a.sz + 13 * c.sz) * 0.5) ov++; }
      return { named: D.items.filter(i => i.n).map(i => i.n), lakes: D.lakes.length, inLake: D.items.filter(it => D.lakes.some(L => inPoly(L, it.x, it.y))).length, streets: D.streets.length, labels: D.labels.map(l => l.t), ov, plan: !!cityRec(cityF).plan, castle: D.items.some(i => i.k === 'img_castle_gate' && i.n === 'Pilis') }; });
    ok('Plano redaktorius: pilis, medžiai, ežeras, gatvė, užrašas', r.castle && r.lakes === 1 && r.streets > ov0[1] && r.labels[0] === 'Ežeras' && r.plan, JSON.stringify(r));
    ok('Plano redaktorius: niekas nepersidengia, po ežeru nieko nėra', r.ov === 0 && r.inLake === 0, JSON.stringify([r.ov, r.inLake]));
    // atšaukti, ištrinti, išsaugoti ir vėl atidaryti
    await p.evaluate(() => document.activeElement && document.activeElement.blur()); await p.keyboard.press('Control+z'); const u1 = await p.evaluate(() => cityData.labels.map(l => l.t).join());
    await p.keyboard.press('Control+z'); const u = await p.evaluate(() => cityData.labels.length) + (u1 === 'Užrašas' ? 0 : 10);
    await p.click('[data-ct=sel]'); const cq = await p.evaluate(() => { const it = cityData.items.find(i => i.n === 'Pilis'); return [it.x, it.y]; }); q = await P(cq[0], cq[1]); await p.mouse.click(q[0], q[1]); await p.keyboard.press('Delete');
    const d = await p.evaluate(() => cityData.items.some(i => i.n === 'Pilis'));
    await p.keyboard.press('Control+z'); await p.click('#cedDone'); await p.click('#cvBack'); await p.evaluate(() => save()); await p.waitForTimeout(900);
    await p.reload(); await p.waitForFunction(() => typeof S !== 'undefined' && S.feats); await p.waitForTimeout(1000);
    const re = await p.evaluate(() => { const f = S.feats.find(f => S.cities && S.cities[f.id] && S.cities[f.id].plan); if (!f) return null; openCityView(f); return [cityData.items.some(i => i.n === 'Pilis'), cityData.lakes.length, $('cvEditPlan').style.display]; });
    ok('Plano redaktorius: atšaukimas, trynimas, išsaugojimas su miestu', u === 0 && !d && re && re[0] && re[1] === 1, JSON.stringify([u, d, re]));
    ok('Plano redaktorius be klaidų', errs.length === 0, errs.join('; '));
    await ctx.close(); }

  // 24. Valstybės sienos pagal krantą: „Visa sala“ (laisva sala ir likusi dalis), bendra siena su kaimynu, susieti taškai
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(() => { setView('flat'); fit();
      const eng = S.feats.find(f => isCity(f)).p[0], host = S.feats.filter(f => f.t === 'poly' && (f.l === 'land' || f.l === 'gen') && inPoly(f.p, eng[0], eng[1])).sort((a, b) => Math.abs(polyArea(a.p)) - Math.abs(polyArea(b.p)))[0], hb = bbox(host);
      // laisva sala – tiksli kranto linija
      const W1 = stateFill(eng); const whole = W1.whole && W1.p.length === host.p.length;
      // vakarinė valstybė, tada likusi dalis
      const mx = (hb[0] + hb[2]) / 2; ensureRegion('states'); const A = { id: S.nid++, l: 'states', t: 'poly', p: [[hb[0] - 300, hb[1] - 300], [mx, hb[1] - 300], [mx + 150, (hb[1] + hb[3]) / 2], [mx, hb[3] + 300], [hb[0] - 300, hb[3] + 300]], n: 'A', c: '#aa4444' }; S.feats.push(A);
      let pt = null; for (let k = 0; k < 40000 && !pt; k++) { const x = mx + 200 + Math.random() * (hb[2] - mx - 200), y = hb[1] + Math.random() * (hb[3] - hb[1]); if (inPoly(host.p, x, y) && !inPoly(A.p, x, y)) pt = [x, y]; }
      const R = stateFill(pt); if (R.err) return { err: R.err }; const B = { id: S.nid++, l: 'states', t: 'poly', p: R.p, n: 'B', c: '#4466aa' }; S.feats.push(B);
      let none = 0, both = 0, tot = 0; for (let k = 0; k < 5000; k++) { const x = hb[0] + Math.random() * (hb[2] - hb[0]), y = hb[1] + Math.random() * (hb[3] - hb[1]); if (!inPoly(host.p, x, y)) continue; tot++; const a = inPoly(A.p, x, y), c = inPoly(B.p, x, y); if (!a && !c) none++; if (a && c) both++; }
      const shared = B.p.filter(q => sharedAt(B, q).length).length, again = stateFill(pt).err;
      changed(); window.__AB = [A.id, B.id]; return { whole, none, both, tot, shared, again };
    });
    ok('Visa sala: laisva sala – tiksli kranto linija; užimta vieta neperimama', r.whole && /priklauso|belongs/.test(r.again || ''), JSON.stringify(r));
    ok('Likusi salos dalis: be tarpų ir persidengimų, siena bendra su kaimynu', r.tot > 500 && r.none <= r.tot * 0.01 && r.both <= r.tot * 0.01 && r.shared >= 2, JSON.stringify(r));
    // bendros sienos taškas tempiamas – juda abiem
    const d = await p.evaluate(() => { const [ai, bi] = window.__AB, B = feat(bi), i = B.p.findIndex(q => sharedAt(B, q).length), q = B.p[i], c = scr(q), bb = cv.getBoundingClientRect(); sel = bi; setTool('sel'); draw(); return { i, q: q.slice(), sx: c[0] + bb.left, sy: c[1] + bb.top, ai, bi }; });
    await p.waitForTimeout(200); await p.mouse.move(d.sx, d.sy); await p.mouse.down(); await p.mouse.move(d.sx + 20, d.sy + 12, { steps: 4 }); await p.mouse.up();
    const af = await p.evaluate(d => { const A = feat(d.ai), B = feat(d.bi), nb = B.p[d.i]; return [Math.hypot(nb[0] - d.q[0], nb[1] - d.q[1]) > 1, A.p.some(q => Math.abs(q[0] - nb[0]) < 0.6 && Math.abs(q[1] - nb[1]) < 0.6)]; }, d);
    ok('Bendros sienos taškas tempiamas abiem valstybėms', af[0] && af[1] && errs.length === 0, JSON.stringify(af) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 25. Įvykiai ir laiko juosta: naujas įvykis, objektų laikas, karo zonos būklių istorija, rodymas pagal datą
  { const { ctx, p, errs } = await fresh(b);
    await p.evaluate(() => { setView('flat'); fit(); const c = S.feats.find(f => isCity(f)); c.d = { from: 1200, to: null };
      ensureRegion('war'); const q = c.p[0]; S.feats.push({ id: S.nid++, l: 'war', t: 'poly', p: [[q[0] - 300, q[1] - 200], [q[0] + 300, q[1] - 200], [q[0] + 300, q[1] + 200], [q[0] - 300, q[1] + 200]], n: 'Karas', st: 'occupied', hist: [{ y: 1240, st: 'occupied' }, { y: 1250, st: 'battle' }, { y: 1255, st: 'retaken' }], d: { from: 1240, to: 1270 } }); changed(); tlUi(); window.__c = c.id; });
    await p.selectOption('#evType', 'plague'); await p.fill('#evYear', '1251'); await p.fill('#evName', 'Maras'); await p.click('#evPut');
    const q = await p.evaluate(() => { const c = scr(feat(window.__c).p[0]), b = cv.getBoundingClientRect(); return [c[0] + b.left + 70, c[1] + b.top - 50]; }); await p.mouse.click(q[0], q[1]);
    const ev = await p.evaluate(() => { const f = S.feats.find(f => f.l === 'events'); return f && [f.n, f.ic, f.d.from, lay('events') && lay('events').name]; });
    ok('Naujas įvykis: tipas, metai, pavadinimas, sluoksnis „Įvykiai“', ev && ev[0] === 'Maras' && ev[1] === '☠️' && ev[2] === 1251, JSON.stringify(ev));
    await p.check('#tlOn');
    const at = async y => { await p.fill('#tlYN', String(y)); await p.press('#tlYN', 'Enter'); await p.waitForTimeout(120); return p.evaluate(() => { const m = byLayer(); return [(m.events || []).length, (m.war || []).map(f => f.st).join(), (m[feat(window.__c).l] || []).some(f => f.id === window.__c)]; }); };
    const r = { 1190: await at(1190), 1245: await at(1245), 1252: await at(1252), 1260: await at(1260), 1280: await at(1280) };
    ok('Laiko juosta: įvykis rodomas savo metais, karo zonos būklė pagal istoriją, miestas – nuo įkūrimo', r[1190][2] === false && r[1245][1] === 'occupied' && r[1252][0] === 1 && r[1252][1] === 'battle' && r[1260][1] === 'retaken' && r[1260][0] === 0 && r[1280][1] === '' && r[1280][2] === true, JSON.stringify(r));
    // karo zonos istorija skydelyje: pridėti būklę
    await p.uncheck('#tlOn'); await p.evaluate(() => { sel = S.feats.find(f => f.l === 'war').id; uiProps(); }); await p.click('#pHAdd');
    const h = await p.evaluate(() => S.feats.find(f => f.l === 'war').hist.map(x => x.y + ':' + x.st).join());
    ok('Karo zonos būklių istorija redaguojama, be klaidų', /1256:occupied/.test(h) && errs.length === 0, h + ' ' + errs.join('; '));
    await ctx.close(); }

  // 26. Favicon: kompaso rožė (SVG) ir piktograma telefonui
  { const { ctx, p, errs } = await fresh(b);
    const fv = await p.evaluate(async () => { const r = []; for (const sel of ['link[rel=icon]', 'link[rel=apple-touch-icon]']) { const l = document.querySelector(sel); if (!l) { r.push(0); continue; } const im = new Image(); im.src = l.href; try { await im.decode(); r.push(im.naturalWidth); } catch (e) { r.push(-1); } } return r; });
    ok('Favicon (kompaso rožė) ir telefono piktograma įsikrauna', fv[0] > 0 && fv[1] === 180 && errs.length === 0, JSON.stringify(fv));
    await ctx.close(); }

  // 27. Miestų vardų patikra: skeno iškarpos, vardo taisymas, „Teisingai“, filtras, perėjimas prie miesto
  { const { ctx, p, errs } = await fresh(b);
    await p.click('#ncGo'); await p.waitForTimeout(400);
    const r0 = await p.evaluate(() => [document.querySelectorAll('.ncRow').length, SCAN_NAMES && SCAN_NAMES.names.length, getComputedStyle(document.querySelector('.ncImg')).backgroundImage.startsWith('url("data:image/webp')]);
    await p.fill('#ncFind', 'Vuetr'); const inp = p.locator('.ncRow input[type=text]').first(); await inp.fill('Vuetruks'); await inp.press('Enter'); await p.fill('#ncFind', '');
    const r1 = await p.evaluate(() => { const f = ncFeat(SCAN_NAMES.names.indexOf('Vuetrauks')); return [f.n, f.nok, document.querySelectorAll('.ncRow').length, $('ncCnt').textContent]; });
    await p.click('.ncRow button'); const r2 = await p.evaluate(() => [$('ncDlg').classList.contains('open'), !!sel && isCity(feat(sel))]);
    ok('Miestų vardų patikra: 70 iškarpų, taisymas, patvirtinimas, perėjimas prie miesto', r0[0] === 70 && r0[1] === 70 && r0[2] && r1[0] === 'Vuetruks' && r1[1] === 1 && r1[2] === 69 && /1 \/ 70/.test(r1[3]) && !r2[0] && r2[1] && errs.length === 0, JSON.stringify([r0, r1, r2]) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 28. Šešiakampių duomenys: automatinė danga ir valdytojas, rankiniai ištekliai, dažymas tempiant, suvestinė, rodymas visuose vaizduose
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(() => { setView('flat'); fit(); const A = hxAuto(), cnt = {}; for (const v of A.values()) cnt[v.t] = (cnt[v.t] || 0) + 1;
      const c = S.feats.find(f => isCity(f)).p[0]; ensureRegion('states'); const R = stateFill(c); S.feats.push({ id: S.nid++, l: 'states', t: 'poly', p: R.p, n: 'Testo valstybė', c: '#b0413e' }); changed();
      const h = hexAt(c[0], c[1]); HX.sel = h; hxUi(); return { kinds: Object.keys(cnt).length, land: A.size - (cnt.water || 0), own: hxOwnName(hxGet(h[0], h[1]).own), h }; });
    await p.click('#hxTool'); await p.check('[data-hr=iron]'); await p.selectOption('#hxT', 'mountain');
    // dažymas tempiant: trys šešiakampiai į dešinę
    await p.check('#hxPaint'); const q = await p.evaluate(h => { const b = cv.getBoundingClientRect(), a = scr(hxC(h[0], h[1])), z = scr(hxC(h[0] + 3, h[1])); return [a[0] + b.left, a[1] + b.top, z[0] + b.left, z[1] + b.top]; }, r.h);
    await p.mouse.move(q[0], q[1]); await p.mouse.down(); await p.mouse.move(q[2], q[3], { steps: 12 }); await p.mouse.up();
    const r2 = await p.evaluate(h => { const got = [0, 1, 2, 3].map(d => hxGet(h[0] + d, h[1])); return { t: got.map(g => g.t).join(), res: got.map(g => g.res.join('+')).join(), sum: $('hxSum').textContent.slice(0, 80) }; }, r.h);
    const draws = await p.evaluate(() => { HX.mode = 'owner'; const o = []; for (const v of ['flat', 'world', 'globe']) { setView(v); fit(); try { v === 'flat' ? drawFlat() : v === 'world' ? drawWorld() : drawGlobe(); o.push(1); } catch (e) { o.push(e.message); } } HX.mode = 'none'; setView('flat'); return o; });
    ok('Šešiakampiai: automatinė danga ir valdytojas pagal valstybę', r.kinds >= 4 && r.land > 1000 && r.own === 'Testo valstybė', JSON.stringify(r));
    ok('Šešiakampiai: ištekliai, rankinė danga, dažymas tempiant, suvestinė', r2.t === 'mountain,mountain,mountain,mountain' && r2.res === 'iron,iron,iron,iron' && /Testo valstybė.*⛏️[4-6]/.test(r2.sum), JSON.stringify(r2));
    ok('Šešiakampių spalvinimas visuose vaizduose, be klaidų', draws.every(x => x === 1) && errs.length === 0, JSON.stringify(draws) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 29. Miesto vaizde aiškiai matyti, kad planą galima redaguoti
  { const { ctx, p, errs } = await fresh(b);
    await p.evaluate(() => openCityView(S.feats.find(f => isCity(f)))); await p.waitForTimeout(400);
    const vis = await p.evaluate(() => !!$('cvHintGo') && $('cvHintGo').offsetParent !== null);
    if (vis) await p.click('#cvHintGo'); await p.waitForTimeout(300);
    const on = await p.evaluate(() => CED.on && !!document.querySelector('[data-ct="put"],[data-tool],#cedTools,button') );
    // ženklų mygtukų drobelės turi būti pačiuose mygtukuose (ne skydelio kampe) ir su piešiniu
    const th = await p.evaluate(() => { CED.tool = 'put'; cedPanel(); const bs = [...document.querySelectorAll('[data-cs^="img_"]')]; let inside = 0, drawn = 0;
      for (const bt of bs) { const c = bt.querySelector('canvas'), r = c.getBoundingClientRect(), q = bt.getBoundingClientRect(); if (r.left >= q.left - 1 && r.right <= q.right + 1 && r.top >= q.top - 1 && r.bottom <= q.bottom + 1) inside++;
        const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (let i = 3; i < d.length; i += 4) if (d[i] > 128) { drawn++; break; } } return { n: bs.length, inside, drawn }; });
    ok('Miesto vaizde – kvietimas „Redaguoti planą“, atidaro redaktorių; ženklų mygtukuose matyti ikonos', vis && on && th.n > 20 && th.inside === th.n && th.drawn === th.n && errs.length === 0, JSON.stringify({ vis, on, th }) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 30. Miesto plano aplinka: reljefas, upeliai, keliukai iki sodybų, kelrodžiai, metų laikas ir oras; variantų istorija
  { const { ctx, p, errs } = await fresh(b);
    await p.evaluate(() => openCityView(S.feats.filter(f => isCity(f)).find(f => cityType(f) === 'city') || S.feats.find(f => isCity(f)))); await p.waitForTimeout(400);
    const env = await p.evaluate(() => { const E = cityEnvOf(cityData, cityF), D = cityData, ov = [];
      // keliukai ir upeliai neužlipa ant pastatų (išskyrus sodybą, kurioje keliukas prasideda)
      for (const L of E.lanes) for (const q of L.slice(2, -1)) for (const it of D.items) if (Math.hypot(it.x - q[0], it.y - q[1]) < cedR(it) + 2 && Math.hypot(it.x - L[0][0], it.y - L[0][1]) > 20) ov.push('lane');
      for (const B of E.brooks) for (const q of B) for (const it of D.items) if (Math.hypot(it.x - q[0], it.y - q[1]) < cedR(it) + 4) ov.push('brook');
      for (const s of E.signs) for (const it of D.items) if (Math.hypot(it.x - s.x, it.y - s.y) < cedR(it) + 12) ov.push('sign');
      return { hills: E.hills.length, lanes: E.lanes.length, signs: E.signs.length, sl: E.signs.map(s => s.l1).join('|'), ov: ov.length }; });
    const px = async () => p.evaluate(() => { const c = $('cityCv'), d = c.getContext('2d').getImageData(c.width * 0.05 | 0, c.height * 0.3 | 0, 40, 40).data; let r = 0, g = 0, bl = 0; for (let i = 0; i < d.length; i += 4) { r += d[i]; g += d[i + 1]; bl += d[i + 2]; } const n = d.length / 4; return [r / n | 0, g / n | 0, bl / n | 0]; });
    await p.selectOption('#cvSea', ''); await p.waitForTimeout(200); const sum = await px();
    await p.selectOption('#cvSea', 'winter'); await p.selectOption('#cvWx', 'snow'); await p.waitForTimeout(200); const win = await px();
    await p.selectOption('#cvSea', 'autumn'); await p.selectOption('#cvWx', 'rain'); await p.waitForTimeout(200);
    const sv = await p.evaluate(() => ({ sea: cityRec(cityF).sea, wx: cityRec(cityF).wx, glob: (S.carto || {}).season || '' }));
    await p.evaluate(() => { cityData.labels = (cityData.labels || []).concat([{ x: 300, y: 300, t: 'Testas', s: 18 }]); cedCommit(); });
    for (let i = 0; i < 5; i++) { await p.click('#cvNext'); await p.waitForTimeout(150); }
    const vr = await p.evaluate(() => { const r = cityRec(cityF); return { n: r.vars.length, vi: r.vi, btn: document.querySelectorAll('[data-cvv]').length }; });
    await p.click('[data-cvv="0"]'); await p.waitForTimeout(250);
    const back = await p.evaluate(() => (cityData.labels || []).some(l => l.t === 'Testas'));
    ok('Miesto planas: kalvos, keliukai iki sodybų, kelrodžiai su kryptimi; niekas neužlipa ant pastatų', env.hills >= 3 && env.lanes >= 1 && env.signs >= 1 && env.ov === 0 && env.sl.length > 2, JSON.stringify(env));
    ok('Miesto planas: metų laikas ir oras keičia vaizdą, saugomi su miestu (žemėlapio metų laikas nepakinta)', win[2] > sum[2] + 15 && sv.sea === 'autumn' && sv.wx === 'rain' && sv.glob === '', JSON.stringify({ sum, win, sv }));
    ok('Miesto variantai: pirmasis ir trys paskesni, grįžus – rankiniai pakeitimai išlieka', vr.n === 4 && vr.vi === 3 && vr.btn === 4 && back && errs.length === 0, JSON.stringify({ vr, back }) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 31. Atsarginė kopija iš redaktoriaus: visas žemėlapis vienu failu su data
  { const { ctx, p, errs } = await fresh(b);
    const [dl] = await Promise.all([p.waitForEvent('download'), p.evaluate(() => $('shBak').click())]);
    const j = JSON.parse(require('fs').readFileSync(await dl.path(), 'utf8')), n = await p.evaluate(() => S.feats.length);
    ok('Atsarginė kopija: „⭳ Atsisiųsti atsarginę kopiją“ – visas žemėlapis, failas su data', /^caldrith_kopija_\d{4}-\d\d-\d\d_\d{4}\.json$/.test(dl.suggestedFilename()) && j.feats.length === n && Array.isArray(j.layers) && errs.length === 0, dl.suggestedFilename() + ' ' + j.feats.length + '/' + n + ' ' + errs.join('; '));
    await ctx.close(); }

  // 32. Požemiai: po miestu (≤2 lygiai) su slaptais išėjimais ir tuneliu į kitą miestą; atskiri (≤6 lygiai); redagavimas, niekas neužlipa
  { const { ctx, p, errs } = await fresh(b);
    await p.evaluate(() => openCityView(S.feats.filter(f => isCity(f)).find(f => cityType(f) === 'city') || S.feats.find(f => isCity(f)))); await p.waitForTimeout(300);
    await p.click('#cvUnder'); await p.waitForTimeout(300);
    const u = await p.evaluate(() => { const r = dngData.rec, L = r.levels[0], ov = [];
      for (let i = 0; i < L.rooms.length; i++) for (let j = i + 1; j < L.rooms.length; j++) if (dRect(L.rooms[i], L.rooms[j], 0)) ov.push('room');
      for (let i = 0; i < L.marks.length; i++) for (let j = i + 1; j < L.marks.length; j++) if (Math.hypot(L.marks[i].x - L.marks[j].x, L.marks[i].y - L.marks[j].y) < 14) ov.push('mark');
      return { lv: r.levels.length, rooms: L.rooms.length, exits: L.marks.filter(m => m.k === 'exit').length, secret: L.cor.filter(c => c.secret).length, down: L.marks.some(m => m.k === 'down'), up2: r.levels[1] ? r.levels[1].marks.some(m => m.k === 'up') : null, max: $('dgDepth').options.length, ov: ov.length }; });
    await p.click('#dgLink'); await p.waitForTimeout(200);
    const tl = await p.evaluate(() => { const g = dngLinks()[0]; return { n: dngLinks().length, back: g && (S.cities[g.id] || {}).under ? 1 : 0, tun: dngTunnels(dLevel()).length }; });
    // redagavimas: naujas kambarys tempiant, ženklas, užrašas; kambarys ant kito – atmetamas
    const pt = async (x, y) => p.evaluate(([x, y]) => { const c = $('cityCv'), b = c.getBoundingClientRect(), L = dLevel(), sc = Math.min(b.width / L.W, b.height / L.H); return [b.left + (b.width - L.W * sc) / 2 + x * sc, b.top + (b.height - L.H * sc) / 2 + y * sc]; }, [x, y]);
    const free = await p.evaluate(() => { for (let y = 80; y < 860; y += 20) for (let x = 40; x < 1300; x += 20) { const r = { x, y, w: 70, h: 50 }; if (dngRoomFree(r)) return [x, y]; } return null; });
    await p.click('[data-dtool="room"]'); const a = await pt(free[0], free[1]), z = await pt(free[0] + 70, free[1] + 50);
    await p.mouse.move(a[0], a[1]); await p.mouse.down(); await p.mouse.move(z[0], z[1], { steps: 6 }); await p.mouse.up();
    const n1 = await p.evaluate(() => dLevel().rooms.length);
    const r0 = await p.evaluate(() => { const r = dLevel().rooms[0]; return [r.x + 5, r.y + 5]; }); await p.click('[data-dtool="room"]'); const b1 = await pt(r0[0], r0[1]), b2 = await pt(r0[0] + 60, r0[1] + 40);
    await p.mouse.move(b1[0], b1[1]); await p.mouse.down(); await p.mouse.move(b2[0], b2[1], { steps: 6 }); await p.mouse.up();
    const n2 = await p.evaluate(() => dLevel().rooms.length);
    await p.click('[data-dtool="mark"]'); await p.click('[data-dmk="altar"]'); const m1 = await pt(free[0] + 35, free[1] + 25); await p.mouse.click(m1[0], m1[1]);
    const ed = await p.evaluate(() => ({ altar: dLevel().marks.some(m => m.k === 'altar'), edited: !!dLevel().edited, saved: !!cityRec(cityF).under.levels[0].edited }));
    // atskiri požemiai: iki 6 lygių
    await p.evaluate(() => { const f = S.feats.find(f => f.t === 'pt' && !isCity(f)); dngOpen(f, 'dng'); }); await p.waitForTimeout(200);
    await p.selectOption('#dgDepth', '6'); await p.waitForTimeout(200);
    const w = await p.evaluate(() => { const r = dngData.rec; return { lv: r.levels.length, max: $('dgDepth').options.length, stairs: r.levels.slice(0, -1).every((L, i) => { const d = L.marks.find(m => m.k === 'down'), u2 = r.levels[i + 1].marks.find(m => m.k === 'up'); return d && u2 && Math.hypot(d.x - u2.x, d.y - u2.y) < 1; }), treasure: r.levels[5].rooms.some(q => q.k === 'treasure') }; });
    await p.click('[data-dlv="5"]'); await p.waitForTimeout(150);
    ok('Požemiai po miestu: ≤2 lygiai, rūsiai, slapti išėjimai, laiptai tarp lygių, niekas neužlipa', u.lv >= 1 && u.max === 2 && u.rooms >= 4 && u.exits >= 1 && u.secret === u.exits && (u.lv < 2 || (u.down && u.up2)) && u.ov === 0, JSON.stringify(u));
    ok('Požemiai: tunelis į kitą miestą (abipusis), redagavimas – kambarys, ženklas; kambarys ant kito atmetamas', tl.n === 1 && tl.tun === 1 && n1 === u.rooms + 1 && n2 === n1 && ed.altar && ed.edited && ed.saved, JSON.stringify({ tl, n1, n2, ed }));
    ok('Atskiri požemiai: iki 6 lygių, laiptai sutampa tarp lygių, apačioje – lobynas', w.lv === 6 && w.max === 6 && w.stairs && w.treasure && errs.length === 0, JSON.stringify(w) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 33. Saugumas: pavojingi duomenys iš importuoto ar bendro žemėlapio nevykdomi (sluoksnis, valstybės spalva, laukai, požemiai)
  { const { ctx, p, errs } = await fresh(b);
    const r = await p.evaluate(() => { window.__xss = 0; const X = '"><img src=x onerror="window.__xss=1">', L = S.layers[0];
      L.stroke = X; L.fill = X; L.name = X; ensureRegion('states');
      const c = S.feats.find(f => isCity(f)).p[0], R = stateFill(c); S.feats.push({ id: S.nid++, l: 'states', t: 'poly', p: R.p, n: X, c: X, d: { from: X } });
      const t = { id: S.nid++, l: S.layers[0].id, t: 'text', p: [c], n: X, s: X, r: X }; S.feats.push(t); changed(); uiLayers();
      sel = t.id; uiProps(); HX.sel = hexAt(c[0], c[1]); hxUi(); hxSum();
      const st = S.feats.find(f => f.l === 'states' && f.n === X); sel = st.id; uiProps();
      return new Promise(res => setTimeout(() => res({ xss: window.__xss, imgs: document.querySelectorAll('img[src="x"]').length }), 400)); });
    ok('Saugumas: pavojingi duomenys žemėlapyje (spalvos, pavadinimai, laukai) nevykdomi kaip HTML', r.xss === 0 && r.imgs === 0, JSON.stringify(r) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 34. Apylinkių žemėlapis pagal metų laiką ir orą (bendri su miesto planu)
  { const { ctx, p, errs } = await fresh(b);
    await p.evaluate(() => openEnvView(S.feats.filter(f => isCity(f)).find(f => cityType(f) === 'city') || S.feats.find(f => isCity(f)))); await p.waitForTimeout(500);
    const px = () => p.evaluate(() => { const c = $('cityCv'), d = c.getContext('2d').getImageData(c.width * 0.45 | 0, c.height * 0.8 | 0, 60, 30).data; let r = 0, g = 0, bl = 0; for (let i = 0; i < d.length; i += 4) { r += d[i]; g += d[i + 1]; bl += d[i + 2]; } const n = d.length / 4; return [r / n | 0, g / n | 0, bl / n | 0]; });
    const has = await p.evaluate(() => !!$('cvSea') && !!$('cvWx') && !document.querySelector('[data-cvv]'));
    await p.selectOption('#cvSea', ''); await p.selectOption('#cvWx', ''); await p.waitForTimeout(200); const sum = await px();
    await p.selectOption('#cvSea', 'winter'); await p.waitForTimeout(200); const win = await px();
    await p.selectOption('#cvSea', 'autumn'); await p.selectOption('#cvWx', 'rain'); await p.waitForTimeout(200); const aut = await px();
    await p.click('#cvMode'); await p.waitForTimeout(300);
    const city = await p.evaluate(() => ({ mode: CVMODE, sea: $('cvSea') && $('cvSea').value, wx: $('cvWx') && $('cvWx').value, glob: (S.carto || {}).season || '' }));
    ok('Apylinkės: metų laikas ir oras keičia vaizdą, bendri su miesto planu, žemėlapio metų laikas nepakinta', has && win[2] > sum[2] + 25 && aut[0] - aut[2] > sum[0] - sum[2] && city.mode === 'city' && city.sea === 'autumn' && city.wx === 'rain' && city.glob === '' && errs.length === 0, JSON.stringify({ has, sum, win, aut, city }) + ' ' + errs.join('; '));
    await ctx.close(); }

  // 7. Failas kompiuteryje: kiekvienas pakeitimas įrašomas į pasirinktą failą (File System Access API pakeičiamas netikru failu)
  { const ctx = await b.newContext({ viewport: { width: 1400, height: 1000 } });
    await ctx.addInitScript(() => {
      window.__fileWrites = [];
      const h = { name: 'testas.json', kind: 'file',
        createWritable: async () => { let buf = ''; return { write: async d => { buf += d; }, close: async () => { window.__fileWrites.push(buf); } }; },
        queryPermission: async () => 'granted', requestPermission: async () => 'granted', getFile: async () => new File([window.__fileWrites.at(-1) || '{}'], 'testas.json') };
      window.showSaveFilePicker = async opts => (void opts, h); window.showOpenFilePicker = async opts => (void opts, [h]);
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
