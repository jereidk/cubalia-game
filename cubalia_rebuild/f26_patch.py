#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Fase 26: más mobs — ciervo, camello, panda, jabalí, llama y perro salvaje.
import io, sys

SRC = '/workspace/project/Cubalia_patched.html'
src = open(SRC, encoding='utf-8').read()


def rep(old, new, cnt=1):
    global src
    n = src.count(old)
    assert n == cnt, 'COUNT %d != %d :: %r' % (n, cnt, old[:90])
    src = src.replace(old, new)


NEWT = "type==='ciervo'||type==='camello'||type==='panda'||type==='jabali'||type==='llama'||type==='perro'"

# ---------- 1) stats (MD) ----------
rep(" fish:{n:'Pez',w:.45,h:.28,sc:1,hp:3,sp:1.8,xp:1,q:1,aq:1,dr:[['Pescado crudo',0,1]]}};",
    """ fish:{n:'Pez',w:.45,h:.28,sc:1,hp:3,sp:1.8,xp:1,q:1,aq:1,dr:[['Pescado crudo',0,1]]},
 /* fase 26: más mobs */
 ciervo:{n:'Ciervo',w:.6,h:1.4,sc:1,hp:10,sp:2.7,xp:2,q:1,dr:[['Carne cruda',1,3],['Cuero',0,2]]},
 camello:{n:'Camello',w:.9,h:1.9,sc:1,hp:16,sp:2.0,xp:2,q:1,dr:[['Cuero',0,2],['Carne cruda',1,2]]},
 panda:{n:'Panda',w:.8,h:1.2,sc:1,hp:16,sp:1.4,xp:3,q:1,dr:[]},
 jabali:{n:'Jabalí',w:.7,h:1,sc:1,hp:14,sp:2.2,xp:3,q:1,nt:1,det:12,dmg:4,dr:[['Carne cruda',1,3]]},
 llama:{n:'Llama',w:.8,h:1.8,sc:1,hp:14,sp:2.0,xp:2,q:1,dr:[['Cuero',0,2],['Lana',0,1]]},
 perro:{n:'Perro salvaje',w:.6,h:1,sc:1,hp:12,sp:3.1,hs:1,det:18,xp:3,dmg:3,dr:[]}};""")

# ---------- 2) modelos (QUAD) ----------
rep(" bear:()=>({body:[1,.85,1.4],head:[.55,.5,.45],lh:.5,lw:.32,c:[.93,.93,.9],leg:[.88,.88,.84]})};",
    """ bear:()=>({body:[1,.85,1.4],head:[.55,.5,.45],lh:.5,lw:.32,c:[.93,.93,.9],leg:[.88,.88,.84]}),
 ciervo:v=>({body:[.5,.42,.95],head:[.3,.3,.34],lh:.6,lw:.12,c:v?[.74,.7,.66]:[.62,.42,.24],belly:[.86,.76,.62],leg:[.42,.28,.16]}),
 camello:()=>({body:[.62,.62,1.15],head:[.32,.44,.32],lh:.8,lw:.17,c:[.78,.66,.44],belly:[.9,.84,.7],leg:[.72,.6,.42]}),
 panda:()=>({body:[.66,.6,.95],head:[.4,.38,.38],lh:.3,lw:.17,c:[.95,.95,.96],belly:[.9,.9,.92],leg:[.16,.16,.18]}),
 jabali:()=>({body:[.6,.55,.95],head:[.34,.32,.36],lh:.32,lw:.15,c:[.36,.3,.26],belly:[.5,.42,.36],leg:[.26,.22,.2]}),
 llama:()=>({body:[.55,.55,.95],head:[.3,.36,.32],lh:.7,lw:.14,c:[.9,.86,.76],belly:[.95,.93,.86],leg:[.78,.74,.64]}),
 perro:()=>({body:[.42,.4,.78],head:[.4,.36,.34],lh:.34,lw:.12,c:[.5,.44,.4],belly:[.72,.68,.64],leg:[.4,.36,.32]})};""")

# ---------- 3) mDetailNew: ojos ----------
rep(" else if(type==='goat')eye(hw*.3,ey,.075,.065,[.95,.85,.3],[.05,.04,.03],.4,0);",
    " else if(type==='goat')eye(hw*.3,ey,.075,.065,[.95,.85,.3],[.05,.04,.03],.4,0);\n else if(" + NEWT + ")eye(hw*.29,ey,.065,.055,[.08,.05,.03],[.04,.03,.02],.8,0);")

