// Estadísticas de biomas/zonas nuevas sobre una zona amplia.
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
  for (const seed of [2026, 1234, 777, 555, 9931]) {
    const counts = new Array(26).fill(0);
    const hits = { cerezo: 0, micelio: 0, hongo: 0 };
    const chunks = 1200;
    let cols = 40;
    for (let k = 0; k < chunks; k++) {
      const cx = (k % cols) * 4 - cols * 2, cz = Math.floor(k / cols) * 4 - 60;
      const g = await callg(W, { t: 'gen', cx, cz, seed, gv: 5 });
      for (let i = 0; i < 256; i++) counts[g.bio[i]]++;
      for (let i = 0; i < g.blocks.length; i++) {
        const v = g.blocks[i];
        if (v === NID['Tronco de cerezo'] || v === NID['Hojas de cerezo']) hits.cerezo++;
        else if (v === NID['Micelio']) hits.micelio++;
        else if (v === NID['Hongo gigante'] || v === NID['Tallo de hongo']) hits.hongo++;
      }
    }
    const name = ['Llanura','Bosque','Abedular','Taiga','Desierto','Sabana','Jungla','Pantano','Montañas','Océano','Playa','Tundra','Prado','Antiguo','Cañones','Puntas hielo','Volcán','Cerezal','Estepa','Hongos','Árido'];
    const pct = i => (100 * counts[i] / (chunks * 256)).toFixed(1);
    console.log('seed', seed, '| nuevos: Cerezal', pct(17) + '%', 'Estepa', pct(18) + '%', 'Hongos', pct(19) + '%', 'Árido', pct(20) + '%',
      '| bloques: cerezo', hits.cerezo, 'micelio', hits.micelio, 'hongo', hits.hongo);
    console.log('   base:', [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16].map(i => name[i] + '=' + pct(i) + '%').join(' '));
  }
})();