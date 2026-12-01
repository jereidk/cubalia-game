#!/usr/bin/env bash
# Ejecuta las pruebas principales sobre un archivo de Cubalia.
# Uso: ./tests/run_all.sh [juego.html] [referencia_f24.html]
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
GAME="${1:-$DIR/../Cubalia_Fase_27.html}"
REF="${2:-$DIR/../Cubalia_Fase_24.html}"
OUT="${3:-$DIR/../pruebas}"
mkdir -p "$OUT"

echo "== suite generador =="
node "$DIR/test_f25.js" "$GAME" "$REF"

echo "== texturas PNG =="
node "$DIR/render_textures.js" "$GAME" "$OUT/f25_texturas.png"

echo "== mapa de biomas PNG =="
node "$DIR/render_map.js" "$GAME" "$OUT/f25_mapa_biomas.png"

echo "== md5 =="
md5sum "$OUT/f25_texturas.png" "$OUT/f25_mapa_biomas.png" 2>/dev/null || true
echo "Listo. PNGs en: $OUT"
