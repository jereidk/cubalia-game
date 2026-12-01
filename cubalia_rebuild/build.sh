#!/usr/bin/env bash
# Reconstruye Cubalia Fase 25 y Fase 26 a partir de tu Cubalia Fase 24.
#
# Uso:
#   ./build.sh /ruta/a/Cubalia_Fase_24.html
#
# La Fase 24 es el archivo de 400.170 bytes (el mismo que subiste como
# Cubalia_patched.html al inicio de la conversacion "Cubalia: aldeas,
# ciudades, biomas y mas"). Los parches verifican sus sustituciones con
# asserts: si el archivo base no es el correcto, fallan en vez de corromperlo.
set -euo pipefail

BASE="${1:?Uso: ./build.sh /ruta/a/Cubalia_Fase_24.html}"
DIR="$(cd "$(dirname "$0")" && pwd)"

SIZE=$(wc -c < "$BASE")
echo "Base: $BASE ($SIZE bytes)"
if [ "$SIZE" != "400170" ]; then
  echo "ADVERTENCIA: se esperaban 400170 bytes (Fase 24). Continuo igualmente."
fi

WORK="$(mktemp -d)"
trap 'echo "Resultados en: $WORK"' EXIT

cp "$BASE" "$WORK/Cubalia_Fase_24.html"
cp "$BASE" "$WORK/Cubalia_patched.html"

# f25/f26 usan la ruta absoluta /workspace/project; la reescribimos al temporal.
sed "s#/workspace/project/Cubalia_patched.html#$WORK/Cubalia_patched.html#" \
  "$DIR/f25_patch.py" > "$WORK/f25_patch.py"
sed "s#/workspace/project/Cubalia_patched.html#$WORK/Cubalia_patched.html#" \
  "$DIR/f26_patch.py" > "$WORK/f26_patch.py"

cd "$WORK"

# Fase 25
python3 f25_patch.py
python3 "$DIR/inline_edit_action50.py"
python3 "$DIR/inline_edit_action59.py"
cp Cubalia_patched.html Cubalia_Fase_25.html

echo "Fase 25 -> $(wc -c < Cubalia_Fase_25.html) bytes"
echo "md5 Fase 25: $(md5sum Cubalia_Fase_25.html | cut -d' ' -f1)"
echo "  esperado:   503630991c5311299bb20c81f0932c87 (405086 bytes)"

# Fase 26
python3 f26_patch.py
cp Cubalia_patched.html Cubalia_Fase_26.html

echo "Fase 26 -> $(wc -c < Cubalia_Fase_26.html) bytes (esperado 410165)"
ls -l Cubalia_Fase_24.html Cubalia_Fase_25.html Cubalia_Fase_26.html
