# Cubalia

Juego de bloques tipo Minecraft en **un solo archivo HTML** (Three.js). Corre en navegador de escritorio y móvil.

## 🎮 Jugar

- Demo (GitHub Pages): **https://jereidk.github.io/cubalia-game/**
- O abre directamente **`Cubalia_Fase_28.html`** (necesita conexión: Three.js por CDN).

## Versiones

| Archivo | Bytes | Qué añade |
|---|---:|---|
| `Cubalia_Fase_28.html` | 412.726 | **Actual**: más fauna (rana, tortuga, mofeta) y perro salvaje equilibrado |
| `Cubalia_Fase_27.html` | 410.220 | El sol se ve siempre (halo amplio + rayos desde más ángulos) |
| `Cubalia_Fase_26.html` | 410.165 | 6 mobs nuevos + huevos |
| `Cubalia_Fase_25.html` | 405.086 | Zonas nuevas y 5 bloques |
| `Cubalia_Fase_24.html` | 400.170 | Base |
| `Cubalia_patched.html` | 400.170 | Copia de trabajo equivalente a la Fase 24 |

## Pruebas (`tests/`)

Node.js puro, sin dependencias. Ver [`tests/README.md`](tests/README.md).

```bash
node tests/test_f25.js Cubalia_Fase_28.html Cubalia_Fase_24.html   # 10/11 (ver nota)
node tests/render_textures.js Cubalia_Fase_28.html pruebas/f25_texturas.png
node tests/render_map.js      Cubalia_Fase_28.html pruebas/f25_mapa_biomas.png
```

En Fase 26/27/28 el test da 10/11: el registro pasa de 240 a 246 (Fase 26) y a 249
(Fase 28) por los huevos de generación. El resto pasa, incluida la comprobación de que
el generador v4 sigue idéntico a la Fase 24 y que texturas/mapa regeneran con md5 idéntico.

## Pruebas visuales (`pruebas/`)

- `f25_texturas.png`, `f25_mapa_biomas.png`, `f26_huevos.png`: de la sesión original.
- `f27_menu.png`, `f27_juego.png`: capturas de la Fase 27 en Chromium.
- `f28_rana.png`, `f28_tortuga.png`, `f28_mofeta.png`: modelos nuevos en la Galería.

## Kit de reconstrucción (`cubalia_rebuild/`)

Parches exactos por fase (`f25_patch.py`, `f26_patch.py`, `f27_patch.py`, `f28_patch.py`,
ediciones inline) y `build.sh`, que regenera Fase 25/26 desde la Fase 24 con verificación md5.
Ver [`cubalia_rebuild/LEEME.md`](cubalia_rebuild/LEEME.md).
