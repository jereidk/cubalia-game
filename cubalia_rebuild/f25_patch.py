#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Fase 25: "más zonas" — generador v5 con 4 biomas nuevos (cerezal, estepa,
# campo de hongos, matorral árido) y 5 bloques nuevos (tiles 232-239).
import sys

SRC = '/workspace/project/Cubalia_patched.html'
src = open(SRC, encoding='utf-8').read()


def rep(old, new, cnt=1):
    global src
    n = src.count(old)
    assert n == cnt, 'COUNT %d != %d :: %r' % (n, cnt, old[:90])
    src = src.replace(old, new)


# ---------- 0) versionado ----------
rep("let GV=2,GM='survival',GMsel='survival',lastJ=0;",
    "let GV=2,GM='survival',GMsel='survival',lastJ=0;")

# worker scopio inicial
rep("let V4=true;let V3=true;/* generador 3",
    "let V5=true;let V4=true;let V3=true;/* generador 3")

# worker: gen handler
rep("if(m.t==='gen'){V2=m.gv!==1;V3=m.gv>=3;V4=m.gv>=4;",
    "if(m.t==='gen'){V2=m.gv!==1;V3=m.gv>=3;V4=m.gv>=4;V5=m.gv>=5;")

# worker: spawn handler
rep("else if(m.t==='spawn'){V2=m.gv!==1;V3=m.gv>=3;V4=m.gv>=4;",
    "else if(m.t==='spawn'){V2=m.gv!==1;V3=m.gv>=3;V4=m.gv>=4;V5=m.gv>=5;")

# mundo nuevo (botón Jugar) => generador 5
rep("$('play').disabled=true;GV=4;wk[0]",
    "$('play').disabled=true;GV=5;wk[0]")

# guardar/cargar: conserva el generador 5; los viejos siguen igual
rep("GV=o.gv===1?1:o.gv===4?4:o.gv===3?3:2;",
    "GV=o.gv===1?1:o.gv===5?5:o.gv===4?4:o.gv===3?3:2;")

# ---------- 1) registro de bloques (tiles 232-239) ----------
rep("const NID={};REG.forEach((r,i)=>{NID[r.n]=i});",
    """/* ---- fase 25: más zonas (tiles 232-239) ---- */
REG.push(B('Hojas de cerezo',[232,232,232],.2,{o:0,c:1,f:1}),B('Tronco de cerezo',[234,234,233],2),B('Micelio',[235,2,236],.6),B('Hongo gigante',[237,237,237],.4),B('Tallo de hongo',[239,239,238],.4));
const NID={};REG.forEach((r,i)=>{NID[r.n]=i});""")

# ---------- 2) herramientas ----------
rep("tagT('a',0,[6,8,25,27,29,32,45,48]);tagT('s',0,[2,3,4,11,12,13,33]);",
    "tagT('a',0,[6,8,25,27,29,32,45,48]);tagT('s',0,[2,3,4,11,12,13,33]);['Tronco de cerezo','Tallo de hongo','Hongo gigante'].forEach(n=>tagT('a',0,[NID[n]]));tagT('s',0,[NID['Micelio']]);")
rep("[6,8,25,27,29,45,48].forEach(i=>{REG[i].fu=15});",
    "[6,8,25,27,29,45,48,NID['Tronco de cerezo'],NID['Tallo de hongo']].forEach(i=>{REG[i].fu=15});")

# ---------- 3) sueltos ----------
rep("dset([26,28,30],()=>Math.random()<.1?[[N('Palo'),1]]:[]);",
    "dset([NID['Hojas de cerezo']],()=>Math.random()<.08?[[N('Palo'),1]]:[]);dset([NID['Hongo gigante']],()=>[[N('Seta roja'),rnd2(0,2)],[N('Seta marrón'),rnd2(0,1)]]);dset([NID['Tallo de hongo']],()=>[[N('Seta roja'),1]]);dset([NID['Micelio']],()=>[[2,1]]);dset([26,28,30],()=>Math.random()<.1?[[N('Palo'),1]]:[]);")

# ---------- 4) recetas ----------
rep("['Tronco','Tronco de abedul','Tronco de pino','Tronco de jungla'].forEach(l=>shapeless([l],'Tablones',4));",
    "['Tronco','Tronco de abedul','Tronco de pino','Tronco de jungla','Tronco de cerezo'].forEach(l=>shapeless([l],'Tablones',4));shapeless(['Seta roja','Tierra'],'Micelio');shapeless(['Seta marrón','Tierra'],'Micelio');")

