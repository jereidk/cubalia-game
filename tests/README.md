# Tests y herramientas de Cubalia

Todos los scripts son **Node.js puro** (sin dependencias) y leen el juego desde un
`.html` de un solo archivo. Reciben la ruta del juego como primer argumento.

## Uso rápido

```bash
# Suite del generador/biomas (compara contra la Fase 24 para detectar regresiones)
node tests/test_f25.js Cubalia_Fase_27.html Cubalia_Fase_24.html

# Diagnósticos por consola
node tests/stats_f25.js  Cubalia_Fase_27.html   # % de biomas nuevos por semilla
node tests/map_f25.js    Cubalia_Fase_27.html   # mapa ASCII de biomas
node tests/tex_f25.js    Cubalia_Fase_27.html   # volcado de texturas nuevas

# Render de PNG (pruebas visuales)
node tests/render_textures.js Cubalia_Fase_27.html pruebas/f25_texturas.png
node tests/render_map.js      Cubalia_Fase_27.html pruebas/f25_mapa_biomas.png
```

## Resultados esperados

`test_f25.js` imprime `N/11 PASS`:

- **Fase 25** → `11/11 PASS`.
- **Fase 26 y 27** → `10/11 PASS`. El único fallo es `registro: 240 bloques`:
  la Fase 26 añadió 6 huevos de generación y el registro pasa a **246**. Es esperado,
  no una regresión. El resto (ids estables, v4 idéntico a Fase 24, biomas v5,
  ciudades, spawn) pasa.

`render_textures.js` y `render_map.js` sobre la Fase 26/27 generan PNG con **md5
idéntico** a los originales (los parches de Fase 27 son solo shader de cielo y rayos,
no tocan el generador):

- `f25_texturas.png` → md5 `0399ed04167c202f6dd47168771cbaa2`
- `f25_mapa_biomas.png` → md5 `05792d30e3d7e593d0cc2a4d3636324e`

## Verificación del shader del sol (WebGL)

`sky_check.html` compila y enlaza el shader del cielo extraído (`sky_F26.js`,
`sky_F27.js`) en un contexto WebGL real. Resultado esperado:

```
Fase 26: OK (compila y enlaza)
Fase 27: OK (compila y enlaza)
```

Sirve la carpeta y ábrelo en el navegador (por ejemplo `python3 -m http.server`).
