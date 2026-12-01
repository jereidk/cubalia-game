// Harness de pruebas para el generador 5 / biomas nuevos (fase 25).
'use strict';
const fs = require('fs');

function extractUpTo(path, marker) {
  const html = fs.readFileSync(path, 'utf-8');
  const m = html.match(/<script>([\s\S]*?)<\/script>/);
  if (!m) throw new Error('no script tag in ' + path);
  const src = m[1];
  const idx = src.indexOf(marker);
  if (idx < 0) throw new Error('marker no encontrado: ' + marker.slice(0, 40));
  return src.slice(0, idx);
}

(async () => {
  const marker = "const $=i=>document.getElementById";
  const pre = extractUpTo(process.argv[2] || (process.argv[2]||'/workspace/project/Cubalia_Fase_27.html'), marker);
  const preOld = extractUpTo((process.argv[3]||'/workspace/project/Cubalia_Fase_24.html'), marker);

  const results = [];
  const T = (name, ok, extra) => results.push((ok ? 'PASS ' : 'FAIL ') + name + (ok ? '' : '  → ' + extra));

  // scope() evalúa el "pre" y luego el cuerpo dentro del mismo ámbito
  const makeScope = preCode => new Function('body', "'use strict';\n" + preCode + "\nreturn eval(body);");

  const out = makeScope(pre)(`(() => {
    function fakeW(){const w={onmessage:null,postMessage(m){setTimeout(()=>f.onmessage({data:m}),0)}},f={onmessage:null,postMessage(m){w.onmessage&&w.onmessage({data:m})}};WF(f);return w}
    const callg=(W,m)=>new Promise(ok=>{W.onmessage=e=>ok(e.data);W.postMessage(m)});
    return {REG,NID,tp19,matchRecipe,fakeW,callg};
  })()`);

  const outOld = makeScope(preOld)(`(() => {
    function fakeW(){const w={onmessage:null,postMessage(m){setTimeout(()=>f.onmessage({data:m}),0)}},f={onmessage:null,postMessage(m){w.onmessage&&w.onmessage({data:m})}};WF(f);return w}
    const callg=(W,m)=>new Promise(ok=>{W.onmessage=e=>ok(e.data);W.postMessage(m)});
    return {REG,fakeW,callg};
  })()`);

  const REG = out.REG, NID = out.NID, tp19 = out.tp19, matchRecipe = out.matchRecipe;
  const fakeW = out.fakeW, callg = out.callg;
  const fakeWo = outOld.fakeW, callgo = outOld.callg;

  const NEWB = ['Hojas de cerezo', 'Tronco de cerezo', 'Micelio', 'Hongo gigante', 'Tallo de hongo'];

  // A) registro
  T('registro: 240 bloques y los 5 nuevos presentes', REG.length === 240 && NEWB.every(n => NID[n] !== undefined),
    'len=' + REG.length + ' ids=' + NEWB.map(n => NID[n]).join(','));

  T('ids estables: viejos bloques conservan su índice', NID['Mesa de crafteo'] === 45 && NID['Palo'] === 50 && NID['Tronco'] === 6 && NID['Hierba'] === 3,
    [NID['Mesa de crafteo'], NID['Palo'], NID['Tronco'], NID['Hierba']].join(','));

  // B) recetas
  const m1 = matchRecipe([NID['Tronco de cerezo']], 1, 1);
  const m2 = matchRecipe([NID['Seta roja'], NID['Tierra']], 2, 1);
  T('recetas: cerezo→tablones y seta+tierra→micelio', m1 && m1.out === NID['Tablones'] && m2 && m2.out === NID['Micelio'],
    'm1.out=' + (m1 && m1.out) + ' m2.out=' + (m2 && m2.out));

  // C) texturas 232-239
  let bad = '';
  for (let t = 232; t <= 239; t++) { let n = 0; for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) if (tp19(t, x, y)[3]) n++; if (n < 14) bad += t + ':' + n + ' '; }
  T('texturas 232-239 con contenido', !bad, bad);

  // D) generador v5: determinismo, diferencia con v4, sin regresión sobre v4
  const W5 = fakeW(), W5b = fakeW();
  const a = await callg(W5, { t: 'gen', cx: 0, cz: 0, seed: 2026, gv: 5 });
  const b = await callg(W5, { t: 'gen', cx: 0, cz: 0, seed: 2026, gv: 5 });
  const same5 = a.blocks.every((v, i) => v === b.blocks[i]);
  T('v5 determinista', same5, 'det=' + same5);

  let diffCount = 0;
  for (let k = 0; k < 30; k++) {
    const cx = (k % 6) * 7 - 14, cz = Math.floor(k / 6) * 7 - 14;
    const g5 = await callg(W5b, { t: 'gen', cx, cz, seed: 2026, gv: 5 });
    const g4 = await callg(W5b, { t: 'gen', cx, cz, seed: 2026, gv: 4 });
    if (g5.blocks.some((v, i) => v !== g4.blocks[i])) diffCount++;
  }
  T('v5 difiere de v4 en varios chunks', diffCount >= 1, 'chunks distintos=' + diffCount + '/30');

  const W4o = fakeWo();
  let oldSame = true;
  for (let k = 0; k < 5 && oldSame; k++) {
    const g4p = await callg(W5b, { t: 'gen', cx: k, cz: k, seed: 2026, gv: 4 });
    const g4o = await callgo(W4o, { t: 'gen', cx: k, cz: k, seed: 2026, gv: 4 });
    oldSame = g4p.blocks.every((v, i) => v === g4o.blocks[i]);
  }
  T('v4 del parche idéntico al original (sin regresión)', oldSame, 'oldSame=' + oldSame);

  // E) aparición de bloques nuevos
  const hit = new Set();
  for (let k = 0; k < 120; k++) {
    const g = await callg(W5b, { t: 'gen', cx: (k % 12) * 6 - 33, cz: Math.floor(k / 12) * 6 - 33, seed: 2026, gv: 5 });
    for (const v of g.blocks) {
      if (v === NID['Tronco de cerezo'] || v === NID['Hojas de cerezo']) hit.add('cerezo');
      if (v === NID['Micelio']) hit.add('micelio');
      if (v === NID['Hongo gigante'] || v === NID['Tallo de hongo']) hit.add('hongo');
    }
  }
  T('v5: aparecen bloques de las zonas nuevas (120 chunks)', hit.size >= 2, 'zonas=' + [...hit].join(','));

  // F) biomas 17-20 presentes
  const W5c = fakeW();
  const bios = new Set();
  for (let k = 0; k < 100; k++) {
    const g = await callg(W5c, { t: 'gen', cx: (k % 10) * 7 - 28, cz: Math.floor(k / 10) * 7 - 28, seed: 9931, gv: 5 });
    for (const bval of g.bio) bios.add(bval);
  }
  const newBios = [17, 18, 19, 20].filter(x => bios.has(x));
  T('v5: hay biomas nuevos (17-20) en 100 chunks', newBios.length >= 2, 'nuevos=' + newBios.join(',') + ' total=' + [...bios].join(','));

  // G) aldeas/ciudades con gv5 no rompen
  const W5d = fakeW();
  let crash = '';
  for (let k = 0; k < 12 && !crash; k++) {
    const g = await callg(W5d, { t: 'gen', cx: k % 4 * 22 - 40, cz: Math.floor(k / 4) * 22 - 40, seed: 555, gv: 5 });
    if (!g || g.blocks.length !== 256 * 128) crash = 'chunk vacío / corto';
  }
  T('gv5: ciudades/aldeas generan sin errores', !crash, crash);

  // H) spawn con gv5
  const W5e = fakeW();
  const sp = await callg(W5e, { t: 'spawn', seed: 2026, gv: 5 });
  T('spawn gv5 devuelve posición', typeof sp.x === 'number' && isFinite(sp.x), JSON.stringify(sp));

  console.log(results.join('\n'));
  const fails = results.filter(r => r.startsWith('FAIL')).length;
  console.log('\n' + (results.length - fails) + '/' + results.length + ' PASS');
  process.exit(fails ? 1 : 0);
})().catch(e => { console.error('HARNESS ERROR', e); process.exit(2); });