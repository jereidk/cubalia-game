'use strict';
const fs=require('fs'), zlib=require('zlib');
function crc32(buf){let c,crc=0xffffffff;for(let n=0;n<buf.length;n++){c=(crc^buf[n])&0xff;for(let k=0;k<8;k++)c=c&1?(c>>>1)^0xedb88320:c>>>1;crc=(crc>>>8)^c}return(crc^0xffffffff)>>>0}
function chunk(t,d){const T=Buffer.from(t,'ascii'),L=Buffer.alloc(4);L.writeUInt32BE(d.length,0);const C=Buffer.alloc(4);C.writeUInt32BE(crc32(Buffer.concat([T,d])),0);return Buffer.concat([L,T,d,C])}
function png(path,w,h,rgba){const sig=Buffer.from([137,80,78,71,13,10,26,10]);const ih=Buffer.alloc(13);ih.writeUInt32BE(w,0);ih.writeUInt32BE(h,4);ih[8]=8;ih[9]=6;const st=w*4,raw=Buffer.alloc((st+1)*h);for(let y=0;y<h;y++){raw[y*(st+1)]=0;rgba.copy(raw,y*(st+1)+1,y*st,y*st+st)}fs.writeFileSync(path,Buffer.concat([sig,chunk('IHDR',ih),chunk('IDAT',zlib.deflateSync(raw,{level:9})),chunk('IEND',Buffer.alloc(0))]))}
const html=fs.readFileSync((process.argv[2]||'/workspace/project/Cubalia_Fase_27.html'),'utf-8');
const src=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const pre=src.slice(0,src.indexOf("const $=i=>document.getElementById"));
const out=new Function('body',"'use strict';\n"+pre+"\nreturn eval(body);")(`(()=>{
  // worker falso SINCRONO
  const f={onmessage:null,postMessage(m){ if(w.onmessage) w.onmessage({data:m}); }};
  const w={onmessage:null,postMessage(m){ f.onmessage({data:m}); }};
  WF(f);
  const call=m=>{let got; w.onmessage=e=>got=e.data; w.postMessage(m); return got;};
  return {call};
})()`);
const call=out.call;
const COLS=120,ROWS=80,PXC=5,seed=2026;
const col={0:[120,180,90],1:[40,120,50],2:[90,160,90],3:[60,110,80],4:[230,210,140],5:[200,190,110],6:[30,150,40],7:[60,110,90],8:[140,140,150],9:[30,70,160],10:[240,225,160],11:[220,235,245],12:[150,200,90],13:[30,90,45],14:[200,120,70],15:[200,225,240],16:[80,60,60],17:[245,140,200],18:[205,185,110],19:[150,90,190],20:[215,160,90]};
const mw=COLS*PXC,mh=ROWS*PXC,img=Buffer.alloc(mw*mh*4);
const counts={};
for(let r=0;r<ROWS;r++)for(let c=0;c<COLS;c++){
  const g=call({t:'gen',cx:c-(COLS>>1),cz:r-(ROWS>>1),seed,gv:5});
  const b=g.bio[8+16*8]; counts[b]=(counts[b]||0)+1;
  const cc=col[b]||[0,0,0];
  for(let sy=0;sy<PXC;sy++)for(let sx=0;sx<PXC;sx++){const px=c*PXC+sx,py=r*PXC+sy,o=(py*mw+px)*4;img[o]=cc[0];img[o+1]=cc[1];img[o+2]=cc[2];img[o+3]=255}
}
png((process.argv[3]||'/workspace/project/f25_mapa_biomas.png'),mw,mh,img);
const tot=COLS*ROWS;
const nm={17:'Cerezal',18:'Estepa',19:'Hongos',20:'Arido'};
console.log('Mapa',mw+'x'+mh,'| nuevos:',[17,18,19,20].map(i=>nm[i]+'='+((100*(counts[i]||0)/tot).toFixed(1))+'%').join(' '));