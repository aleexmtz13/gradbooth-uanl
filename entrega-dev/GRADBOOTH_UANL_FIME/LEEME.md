# GRADBOOTH · EXPERIENCE — UANL · FIME (solo ingenierías)

Dos tótems, cada uno en su carpeta con **todo** lo que necesita (pantallas, elementos, fuentes, templates, layout, datos y su dev brief). No comparten archivos para que no se revuelvan: si cambian algo en uno, cámbienlo en el otro si aplica.

| Carpeta | Tótem | Experiencias | Motor | Brief |
|---|---|---|---|---|
| `TOTEM_1_FACESWAP/` | Tótem 1 | Grad Card · Grad Poster · Future Legacy | **Face swap** (inswapper) sobre templates. Sin IA generativa en vivo. Sin internet | `GRADBOOTH_T1_FACESWAP_DEV_BRIEF.md` |
| `TOTEM_2_IA/` | Tótem 2 | Grad Card · Grad Poster · **Memory Booth** · Future Legacy | **Generación con IA** vía OpenRouter (Nano Banana 3). Referencia 1 = template, Referencia 2 = foto del tótem. La IA solo genera a las personas | `GRADBOOTH_T2_IA_DEV_BRIEF.md` + `prompts/` |

En los dos:
- **Solo las 9 ingenierías de FIME** (`data/carreras-fime.json`). Nada de otras carreras.
- El **texto** (nombre, carrera, generación, hitos, pies de foto) lo pinta el sistema con `layout/text-zones.json`. **La IA nunca escribe texto.**
- Templates limpios ya al tamaño exacto de su canvas.

Esta carpeta reemplaza a `GRADBOOTH_UANL` (versión anterior con todas las carreras y un solo tótem).