# ---------- 5) lista de biomas (HUD) ----------
rep("const BIOMES=['Llanura','Bosque','Abedular','Taiga','Desierto','Sabana','Jungla','Pantano','Montañas','Océano','Playa','Tundra','Prado florido','Bosque antiguo','Cañones','Hielos puntiagudos','Tierras volcánicas'];",
    "const BIOMES=['Llanura','Bosque','Abedular','Taiga','Desierto','Sabana','Jungla','Pantano','Montañas','Océano','Playa','Tundra','Prado florido','Bosque antiguo','Cañones','Hielos puntiagudos','Tierras volcánicas','Cerezal','Estepa','Campo de hongos','Matorral árido'];")

# ---------- 6) índices de los bloques nuevos dentro del worker ----------
rep("REG.forEach((r,i)=>{OPQ[i]=r.o?1:0;FIL[i]=r.f||0;EM[i]=r.e||0});",
    "REG.forEach((r,i)=>{OPQ[i]=r.o?1:0;FIL[i]=r.f||0;EM[i]=r.e||0});\nconst NB5={MI:REG.findIndex(r=>r.n==='Micelio'),CE:REG.findIndex(r=>r.n==='Hojas de cerezo'),CL:REG.findIndex(r=>r.n==='Tronco de cerezo'),HC:REG.findIndex(r=>r.n==='Hongo gigante'),TS:REG.findIndex(r=>r.n==='Tallo de hongo')};")

# ---------- 7) asignación de biomas 17-20 ----------
rep(""" if(V3&&b===12){const pd=sm(.55,.7,pn(wx/26,wz/26,s+97))*sm(SEA+8,SEA+3,TH);TH=Math.min(116,Math.max(SEA+2,TH+Math.round(pn(wx/40,wz/40,s+90)*4+pn(wx/17,wz/17,s+91)*1.5)));if(pd>0)TH=Math.round(TH*(1-pd)+(SEA-2)*pd);if(TH<=SEA-1)b=9}
 TB=b}""",
    """ if(V3&&b===12){const pd=sm(.55,.7,pn(wx/26,wz/26,s+97))*sm(SEA+8,SEA+3,TH);TH=Math.min(116,Math.max(SEA+2,TH+Math.round(pn(wx/40,wz/40,s+90)*4+pn(wx/17,wz/17,s+91)*1.5)));if(pd>0)TH=Math.round(TH*(1-pd)+(SEA-2)*pd);if(TH<=SEA-1)b=9}
 if(V5&&TH>SEA-1&&b!==9&&b!==10){
  const z1=pn(wx/230+4.7,wz/230-6.2,s+80),z2=pn(wx/340-8.9,wz/340+3.3,s+81);
  if(b===0&&z1>.10)b=17;
  else if(b===1||b===2){if(z1>.16)b=17;else if(z2>.40&&b===1)b=19;else if(z2<-.46&&b===0)b=18}
  else if((b===4||b===5)&&z2>.42)b=20}
 TB=b}""")

# ---------- 8) superficie por bioma ----------
rep("else if(b===16){const g=pn(wx/11,wz/11,s+75);SB=g>.3?44:g<-.18?13:1;SF=1;SD=2}",
    "else if(b===16){const g=pn(wx/11,wz/11,s+75);SB=g>.3?44:g<-.18?13:1;SF=1;SD=2}\n else if(b===17){SB=3;SF=2}\n else if(b===18){SB=3;SF=2}\n else if(b===19){SB=NB5.MI;SF=2}\n else if(b===20){SB=pn(wx/33,wz/33,s+77)>.5?4:3;SF=2;SD=3}")

# ---------- 9) TP/DEC nuevos ----------
old_dec = " [.30,.01,.26,.002,0,.004],[.12,.20,.01,.07,0,0],[0,0,0,0,.02,0],[0,0,0,0,0,0],[0,0,0,0,0,0]];"
assert src.count(old_dec) == 1
rep(old_dec, old_dec + "\nTP.push(.55,.2,.35,.03);DEC[17]=[.18,0,.10,0,0,0];DEC[18]=[.22,.02,.02,0,.012,0];DEC[19]=[.02,0,0,.12,0,0];DEC[20]=[.01,0,0,0,.03,0];")