# ---------- 4) mDetailNew: morro, orejas y extras ----------
goat_branch = "else if(type==='goat'){const horn=[.55,.46,.32];muzzle(.2,.17,.12);both('hd',.08,.24,.08,.1,hy+hh/2+.1,-.04,horn);both('hd',.08,.08,.16,.1,hy+hh/2+.2,-.14,horn);both('hd',.16,.07,.08,hw/2+.07,hy+.06,0,c);add('hd',.09,.18,.07,0,hy-hh/2-.07,fz*.7,[.94,.92,.88]);add('bd',.1,.18,.1,0,.2,-bd/2-.03,c)}}"
assert src.count(goat_branch) == 1, src.count(goat_branch)
new_branch = (goat_branch[:-1] +
    "else if(" + NEWT + "){"
    "const earC=type==='panda'?[.14,.14,.16]:type==='jabali'?[.22,.18,.15]:type==='perro'?mulA(c,.72):c;"
    "const snoutC=type==='panda'?[.1,.1,.12]:type==='jabali'?mulA(c,.78):mulA(c,.9);"
    "add('hd',hw*.5,hh*.18,hdp*.22,0,hy-hh*.22,fz+hdp*.12,snoutC);"
    "add('hd',.04,.03,.02,0,hy-hh*.2,fz+hdp*.24,dk);"
    "ears(.07,.12,earC);"
    "if(type==='ciervo'){both('hd',.035,.2,.035,hw*.18,hy+hh*.7,-.03,[.72,.64,.5]);both('hd',.03,.13,.03,hw*.26,hy+hh*.82,-.05,[.72,.64,.5])}"
    "if(type==='camello'){add('bd',bw*.66,bh*.5,bd*.6,0,bh/2+bh*.22,0,c);both('hd',hw*.14,hh*.12,.04,hw*.3,hy+hh/2,0,mulA(c,.9))}"
    "if(type==='panda'){const bl=[.13,.13,.15];both('hd',.11,.1,.02,hw*.3,ey+.01,hdp*.5,bl);both('hd',.11,.1,.06,hw*.36,hy+hh/2+.05,-.02,bl);both('bd',bw*.24,bh*.55,bw*.24,-bw*.28,bh*.12,0,bl);both('bd',bw*.24,bh*.55,bw*.24,bw*.28,bh*.12,0,bl);add('hd',hw*.42,hh*.2,hdp*.2,0,hy-hh*.22,fz+hdp*.12,[.1,.1,.12])}"
    "if(type==='jabali'){both('hd',.032,.09,.032,hw*.14,hy-hh*.3,fz+hdp*.08,[.94,.92,.84])}"
    "if(type==='llama'){add('bd',hw*.42,hh*.85,.42,0,bh*.5+hh*.32,hdp*-.06,c);both('hd',.05,.15,.04,hw*.28,hy+hh/2+.06,-.02,mulA(c,.96))}"
    "if(type==='perro'){add('bd',.16,.16,.3,0,.12,-bd/2-.14,c)}}"
    "}")
rep(goat_branch, new_branch)

# ---------- 5) fauna por bioma ----------
rep(" FAUNA={0:FM,5:FM,12:FM,1:FB,2:FB,13:FB,6:['pig','chicken','chicken'],3:['wolf','fox','rabbit','sheep'],8:['goat','goat','sheep'],11:FH,15:FH,4:['rabbit'],14:['rabbit','goat'],10:['rabbit']};",
    """ FAUNA={0:FM,5:FM,12:FM,1:FB,2:FB,13:FB,6:['pig','chicken','chicken'],3:['wolf','fox','rabbit','sheep'],8:['goat','goat','sheep'],11:FH,15:FH,4:['rabbit'],14:['rabbit','goat'],10:['rabbit']};
 /* fase 26: fauna de las zonas nuevas y refuerzos */
 FAUNA[1]=FB.concat(['ciervo','jabali']);FAUNA[2]=FB.concat(['ciervo','jabali']);FAUNA[13]=FB.concat(['ciervo','panda']);
 FAUNA[12]=FM.concat(['ciervo','llama']);FAUNA[8]=['goat','goat','sheep','llama'];FAUNA[4]=['rabbit','camello'];
 FAUNA[6]=['pig','chicken','chicken','panda'];FAUNA[7]=['pig','jabali','chicken'];
 FAUNA[17]=['panda','ciervo','chicken','sheep'];FAUNA[18]=['llama','rabbit','sheep'];FAUNA[19]=['pig','chicken'];FAUNA[20]=['camello','rabbit'];""")

# ---------- 6) selección de hostiles: añade perro ----------
rep("const q=Math.random();let t=q<.4?'zombie':q<.65?'skeleton':q<.85?'creeper':ns<2?'spider':'zombie';",
    "const q=Math.random();let t=q<.36?'zombie':q<.58?'skeleton':q<.74?'creeper':q<.85?'perro':ns<2?'spider':'zombie';")

# ---------- 7) hostiles por zona nueva ----------
rep("hb===6||hb===7?['slime',.35]:null;",
    "hb===6||hb===7?['slime',.35]:hb===19?['slime',.4]:hb===20?['mummy',.45]:hb===17?['perro',.3]:null;")

