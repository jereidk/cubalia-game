// Genera PNGs: mapa de biomas + hoja de texturas nuevas (fase 25).
'use strict';
const fs = require('fs');
const zlib = require('zlib');

function crc32(buf) {
  let c, crc = 0xffffffff;
  for (let n = 0; n < buf.length; n++) {
    c = (crc ^ buf[n]) & 0xff;
    for (let k = 0; k < 8; k++) c = c & 1 ? (c >>> 1) ^ 0xedb88320 : c >>> 1;
    crc = (crc >>> 8) ^ c;
  }
  return (crc ^ 0xffffffff) >>> 0;
}
function chunk(type, data) {
  const t = Buffer.from(type, 'ascii');
  const len = Buffer.alloc(4); len.writeUInt32BE(data.length, 0);
  const crc = Buffer.alloc(4); crc.writeUInt32BE(crc32(Buffer.concat([t, data])), 0);
  return Buffer.concat([len, t, data, crc]);
}
function writePNG(path, w, h, rgba) {
  const sig = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(w, 0); ihdr.writeUInt32BE(h, 4);
  ihdr[8] = 8; ihdr[9] = 6; ihdr[10] = 0; ihdr[11] = 0; ihdr[12] = 0;
  const stride = w * 4;
  const raw = Buffer.alloc((stride + 1) * h);
  for (let y = 0; y < h; y++) { raw[y * (stride + 1)] = 0; rgba.copy(raw, y * (stride + 1) + 1, y * stride, y * stride + stride); }
  const idat = zlib.deflateSync(raw, { level: 9 });
  fs.writeFileSync(path, Buffer.concat([sig, chunk('IHDR', ihdr), chunk('IDAT', idat), chunk('IEND', Buffer.alloc(0))]));
}

const html = fs.readFileSync((process.argv[2]||'/workspace/project/Cubalia_Fase_27.html'), 'utf-8');
const src = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const marker = "const $=i=>document.getElementById";
const pre = src.slice(0, src.indexOf(marker));
const scope = new Function('body', "'use strict';\n" + pre + "\nreturn eval(body);");
const out = scope(`(() => {
  function fakeW(){const w={onmessage:null,postMessage(m){setTimeout(()=>f.onmessage({data:m}),0)}},f={onmessage:null,postMessage(m){w.onmessage&&w.onmessage({data:m})}};WF(f);return w}
  const callg=(W,m)=>new Promise(ok=>{W.onmessage=e=>ok(e.data);W.postMessage(m)});
  return {NID,callg,fakeW,tp19};})()`);
const { NID, callg, fakeW, tp19 } = out;

(async () => {
  // ---------- hoja de texturas nuevas ----------
  const tiles = [232, 233, 234, 235, 236, 237, 238, 239];
  const S = 12; // escala
  const TW = tiles.length * 16 * S, TH = 16 * S;
  const timg = Buffer.alloc(TW * TH * 4);
  tiles.forEach((t, ci) => {
    for (let y = 0; y < 16; y++) for (let x = 0; x < 16; x++) {
      const p = tp19(t, x, y);
      for (let sy = 0; sy < S; sy++) for (let sx = 0; sx < S; sx++) {
        const px = ci * 16 * S + x * S + sx, py = y * S + sy;
        const o = (py * TW + px) * 4;
        const a = p[3] / 255;
        // fondo ajedrez para transparencia
        const bg = ((x >> 1) + (y >> 1)) & 1 ? 150 : 190;
        timg[o] = Math.round(p[0] * a + bg * (1 - a));
        timg[o + 1] = Math.round(p[1] * a + bg * (1 - a));
        timg[o + 2] = Math.round(p[2] * a + bg * (1 - a));
        timg[o + 3] = 255;
      }
    }
  });
  writePNG((process.argv[3]||'/workspace/project/f25_texturas.png'), TW, TH, timg);
})();
