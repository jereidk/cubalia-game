#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Fase 28: mas fauna (rana, tortuga, mofeta) + equilibrio del perro salvaje.
# Anade definiciones, modelos, ojos/extras, fauna por bioma, sonidos, huevos y un
# test nuevo. No toca el generador ni el atlas de bloques, asi que las texturas y el
# mapa de biomas deben regenerar con md5 identico.
SRC = '/workspace/project/Cubalia_Fase_27.html'
OUT = '/workspace/project/Cubalia_Fase_28.html'
src = open(SRC, encoding='utf-8').read()


def rep(old, new, cnt=1):
    global src
    n = src.count(old)
    assert n == cnt, 'COUNT %d != %d :: %r' % (n, cnt, old[:90])
    src = src.replace(old, new)


# ---------- 1) MD: equilibrio del perro + nuevas especies ----------
rep("perro:{n:'Perro salvaje',w:.6,h:1,sc:1,hp:12,sp:3.1,hs:1,det:18,xp:3,dmg:3,dr:[]}};",
    """perro:{n:'Perro salvaje',w:.6,h:1,sc:1,hp:12,sp:2.8,hs:1,det:18,xp:3,dmg:2,dr:[]},
 /* fase 28: mas fauna */
 rana:{n:'Rana',w:.5,h:.35,sc:1,hp:4,sp:2.7,xp:1,q:1,dr:[['Carne cruda',0,1]]},
 tortuga:{n:'Tortuga',w:.7,h:.45,sc:1,hp:12,sp:1.1,xp:2,q:1,dr:[['Cuero',0,1]]},
 mofeta:{n:'Mofeta',w:.5,h:.45,sc:1,hp:10,sp:2.4,xp:2,q:1,nt:1,det:10,dmg:2,dr:[['Carne cruda',0,1]]}};""")

# ---------- 2) QUAD: modelos ----------
rep("perro:()=>({body:[.42,.4,.78],head:[.4,.36,.34],lh:.34,lw:.12,c:[.5,.44,.4],belly:[.72,.68,.64],leg:[.4,.36,.32]})};",
    """perro:()=>({body:[.42,.4,.78],head:[.4,.36,.34],lh:.34,lw:.12,c:[.5,.44,.4],belly:[.72,.68,.64],leg:[.4,.36,.32]}),
 rana:()=>({body:[.5,.3,.56],head:[.46,.36,.4],lh:.16,lw:.11,c:[.32,.66,.28],belly:[.82,.92,.62],leg:[.26,.55,.2]}),
 tortuga:()=>({body:[.7,.42,.9],head:[.3,.26,.3],lh:.14,lw:.14,c:[.3,.5,.28],belly:[.85,.8,.6],leg:[.28,.42,.22]}),
 mofeta:()=>({body:[.5,.42,.8],head:[.36,.32,.32],lh:.24,lw:.13,c:[.14,.13,.15],belly:[.3,.28,.3],leg:[.1,.09,.1]})};""")

# ---------- 3) mDetailNew: ojos + extras para las nuevas especies ----------
eye_line = "else if(type==='ciervo'||type==='camello'||type==='panda'||type==='jabali'||type==='llama'||type==='perro')eye(hw*.29,ey,.065,.055,[.08,.05,.03],[.04,.03,.02],.8,0);"
rep(eye_line,
    eye_line + "\n  else if(type==='rana')eye(hw*.42,hy+hh*.18,.11,.11,[.99,.92,.22],[.04,.06,.02],1,1);\n"
    "  else if(type==='tortuga')eye(hw*.3,ey,.06,.05,[.04,.03,.02],[.02,.02,.01],1,0);\n"
    "  else if(type==='mofeta')eye(hw*.29,ey,.055,.045,[.95,.95,.98],[.05,.04,.04],.85,0);\n"
    "  if(type==='rana'){add('hd',.3,.035,.02,0,hy-hh*.32,fz+.02,dk);add('bd',.34,.06,.3,0,-bh*.16,bd*.05,lt)}\n"
    "  else if(type==='tortuga'){const sh=[.2,.38,.22],sh2=[.14,.28,.16];add('bd',bw*1.03,bh*.62,bd*.99,0,bh*.16,0,sh);add('bd',bw*.5,.04,bd*1.0,0,bh*.5,0,sh2);add('bd',bw*1.0,.04,bd*.18,0,bh*.5,0,sh2);add('bd',.2,.08,.16,0,-bh*.1,bd/2+.02,mulA(c,.9))}\n"
    "  else if(type==='mofeta'){const wh=[.95,.95,.97];add('bd',.16,.03,bd*.98,0,bh*.52,0,wh);add('hd',.07,.18,.03,0,hy+hh*.15,fz+.02,wh);add('bd',.19,.32,.3,0,bh*.1,-bd/2-.17,c);add('bd',.16,.15,.15,0,bh*.28,-bd/2-.35,wh);ears(.06,.09,c)}")