# ---------- 10) vegetación: setas sobre micelio + cactus en el árido ----------
rep("""  if(V3&&b===12&&(g===3||g===33)){const pt=pn(wx/8+5.5,wz/8-2.2,seed+95),q=hs(wx,wz,seed+41);let p=0;
   if(pt>.12){if(q<.6)p=pn(wx/4.5,wz/4.5,seed+96)>0?38:39;else if(q<.78)p=36}else if(q<.36)p=36;else if(q<.3615)p=32;
   if(p)bl[I(x,h+1,z)]=p;continue}
  const dc=DEC[b],r=hs(wx,wz,seed+41);let a=0,pid=0;
  if(g===3||g===33){if(r<(a+=dc[0]))pid=36;else if(r<(a+=dc[1]))pid=37;else if(r<(a+=dc[2]))pid=hs(wx,wz,seed+42)<.5?38:39;else if(r<(a+=dc[3]))pid=hs(wx,wz,seed+42)<.5?40:41;else if(r<(a+=dc[5]))pid=32}
  else if(g===4&&b===4&&r<dc[4])pid=43;""",
    """  if(V3&&b===12&&(g===3||g===33)){const pt=pn(wx/8+5.5,wz/8-2.2,seed+95),q=hs(wx,wz,seed+41);let p=0;
   if(pt>.12){if(q<.6)p=pn(wx/4.5,wz/4.5,seed+96)>0?38:39;else if(q<.78)p=36}else if(q<.36)p=36;else if(q<.3615)p=32;
   if(p)bl[I(x,h+1,z)]=p;continue}
  if(V5&&b===19&&(g===NB5.MI||g===3)){const q=hs(wx,wz,seed+44);if(q<.16)bl[I(x,h+1,z)]=q<.085?40:41;continue}
  const dc=DEC[b],r=hs(wx,wz,seed+41);let a=0,pid=0;
  if(g===3||g===33){if(r<(a+=dc[0]))pid=36;else if(r<(a+=dc[1]))pid=37;else if(r<(a+=dc[2]))pid=hs(wx,wz,seed+42)<.5?38:39;else if(r<(a+=dc[3]))pid=hs(wx,wz,seed+42)<.5?40:41;else if(r<(a+=dc[5]))pid=32}
  else if(g===4&&(b===4||b===20)&&r<dc[4])pid=43;""")

# ---------- 11) árboles nuevos: cerezo y hongos gigantes ----------
rep("  const rr=hs(ox,oz,seed+64);let ty;if(b===16)continue;",
    """  const rr=hs(ox,oz,seed+64);let ty;if(b===16)continue;
  if(b===20)continue;
  if(b===17){const h=4+((rr*3)|0);ty=th+h;for(let y=th+1;y<=ty;y++)put(ox,y,oz,NB5.CL,true);disc(ox,ty-1,oz,2,NB5.CE,.45);disc(ox,ty,oz,2,NB5.CE,.55);disc(ox,ty+1,oz,1,NB5.CE,0);put(ox,ty+1,oz,NB5.CE,false);continue}
  if(b===19){const big=rr<.5,h=big?4+((rr*5)|0):2+((rr*2)|0);ty=th+h;for(let y=th+1;y<=ty;y++)put(ox,y,oz,NB5.TS,true);
   if(big){for(let dz=-2;dz<=2;dz++)for(let dx=-2;dx<=2;dx++){if(Math.abs(dx)===2&&Math.abs(dz)===2&&hs(ox+dx,oz+dz,seed+88)<.45)continue;put(ox+dx,ty,oz+dz,NB5.HC,false)}put(ox,ty+1,oz,NB5.HC,false)}
   else{for(let dz=-1;dz<=1;dz++)for(let dx=-1;dx<=1;dx++)if(Math.abs(dx)+Math.abs(dz)<=1)put(ox+dx,ty,oz+dz,NB5.HC,false)}
   continue}""")

# ---------- 12) aldeas/ciudades pueden nacer en zonas nuevas ----------
rep("OKB=new Set([0,1,2,3,4,5,6,11,12,13]);",
    "OKB=new Set([0,1,2,3,4,5,6,11,12,13,17,20]);")

# ---------- 13) punto de aparición ----------
rep("return(TB<=3||TB===5||TB===6||TB===11||TB===12||TB===13)&&TH>=SEA+3&&TH<=SEA+24&&TM<.2",
    "return(TB<=3||TB===5||TB===6||TB===11||TB===12||TB===13||TB===17||TB===18||TB===20)&&TH>=SEA+3&&TH<=SEA+24&&TM<.2")