# ---------- 8) permitir fauna pasiva en campo de hongos y matorral árido ----------
rep("if(!tab||!(gnd===ID.GRASS||([3,4,8,10,11,14,15].includes(bi)&&[1,2,4,11,12,13,14,33].includes(gnd))))return;",
    "if(!tab||!(gnd===ID.GRASS||([3,4,8,10,11,14,15,19,20].includes(bi)&&[1,2,4,11,12,13,14,33,NID['Micelio']].includes(gnd))))return;")

# ---------- 9) sonidos: reutiliza los de mobs parecidos ----------
rep(" switch(type+':'+kind){",
    " const MSNDMAP={ciervo:'horse',camello:'horse',panda:'bear',jabali:'pig',llama:'sheep',perro:'wolf'};if(MSNDMAP[type])type=MSNDMAP[type];\n switch(type+':'+kind){")

# ---------- 10) huevos de generación (tiles libres 171-176) ----------
rep("B('Tallo de hongo',[239,239,238],.4));",
    "B('Tallo de hongo',[239,239,238],.4));\n/* fase 26: huevos de los mobs nuevos (tiles 171-176) */\n[['Huevo de ciervo','ciervo',171],['Huevo de camello','camello',172],['Huevo de panda','panda',173],['Huevo de jabalí','jabali',174],['Huevo de llama','llama',175],['Huevo de perro','perro',176]].forEach(([n,t,ti])=>REG.push(IT(n,ti,{egg:t,st:16})));")

# ---------- 11) textura de los huevos (tp15) ----------
rep("else if(t===180){Dc(8,9,4.4,[170,176,190]);",
    "else if(t>=171&&t<=176){const cols=[[150,110,60],[214,196,150],[240,240,244],[96,72,52],[226,214,186],[120,110,108]][t-171];for(let b=0;b<16;b++)for(let a=0;a<16;a++){const ox=(a-7.5)/5.2,oy=(b-8.2)/6.6,d=ox*ox+oy*oy;if(d>1)continue;const edge=d>.78,spot=h(a,b,t+3)>.72&&d<.55,n=(h(a,b,t)-.5)*14,cc=edge?[40,30,25]:spot?cols.map(v=>Math.max(0,v-55)):cols;P(a,b,[Math.min(255,cc[0]+n),Math.min(255,cc[1]+n),Math.min(255,cc[2]+n),255])}}\nelse if(t===180){Dc(8,9,4.4,[170,176,190]);")

# ---------- 12) recuento de registro ----------
rep("if(REG.length!==240||NID['Mesa de crafteo']!==45||NID['Palo']!==50)return'ids '+REG.length;",
    "if(REG.length!==246||NID['Mesa de crafteo']!==45||NID['Palo']!==50)return'ids '+REG.length;")

# ---------- 13) pruebas f26 ----------
rep(" el.textContent+='\\nFase 19: '+out.filter(s=>s[0]==='P').length+'/'+out.length+' PASS'}",
    """await T('f26 · mobs nuevos: 6 tipos con modelo válido (≤12 mallas)',async()=>{const ns=['ciervo','camello','panda','jabali','llama','perro'];let bad='';for(const t of ns){if(!MD[t]||!RIG[t]){bad+=t+'?' ;continue}const b=mBuild(t,0);const n=b.grp.children.length;let nan=false;b.grp.traverse(o=>{if(o.isMesh){const c=o.geometry.attributes.color.array;for(let i=0;i<c.length;i+=7)if(!isFinite(c[i])||c[i]<0)nan=true}});if(!n||n>12||nan)bad+=t+':'+n+(nan?'NaN':'');b.mat.dispose()}return!bad||bad});
 await T('f26 · huevos de mob nuevo, fauna válida y perro hostil',async()=>{const ns=['ciervo','camello','panda','jabali','llama','perro'];let bad='';for(const t of ns){if(!REG.some(r=>r.egg===t))bad+='sin huevo '+t+';'}for(const bi in FAUNA)for(const t of FAUNA[bi])if(!MD[t])bad+='fauna '+bi+':'+t+';';if(!MD.perro.hs)bad+='perro no hostil';return!bad||bad});
 el.textContent+='\\nFase 19: '+out.filter(s=>s[0]==='P').length+'/'+out.length+' PASS'}""")

# ---------- 14) título ----------
rep("<title>Cubalia · Fase 25</title>", "<title>Cubalia · Fase 26</title>")
rep('Cubalia · Fase 25 · Zonas nuevas: cerezal, estepa, campo de hongos y matorral árido',
    'Cubalia · Fase 26 · Más mobs: ciervo, camello, panda, jabalí, llama y perro salvaje')

open(SRC, 'w', encoding='utf-8').write(src)
print('OK: fase 26 aplicada, %d bytes' % len(src))