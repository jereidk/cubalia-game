// Mapa cenital de biomas y bloques nuevos (fase 25) — salida ASCII.
'use strict';
const fs = require('fs');
const html = fs.readFileSync((process.argv[2]||'/workspace/project/Cubalia_Fase_27.html'), 'utf-8');
const src = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const marker = "const $=i=>document.getElementById";
const pre = src.slice(0, src.indexOf(marker));
const scope = new Function('body', "'use strict';\n" + pre + "\nreturn eval(body);");
const out = scope(`(() => {
  function fakeW(){const w={onmessage:null,postMessage(m){setTimeout(()=>f.onmessage({data:m}),0)}},f={onmessage:null,postMessage(m){w.onmessage&&w.onmessage({data:m})}};WF(f);return w}
  const callg=(W,m)=>new Promise(ok=>{W.onmessage=e=>ok(e.data);W.postMessage(m)});
  return {NID,callg,fakeW};
})()`);
const { NID, callg, fakeW } = out;

(async () => {
  const W = fakeW();
  const seed = 2026;
  // rejilla de chunks; dibujamos un bloque por chunk (columna central)
  const COLS = 34, ROWS = 24;
  const cx0 = -17, cz0 = -12;
  const bioMap = new Array(COLS * ROWS).fill('.');
  const glyph = { 17: 'C', 18: 's', 19: 'H', 20: 'a' };
  const blocks = new Uint32Array(COLS * ROWS);
  const blockGlyph = { };
  // para cada chunk, tomar id del bloque en la columna 8, y el bioma en (8,8)
  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
      const g = await callg(W, { t: 'gen', cx: cx0 + c, cz: cz0 + r, seed, gv: 5 });
      const b = g.bio[8 + 16 * 8];
      bioMap[r * COLS + c] = glyph[b] || '·';
      // buscar bloque nuevo en la columna central de este chunk
      for (let y = 1; y < 127; y++) {
        const v = g.blocks[8 + 16 * (8 + 16 * y)];
        if (v === NID['Tronco de cerezo'] || v === NID['Hojas de cerezo']) { blocks[r * COLS + c] |= 1; }
        if (v === NID['Micelio']) { blocks[r * COLS + c] |= 2; }
        if (v === NID['Hongo gigante'] || v === NID['Tallo de hongo']) { blocks[r * COLS + c] |= 4; }
      }
    }
  }
  console.log('Leyenda: C=cerezal s=estepa H=campo de hongos a=matorral árido ·=otro');
  for (let r = 0; r < ROWS; r++) console.log(bioMap.slice(r * COLS, (r + 1) * COLS).join(''));
  console.log('\nBloques nuevos por chunk: 1=cerezo 2=micelio 4=hongo  (| combinados)');
  for (let r = 0; r < ROWS; r++) {
    let line = '';
    for (let c = 0; c < COLS; c++) { const v = blocks[r * COLS + c]; line += v ? (v === 7 ? '▚' : v === 5 ? 'G' : v === 3 ? 'M' : v === 6 ? 'H' : v === 1 ? 'c' : v === 2 ? 'm' : v === 4 ? 'h' : '?') : '.'; }
    console.log(line);
  }
})();