# ---------- 14) texturas de los tiles 232-239 ----------
rep("""   return[250,245,230,255]}
 }
 return Z}""",
    """   return[250,245,230,255]}
  /* fase 25: zonas nuevas (cerezal, micelio y hongos) */
  case 232:{const k=(h(x,y,40)-.5)*26;if(h(x,y,41)<.07)return Z;return[232+k,148+k,192+k,255]}
  case 233:{const s=(x%4===0)?-16:0,k=(h(x,y,42)-.5)*14;return[126+k+s,92+k+s,102+k+s,255]}
  case 234:{const r=Math.hypot(x-7.5,y-7.5),k=(h(x,y,43)-.5)*14;return r%5<1.4?[176+k,124+k,130+k,255]:[214+k,168+k,164+k,255]}
  case 235:{const k=(h(x,y,44)-.5)*20,s=h(x,y,45)>.78?-24:h(x,y,45)<.2?10:0;return[128+k+s,128+k+s,140+k+s,255]}
  case 236:{const k=(h(x,y,46)-.5)*14;return y<=1?[138+k,138+k,150+k,255]:[112+k,90+k,66+k,255]}
  case 237:{const k=(h(x,y,47)-.5)*20,sp=h(x,y,48)>.74;return Math.hypot(x-7.5,y-7.5)>7.2?[64,36,40,255]:sp?[240,230,214,255]:[198+k,44+k,50+k,255]}
  case 238:{const k=(h(x,y,49)-.5)*20,g=(y%7===0)?-14:0;return[214+k+g,206+k+g,184+k+g,255]}
  case 239:{const k=(h(x,y,50)-.5)*16;return Math.hypot(x-7.5,y-7.5)<3?[226+k,218+k,196+k,255]:[188+k,180+k,164+k,255]}
 }
 return Z}""")

# ---------- 15) autotest: recuento y pruebas nuevas ----------
rep("if(REG.length!==235||NID['Mesa de crafteo']!==45||NID['Palo']!==50)return'ids '+REG.length;",
    "if(REG.length!==240||NID['Mesa de crafteo']!==45||NID['Palo']!==50)return'ids '+REG.length;")

rep("el.textContent+='\\nFase 19: '+out.filter(s=>s[0]==='P').length+'/'+out.length+' PASS'}",
    """await T('f25 · texturas de zonas nuevas (232-239) con contenido',async()=>{let bad='';for(let t=232;t<=239;t++){let n=0;for(let y=0;y<16;y++)for(let x=0;x<16;x++)if(tp19(t,x,y)[3])n++;if(n<14)bad+=t+':'+n+' '}return!bad||bad});
 await T('f25 · generador 5: hay cerezos, micelio y hongos; determinista y distinto del 4',async()=>{const W5=fakeW(),g5=m=>new Promise(ok=>{W5.onmessage=e=>ok(e.data);W5.postMessage(m)});
  const a=await g5({t:'gen',cx:0,cz:0,seed:2026,gv:5}),b=await g5({t:'gen',cx:0,cz:0,seed:2026,gv:5}),c=await g5({t:'gen',cx:0,cz:0,seed:2026,gv:4});let hit=new Set();
  for(let k=0;k<36;k++){const g=await g5({t:'gen',cx:k%6*6-15,cz:Math.floor(k/6)*6-15,seed:2026,gv:5});for(const v of g.blocks){if(v===NID['Tronco de cerezo']||v===NID['Hojas de cerezo'])hit.add('cerezo');if(v===NID['Micelio'])hit.add('micelio');if(v===NID['Hongo gigante']||v===NID['Tallo de hongo'])hit.add('hongo')}}
  const same=a.blocks.every((v,i)=>v===b.blocks[i]),diff=a.blocks.some((v,i)=>v!==c.blocks[i]);
  return(hit.size>=2&&same&&diff)||('zonas '+[...hit].join(',')+' det '+same+' dif '+diff)});
 await T('f25 · tronco de cerezo da tablones y micelio se fabrica con setas',async()=>{const m=matchRecipe([N('Tronco de cerezo')],1,1),n=matchRecipe([N('Seta roja'),N('Tierra')],2,1);return(m&&m.out===N('Tablones')&&n&&n.out===N('Micelio'))||'receta ausente'});
 el.textContent+='\\nFase 19: '+out.filter(s=>s[0]==='P').length+'/'+out.length+' PASS'}""")

# ---------- 16) título y pie ----------
rep("<title>Cubalia · Fase 24</title>", "<title>Cubalia · Fase 25</title>")
rep('Cubalia · Fase 24 · Ojos, huevos, casas y puertas',
    'Cubalia · Fase 25 · Zonas nuevas: cerezal, estepa, campo de hongos y matorral árido')

open(SRC, 'w', encoding='utf-8').write(src)
print('OK: patch aplicado, %d bytes' % len(src))