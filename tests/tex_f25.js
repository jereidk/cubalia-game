'use strict';
const fs = require('fs');
const html = fs.readFileSync((process.argv[2]||'/workspace/project/Cubalia_Fase_27.html'), 'utf-8');
const src = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const marker = "const $=i=>document.getElementById";
const pre = src.slice(0, src.indexOf(marker));
const scope = new Function('body', "'use strict';\n" + pre + "\nreturn eval(body);");
const out = scope(`(() => { return { tp19 }; })()`);
const { tp19 } = out;
const NA = [232, 233, 234, 235, 236, 237, 238, 239];
for (const t of NA) {
  console.log('===== tile ' + t + ' =====');
  for (let y = 0; y < 16; y++) {
    let line = '';
    for (let x = 0; x < 16; x++) {
      const [r, g, b, a] = tp19(t, x, y);
      if (a === 0) line += '  ';
      else line += '#' + Math.min(9, Math.floor(((r + g + b) / 3) / 28)).toString();
    }
    console.log(line);
  }
}