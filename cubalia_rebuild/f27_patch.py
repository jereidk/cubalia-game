#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Fase 27: el sol se ve siempre — halo atmosferico amplio en el cielo y rayos
# (god rays) con un rango angular mucho mayor, en vez de solo al mirarlo de frente.
import sys

SRC = '/workspace/project/Cubalia_Fase_26.html'
OUT = '/workspace/project/Cubalia_Fase_27.html'
src = open(SRC, encoding='utf-8').read()


def rep(old, new, cnt=1):
    global src
    n = src.count(old)
    assert n == cnt, 'COUNT %d != %d :: %r' % (n, cnt, old[:90])
    src = src.replace(old, new)


# ---------- 1) version/titulo ----------
rep('<title>Cubalia · Fase 26</title>', '<title>Cubalia · Fase 27</title>')
rep('Cubalia · Fase 26 · Más mobs: ciervo, camello, panda, jabalí, llama y perro salvaje',
    'Cubalia · Fase 27 · Sol visible siempre: halo atmosférico amplio y rayos desde cualquier ángulo')

# ---------- 2) shader del cielo: halo del sol mucho mas amplio ----------
# Antes el brillo decaia con pow(cs,90) y pow(cs,6); solo se notaba pegado al disco.
# Ahora se suma un halo ancho (pow(cs,2.4) y pow(cs,9)) visible desde muy lejos
# del centro, de modo que el sol "se ve" aunque no lo mires de frente.
rep("'col+=uSC*(smoothstep(.99955,.99975,cs)*(2.2+uHDR*12.)+pow(max(cs,0.),90.)*.5+pow(max(cs,0.),6.)*.12);'+",
    "'float sdsc=smoothstep(.99955,.99975,cs);float sgl=max(cs,0.);col+=uSC*(sdsc*(2.2+uHDR*12.)+pow(sgl,64.)*.60+pow(sgl,9.)*.26+pow(sgl,2.4)*.10);'+")

# ---------- 3) god rays: aparecen en un arco mucho mayor ----------
# Antes solo entraban con dot(vista,sol) > .2 y saturados a .75. Ahora empiezan
# al borde mismo de la vista (-.08) y suben suave, visibles desde casi cualquier angulo.
rep('const L=SU2.uSun.value,f=_fw.dot(L),k=uwState?0:smx(.2,.75,f)*smx(-.04,.1,L.y)*(1-W.int);',
    'const L=SU2.uSun.value,f=_fw.dot(L),k=uwState?0:smx(-.08,.55,f)*smx(-.04,.1,L.y)*(1-W.int);')

open(OUT, 'w', encoding='utf-8').write(src)
print('OK: Fase 27 escrita, %d bytes' % len(src))