# ---------- 4) fauna por bioma ----------
rep("FAUNA[17]=['panda','ciervo','chicken','sheep'];FAUNA[18]=['llama','rabbit','sheep'];FAUNA[19]=['pig','chicken'];FAUNA[20]=['camello','rabbit'];",
    """FAUNA[17]=['panda','ciervo','chicken','sheep'];FAUNA[18]=['llama','rabbit','sheep'];FAUNA[19]=['pig','chicken'];FAUNA[20]=['camello','rabbit'];
 /* fase 28: rana (pantano/jungla/cerezal), tortuga (playa), mofeta (bosques/llanura/prado/taiga) */
 FAUNA[7]=FAUNA[7].concat(['rana']);FAUNA[6]=FAUNA[6].concat(['rana']);FAUNA[17]=FAUNA[17].concat(['rana']);
 FAUNA[10]=(FAUNA[10]||[]).concat(['tortuga']);
 FAUNA[1]=FB.concat(['ciervo','jabali','mofeta']);FAUNA[0]=(FAUNA[0]||[]).concat(['mofeta']);FAUNA[12]=(FAUNA[12]||[]).concat(['mofeta']);FAUNA[3]=(FAUNA[3]||[]).concat(['mofeta']);""")

# ---------- 5) sonidos ----------
rep("const MSNDMAP={ciervo:'horse',camello:'horse',panda:'bear',jabali:'pig',llama:'sheep',perro:'wolf'};",
    "const MSNDMAP={ciervo:'horse',camello:'horse',panda:'bear',jabali:'pig',llama:'sheep',perro:'wolf',rana:'rabbit',tortuga:'sheep',mofeta:'fox'};")

# ---------- 6) huevos de generacion (tiles 177-179) ----------
rep("[['Huevo de ciervo','ciervo',171],['Huevo de camello','camello',172],['Huevo de panda','panda',173],['Huevo de jabalí','jabali',174],['Huevo de llama','llama',175],['Huevo de perro','perro',176]]",
    "[['Huevo de ciervo','ciervo',171],['Huevo de camello','camello',172],['Huevo de panda','panda',173],['Huevo de jabalí','jabali',174],['Huevo de llama','llama',175],['Huevo de perro','perro',176],['Huevo de rana','rana',177],['Huevo de tortuga','tortuga',178],['Huevo de mofeta','mofeta',179]]")

# ---------- 7) textura de los huevos: rango 171..179 ----------
rep("else if(t>=171&&t<=176){const cols=[[150,110,60],[214,196,150],[240,240,244],[96,72,52],[226,214,186],[120,110,108]][t-171];",
    "else if(t>=171&&t<=179){const cols=[[150,110,60],[214,196,150],[240,240,244],[96,72,52],[226,214,186],[120,110,108],[110,200,120],[120,150,100],[60,60,66]][t-171];")

# ---------- 8) conteo de registro en el test interno (246 -> 249) ----------
rep("if(REG.length!==246||NID['Mesa de crafteo']!==45||NID['Palo']!==50)return'ids '+REG.length;",
    "if(REG.length!==249||NID['Mesa de crafteo']!==45||NID['Palo']!==50)return'ids '+REG.length;")

# ---------- 9) test nuevo en la bateria ?test=1 ----------
rep(" el.textContent+='\\nFase 19: '",
    " await T('f28 · rana/tortuga/mofeta: modelo, huevo y fauna',async()=>{const ns=['rana','tortuga','mofeta'];let bad='';for(const t of ns){if(!MD[t]||!RIG[t]){bad+=t+'?' ;continue}const b=mBuild(t,0);const n=b.grp.children.length;if(!n||n>12)bad+=t+':'+n;b.mat.dispose();if(!REG.some(r=>r.egg===t))bad+='sin huevo '+t+';'}for(const bi in FAUNA)for(const t of FAUNA[bi])if(!MD[t])bad+='fauna '+bi+':'+t+';';return!bad||bad});\n"
    " el.textContent+='\\nFase 19: '")

# ---------- 10) titulo / pie ----------
rep('<title>Cubalia · Fase 27</title>', '<title>Cubalia · Fase 28</title>')
rep('Cubalia · Fase 27 · Sol visible siempre: halo atmosférico amplio y rayos desde cualquier ángulo',
    'Cubalia · Fase 28 · Más fauna: rana, tortuga y mofeta (y perro equilibrado)')

open(OUT, 'w', encoding='utf-8').write(src)
print('OK: Fase 28 escrita, %d bytes' % len(src))
