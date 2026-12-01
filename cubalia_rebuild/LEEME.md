# Recuperación del proyecto Cubalia (conversación bee1d06e…)

## Qué contiene el zip de la trayectoria

`cubalia_trajectoria.zip` (3,8 MB) = **758 eventos + meta.json**. Son los eventos de
la conversación (acciones, observaciones, mensajes). **No incluye los archivos `.html`**:
esos vivían en el sandbox de la conversación, que ya no existe (`MISSING`) y no se
puede restaurar por API (la conversación está archivada).

## Qué sí se recuperó (este directorio)

Todas las operaciones que el agente aplicó al HTML, extraídas de los eventos:

| Archivo | Origen | Qué hace |
|---|---|---|
| `f25_patch.py` | `file_editor create` de `/tmp/f25_patch.py` | Fase 25: generador v5, 4 biomas nuevos, 5 bloques nuevos |
| `inline_edit_action50.py` | acción de terminal (script inline) | Ajuste del bloque de biomas v5 |
| `inline_edit_action59.py` | acción de terminal (script inline) | Segundo ajuste del bloque de biomas v5 |
| `f26_patch.py` | `file_editor create` de `/tmp/f26_patch.py` | Fase 26: 6 mobs nuevos (ciervo, camello, panda, jabalí, llama, perro salvaje) |

Los scripts usan `assert` sobre el número de coincidencias, así que **fallan en vez de
corromper** si el archivo base no es el correcto.

## Qué falta para regenerar Fase 25 y Fase 26

El **archivo base**, `Cubalia_Fase_24.html` (400.170 bytes). Es el mismo que subiste como
`Cubalia_patched.html` al inicio de la conversación; vino de la sesión externa (Claude) y
no está en la trayectoria ni en el sandbox.

### Cómo reconstruir (una vez tengas la Fase 24)

```bash
chmod +x build.sh
./build.sh /ruta/a/Cubalia_Fase_24.html
```

Salidas esperadas:

| Archivo | Bytes | md5 |
|---|---|---|
| Cubalia_Fase_24.html | 400170 | (es tu base) |
| Cubalia_Fase_25.html | 405086 | `503630991c5311299bb20c81f0932c87` |
| Cubalia_Fase_26.html | 410165 | — |

Si el md5 de la Fase 25 coincide, la reconstrucción es idéntica a la original.

## Orden exacto que siguió el agente (referencia)

1. `cp Cubalia_patched.html Cubalia_patched_f24_backup.html`
2. `python3 /tmp/f25_patch.py`
3. `python3 <inline_edit_action50>`
4. `python3 <inline_edit_action59>`
5. `cp Cubalia_patched.html Cubalia_Fase_25.html`  →  y el backup pasa a `Cubalia_Fase_24.html`
6. `cp Cubalia_patched.html Cubalia_Fase_25.html && python3 /tmp/f26_patch.py`
7. `cp Cubalia_patched.html Cubalia_Fase_26.html`

## Fase 27 (este repo)

`f27_patch.py` se aplica sobre `Cubalia_Fase_26.html` y escribe `Cubalia_Fase_27.html`.
Solo cambia el shader del cielo (halo del sol) y el rango de los rayos (god rays);
no toca el generador, así que texturas/mapa regeneran con md5 idéntico.

```bash
python3 cubalia_rebuild/f27_patch.py
```
