# 🎓 GRADBOOTH · EXPERIENCE (UANL · FIME) — TÓTEM 2 · GENERACIÓN CON IA

> **Actualización · CAMBIO 01 (19 dic 2026):** foto familiar con ventana de cámara horizontal y placa azul marino detrás del texto de Memory Booth. Ver `CAMBIO-01-FOTO-FAMILIAR-Y-PLACA-TEXTO.md`; manda sobre este brief en esos dos puntos.
## Dev Brief · Tótem fotográfico con generación de imagen por IA sobre templates (OpenRouter · Nano Banana 3)
### Versión 1.0 · 18 dic 2026

> **Qué es este tótem:** las **4 experiencias** (Grad Card, Grad Poster, Memory Booth y Future Legacy) generadas con IA. A la IA se le mandan **2 imágenes de referencia** y un prompt cerrado:
>
> - **Referencia 1 = el template final** (cómo debe quedar la pieza: fondo, encuadre, luz, vestuario, marco, logo). **Está bloqueada:** la IA no la puede cambiar.
> - **Referencia 2 = la foto que se tomó la persona en el tótem.** Es el **sujeto**: de ahí salen las caras, los cuerpos y la apariencia de quienes aparecen en el resultado.
>
> **La IA solo genera a las personas.** No genera texto, no cambia el fondo y no inventa a nadie. Nombres, carreras, generación y pies de foto los sigue pintando **nuestro motor de texto** encima, con `layout/text-zones.json`.
>
> **Solo carreras de ingeniería (FIME).** Este tótem comparte pantallas, fuentes, templates y textos con el Tótem 1 (face swap); lo que cambia es el motor y que aquí sí hay Memory Booth con pareja y familia.

---

## 📋 ÍNDICE

1. Visión general y diferencias con el Tótem 1
2. ⛔ Reglas CRÍTICAS de la generación
3. Estructura de la carpeta
4. Flujo de pantallas
5. Variables dinámicas
6. Pipeline de generación paso a paso
7. Llamada a OpenRouter (formato exacto)
8. Prompts
9. Candado de fondo (post-proceso)
10. Control de calidad automático (QA) y reintentos
11. Texto sobre el resultado
12. Memory Booth en detalle
13. Tiempos, errores y mensajes al usuario
14. Layout de pantallas
15. Entrega final — QR
16. Privacidad, costos y configuración
17. Plan de pruebas y criterios de aceptación
18. Pendientes

---

## 1. Visión general y diferencias con el Tótem 1

Tótem vertical táctil de 85" (1080×1920, cámara centrada arriba). La persona elige una experiencia, se toma la foto y descarga su pieza con un **código QR**. Sin detección de cuerpo, todo por toque. Sin impresión.

| Experiencia | Qué entrega | Personas | Referencia 1 (template) |
|---|---|---|---|
| **Grad Card** | Tarjeta coleccionable 2:3 | 1 | `templates/grad-card/grad-card-{genero}.png` |
| **Grad Poster** | Portada INGENIO (revista) / AURA (moda) / póster de cine | 1 | `templates/grad-poster/{estilo}-{genero}.png` |
| **Memory Booth** | Foto individual, de pareja o familiar en 3 formatos | 1 a 8 | `templates/memory-booth/fondos/{fondo}-h.png` y `-v.png` (sets vacíos, sin personas) |
| **Future Legacy** | Lámina con retrato + 4 medallones de su futuro en su ingeniería | 1 (aparece 5 veces) | `templates/future-legacy/{carrera}-{genero}.png` |

| | Tótem 1 (face swap) | **Tótem 2 (IA)** |
|---|---|---|
| Motor | inswapper: solo cambia la cara | **Nano Banana 3 vía OpenRouter:** regenera a la persona completa (cara, pelo, cuerpo, complexión) dentro del template |
| Qué se ve del usuario | Su cara sobre el cuerpo del modelo | **La persona real**: cara, pelo, complexión. En Card, Poster y Legacy con el vestuario del template; en Memory con su propia ropa |
| Memory Booth | No existe | **Sí:** individual, pareja y familia, con cualquier número y tipo de cuerpo |
| Internet | No necesita | **Necesita internet estable** |
| Tiempo por pieza | ~2–4 s | **~10–30 s** (más 1 reintento posible) |
| Costo por pieza | 0 | **Costo por imagen generada** en OpenRouter |

---

## 2. ⛔ Reglas CRÍTICAS de la generación

Estas reglas van **en todos los prompts** (sección 8) y además **se verifican por código** (secciones 9 y 10). Si una no se cumple, la pieza no se entrega.

| # | Regla | Cómo se garantiza |
|---|---|---|
| C1 | **Referencia 1 manda en todo menos en la persona.** Mismo encuadre, proporción, fondo, luz, color, marco, adornos y logo | Prompt + **candado de fondo** (sección 9) + QA de fondo |
| C2 | **Referencia 2 manda en la identidad.** Cara, rasgos, tono de piel, pelo, lentes, barba, edad aparente y complexión reales. Nada de embellecer, adelgazar, rejuvenecer ni cambiar etnia | Prompt + **QA de identidad** con embeddings de cara (sección 10) |
| C3 | **Cero texto generado.** La IA no escribe nombres, letras, números, letreros ni logos. Las zonas de texto del template quedan limpias | Prompt + candado de fondo + **QA de texto (OCR)** |
| C4 | **Solo las personas de la foto.** Ni una más ni una menos, nadie inventado, nadie duplicado. No queda rastro del modelo del template | Prompt con número exacto + **QA de conteo de caras** |
| C5 | **Nada del entorno de la foto.** Ni el fondo del tótem, ni otras personas que pasaban, ni objetos | Recorte del sujeto antes de enviar (sección 6) + prompt |
| C6 | **Logo UANL intacto:** el del template, nunca redibujado | Candado de fondo sobre el logo |
| C7 | **Realismo:** anatomía correcta, manos bien, luz coherente con el template | Prompt + revisión en pruebas |
| C8 | **Una sola imagen** del mismo formato que la referencia 1 | Prompt + post-proceso (sección 6, paso 7) |

---

## 3. Estructura de la carpeta

```
TOTEM_2_IA/
  GRADBOOTH_T2_IA_DEV_BRIEF.md       → este documento

  /prompts/
    prompts-t2.json                  → ⭐ prompts que usa el sistema (bloque base + uno por experiencia + sufijos de reintento)
    PROMPTS_T2.md                    → lo mismo en formato legible

  /screen/                           → 11 pantallas BASE (fondo + título + labels integrados)
    welcome · gender · experience (4 labels) · name · career · style · session · background · photo · loading · result
  /final-screens/                    → las 11 con overlays (referencia visual, NO se usan en el sistema)

  /elements/
    /buttons/  /titles/  /labels/    → botones @2x, títulos y labels sueltos
    /tiles/                          → tiles de carrera/generación, género, previews del mosaico (4 experiencias, -f/-m), marco de seleccionado
    /options/                        → carruseles: style-revista|moda|cine · session-individual|pareja|familia · background-escudo|estudio|campus (-f/-m)
    logo-gradbooth.png, logo-uanl-blanco.png, ad-loading-screen.png, loading-bar-*, qr-card.png, camera-mask.png

  /fonts/                            → fuentes + /licencias/ (SIL OFL)

  /templates/                        → ⭐ REFERENCIA 1 de cada llamada. Bases limpias, sin texto, al tamaño exacto del canvas
    /grad-card/grad-card-f|m.png                 → 832×1248 (2:3)
    /grad-poster/revista-f|m.png                 → 896×1200 (3:4)
    /grad-poster/moda-f|m.png, cine-f|m.png      → 895×1120 (4:5)
    /future-legacy/{carrera}-f|m.png             → 895×1120 (4:5) · 9 ingenierías × 2 = 18
    /memory-booth/fondos/escudo-h.png            → 3000×2000 (3:2) · set vacío con emblema UANL
    /memory-booth/fondos/escudo-v.png            → 1440×2560 (9:16)
    /memory-booth/fondos/estudio-h.png           → 3000×2000 (3:2) · fondo de estudio gris-azul
    /memory-booth/_referencia-look/              → cómo se ve un Memory Booth terminado (NO se envía a la IA)

  /layout/
    layout-gradbooth.json            → coordenadas de pantallas
    text-zones.json                  → zonas de texto de cada pieza (incluye memory-booth-h, -sq y -v)
    lock-zones.json                  → ⭐ candado de fondo: zonas que se restauran del template después de generar (sección 9)
    /referencia-mockups/             → piezas montadas con texto (referencia del resultado esperado)

  /data/carreras-fime.json           → 9 ingenierías, hitos de Legacy (m/f), revista INGENIO, generaciones
  /generation/references/            → logo y escudo UANL oficiales
  /video-referencia/                 → recorrido simulado de cada experiencia
```

---

## 4. Flujo de pantallas

Todas: **Bienvenida → Género → Experiencia → … → Foto → Carga → Resultado → (HOME) Bienvenida**.

| Experiencia | Pantallas intermedias |
|---|---|
| **Grad Card** | Nombre → Carrera |
| **Grad Poster** | Estilo → Nombre → Carrera |
| **Memory Booth** | Sesión → Fondo → Nombre → Carrera |
| **Future Legacy** | Nombre → Carrera |

- Memory Booth sí pide **Nombre y Carrera**: el pie de foto usa el apellido y el año ("Generación 2026 · Familia Treviño"), y la carrera se guarda para el Yearbook.
- **Fondo CAMPUS:** se oculta del carrusel mientras no existan `campus-h.png` y `campus-v.png` (flag `memory.fondos_activos` en el config). Hoy quedan **Escudo y Estudio**.
- Variantes por género (`-f`/`-m`) en previews y templates, igual que en el Tótem 1. En Memory Booth el género no cambia el resultado.

| # | Pantalla | Base | Input |
|---|---|---|---|
| 1 | Bienvenida | `welcome-screen.png` | INICIAR |
| 2 | Género | `gender-screen.png` | Graduada / Graduado |
| 3 | Experiencia | `experience-screen.png` | 1 de 4 |
| 4 | Estilo *(Poster)* | `style-screen.png` | Revista / Moda / Cine |
| 5 | Sesión *(Memory)* | `session-screen.png` | Individual / Pareja / Familia |
| 6 | Fondo *(Memory)* | `background-screen.png` | Escudo / Estudio (Campus cuando exista) |
| 7 | Nombre | `name-screen.png` | Nombre + apellido |
| 8 | Carrera | `career-screen.png` | 1 de 9 + generación |
| 9 | Foto | `photo-screen.png` | 3-2-1 + flash |
| 10 | Carga | `loading-screen.png` | — |
| 11 | Resultado | `result-screen.png` | HOME |

---

## 5. Variables dinámicas

| Variable | Valores | Uso |
|---|---|---|
| `genero` | `f` \| `m` | Elige template `-f`/`-m` (Card, Poster, Legacy) y títulos de hitos |
| `experiencia` | `card` \| `poster` \| `memory` \| `legacy` | Flujo, prompt y template |
| `estilo` | `revista` \| `moda` \| `cine` | Template y prompt de Poster |
| `sesion` | `individual` \| `pareja` \| `familia` | Cuántas personas se toman de la foto (sección 12) y texto del pie |
| `fondo` | `escudo` \| `estudio` (\| `campus`) | Template de Memory Booth |
| `nombre`, `apellido` | texto (máx. 22 c/u) | Motor de texto. Acentos y Ñ |
| `carrera` | 9 llaves de `data/carreras-fime.json` | Template de Legacy, textos, hitos |
| `anio` | `2025` \| `2026` \| `2027` | Textos |
| `foto_usuario` | imagen | **Referencia 2** + registro para Yearbook |
| `n_personas` | entero | Calculado por detección de caras (sección 6) |

Constantes: `{titulo}` = **Ing.** · `{revista}` = **INGENIO** (propuesta) · titular "La generación que va / a diseñar el futuro".

---

## 6. Pipeline de generación paso a paso

```
Foto → detectar caras → preparar REF 2 → elegir REF 1 → armar prompt → OpenRouter
     → normalizar salida → candado de fondo → QA → (reintento) → texto → export → QR
```

**1. Captura.** Foto completa de la cámara a máxima resolución. Se guarda el original para el Yearbook.

**2. Detección de caras** (insightface `buffalo_l` o equivalente) sobre la foto completa.
- Descartar caras con ancho < 35 % de la cara más grande (gente de fondo que pasaba).
- 0 caras → mensaje "No te vimos bien, intenta de nuevo" y regresa a Foto. No se llama a la IA.
- Se guarda el **embedding** de cada cara elegida: lo usa el QA de identidad (sección 10).

**3. Preparar la Referencia 2 (foto del sujeto).**

| Experiencia | Qué se manda como REF 2 |
|---|---|
| Card · Poster · Legacy | **Solo la persona principal** = la cara más grande. Recorte vertical: ancho = 4 × ancho de la cara, centrado en la cara; arriba = borde superior de la cara − 0.8 × alto de la cara; abajo = borde inferior de la foto. Si dentro del recorte quedan otras caras, **taparlas con un rectángulo gris neutro #808080** antes de enviar |
| Memory · individual | Igual que arriba (1 persona) |
| Memory · pareja | Las **2 caras más grandes**. Recorte = caja que une a las 2 personas + 15 % de margen. Tapar cualquier otra cara |
| Memory · familia | **Todas** las caras válidas (máx. 8). Recorte = caja que une a todas + 15 % de margen |

- `n_personas` = número de caras que quedaron (1, 2 o 1–8).
- Redimensionar para que el lado largo mida **1536 px**. JPG calidad 90. Corregir orientación EXIF.
- **No** aplicar filtros, beauty ni compresión extra: la IA necesita la cara real.

**4. Elegir la Referencia 1** (ruta en `prompts-t2.json → experiencias → templates`). Se manda el PNG tal cual, sin texto.
- Memory Booth: se hacen **2 llamadas en paralelo**, una con `{fondo}-h.png` (3:2) y otra con `{fondo}-v.png` (9:16). La cuadrada se recorta de la horizontal (sección 12).

**5. Armar el prompt:** `prompts-t2.json → experiencias → {experiencia} → prompt`, reemplazando `{N_PERSONAS}`, `{ANCHO_GRUPO}`, `{HEAD_CEILING_PCT}` y `{ORIENTATION}` (solo Memory).

**6. Llamar a OpenRouter** (sección 7). Timeout por llamada: **60 s**.

**7. Normalizar la salida.**
- Decodificar la imagen (data URL base64).
- Si su proporción difiere de la del template en más de 1 %, recortar al centro a la proporción exacta.
- Redimensionar al **canvas del template × 2** (por ejemplo, Card 1664×2496) con Lanczos. A ese mismo tamaño se escalan el template, las zonas del candado y las de texto (todas son coordenadas normalizadas).

**8. Candado de fondo** (sección 9).

**9. QA automático** (sección 10). Si falla: 1 reintento con el sufijo de corrección. Si vuelve a fallar: plan B (sección 13).

**10. Texto** con el motor de texto y `text-zones.json` (sección 11).

**11. Export** JPG calidad 92 → storage → URL → QR.

**12. Registro:** foto original, REF 2 enviada, salida cruda de la IA, resultado final, prompt usado, modelo, tiempos, resultado del QA y número de intento. Sirve para ajustar prompts y umbrales.

---

## 7. Llamada a OpenRouter (formato exacto)

Endpoint compatible con OpenAI Chat Completions. Las imágenes van como data URL en base64. **El orden importa**: cada imagen va precedida de su etiqueta y el prompt completo va al final.

```http
POST https://openrouter.ai/api/v1/chat/completions
Authorization: Bearer $OPENROUTER_API_KEY
Content-Type: application/json
```

```json
{
  "model": "$OPENROUTER_IMAGE_MODEL",
  "modalities": ["image", "text"],
  "messages": [
    {
      "role": "user",
      "content": [
        { "type": "text", "text": "IMAGE 1 — BASE TEMPLATE (locked layout):" },
        { "type": "image_url", "image_url": { "url": "data:image/png;base64,<TEMPLATE>" } },
        { "type": "text", "text": "IMAGE 2 — SUBJECT PHOTO (identity source):" },
        { "type": "image_url", "image_url": { "url": "data:image/jpeg;base64,<FOTO_TOTEM>" } },
        { "type": "text", "text": "<PROMPT COMPLETO DE prompts-t2.json>" }
      ]
    }
  ],
  "image_config": { "aspect_ratio": "2:3" }
}
```

- **Respuesta:** la imagen llega en `choices[0].message.images[0].image_url.url` como `data:image/png;base64,…`. Si no trae imagen (solo texto o rechazo), se trata como error y se reintenta.
- **`aspect_ratio` por experiencia:** Card `2:3` · Revista `3:4` · Moda, Cine y Legacy `4:5` · Memory `3:2` (h) y `9:16` (v). Viene en `prompts-t2.json`.
- **Modelo:** `OPENROUTER_IMAGE_MODEL` va en el `.env`, nunca escrito en el código. ⚠️ Copiar el ID exacto de **Nano Banana 3** del catálogo de OpenRouter (openrouter.ai/models). Hoy usan Nano Banana 2: dejar los dos IDs en config para poder cambiar sin redeploy y comparar.
- ⚠️ **Verificar contra la documentación actual de OpenRouter** el nombre de `modalities`, `image_config` y la ruta de la imagen en la respuesta para el modelo elegido. Si `image_config` no se soporta, quitarlo: la proporción ya la marca la Referencia 1 y el paso 7 la corrige.
- `OPENROUTER_API_KEY` solo en el servidor del tótem, en `.env`. Nunca en el front ni en el repo.
- Recomendado: enviar `HTTP-Referer` y `X-Title` (identifican la app en el panel de OpenRouter).

---

## 8. Prompts

**Archivo de verdad: `prompts/prompts-t2.json`.** El sistema no debe tener prompts escritos en el código: los lee de ahí para poder ajustarlos sin tocar código.

Estructura de cada prompt = **bloque base** (igual para todas) + **GOAL** y **PEOPLE_RULE** de la experiencia.

El bloque base le dice a la IA:
1. Qué es cada imagen: IMAGE 1 = template bloqueado, IMAGE 2 = única fuente de identidad.
2. Las 7 reglas críticas: identidad, número de personas, **cero texto**, fondo bloqueado, nada del entorno de la foto, realismo y una sola imagen.
3. Una verificación final antes de responder.

Cada experiencia agrega:

| Experiencia | GOAL (resumen) | PEOPLE_RULE |
|---|---|---|
| Grad Card | Reemplaza al modelo con la misma pose (manos sobre el libro) y el mismo vestuario (toga negra con vivos dorados sobre traje). La placa plateada queda en blanco | Exactamente 1 persona |
| Revista (INGENIO) | Misma pose de pie frente al ventanal, traje navy. Cielo arriba libre (cabecera) y abajo a la izquierda libre (titular) | Exactamente 1 |
| Moda (AURA) | Bajando la escalera de piedra, toga abierta al viento sobre traje negro. Arriba libre (cabecera) | Exactamente 1 |
| Cine | Caminando hacia cámara bajo los arcos, toga y birrete, confeti. Abajo libre (título) | Exactamente 1 |
| Future Legacy | El sujeto en las 5 fotos (óvalo + 4 medallones), misma edad, cada escena con su vestuario. Los colegas de los medallones no cambian | 1 persona × 5 apariciones |
| Memory Booth | Mete a las personas de la foto al set vacío, con su ropa, su orden y sus estaturas. Escala según `n_personas`. Cabezas debajo del emblema UANL. Si la foto no trae pies, cortar a medio muslo sin inventar piernas | Exactamente `n_personas` (incluye bebés y sillas de ruedas) |

**Los prompts están en inglés a propósito** (el modelo respeta mejor las reglas). Nada de lo que ve el usuario sale de la IA.

---

## 9. Candado de fondo (post-proceso)

Aunque el prompt lo prohíbe, los modelos de imagen a veces mueven tantito el fondo, ensucian una zona de texto o redibujan el logo. El **candado** lo corrige por código: después de generar, **se vuelven a pegar los píxeles originales del template** en las zonas que nunca deben cambiar.

Config: **`layout/lock-zones.json`** (coordenadas normalizadas, igual que `text-zones.json`).

| Pieza | Modo | Qué se restaura del template |
|---|---|---|
| Grad Card | `lock` | Marco dorado completo + **placa plateada** (donde va el nombre) + logo UANL |
| Revista · Moda · Cine | `lock` | Logo UANL |
| Future Legacy | `keep` | **Todo excepto el óvalo central y los 4 medallones.** Papel, aros dorados, logo y todas las zonas de texto quedan idénticos al template |
| Memory Booth | ninguno | Las personas pueden tapar cualquier parte. Lo controla el QA (cabezas debajo de `head_ceiling_y`) |

Cómo aplicarlo:
1. Escalar template y salida al mismo tamaño (canvas × 2).
2. Construir la máscara: 1 en las zonas bloqueadas (`lock_rects`) o fuera de las zonas libres (`keep_ellipses`).
3. Difuminar el borde de la máscara (gaussiano, `feather_px` × 2 a tamaño ×2).
4. `resultado = template × máscara + salida_IA × (1 − máscara)`.

⚠️ Las coordenadas de `lock-zones.json` se midieron a ojo sobre una cuadrícula. Verificarlas una vez dibujándolas sobre cada template y ajustarlas si hace falta. En Legacy, dejar 2–3 % de margen dentro del aro dorado.

---

## 10. Control de calidad automático (QA) y reintentos

Después del candado y **antes** del texto. Cada chequeo da pasa o falla.

| Chequeo | Cómo | Umbral inicial (calibrar en pruebas) |
|---|---|---|
| **Q1 · Conteo de personas** | Detectar caras en la salida | Card/Poster: 1 · Legacy: ≥ 5 (protagonista + colegas que ya traía el template) · Memory: = `n_personas` |
| **Q2 · Identidad** | Similitud coseno entre el embedding de la cara de REF 2 y la(s) cara(s) del resultado (ArcFace / insightface) | ≥ 0.40 en Card y Poster · ≥ 0.40 en el óvalo de Legacy y ≥ 0.30 en cada medallón · en Memory, cada cara de la foto debe tener su pareja en el resultado con ≥ 0.35 |
| **Q3 · Sin texto nuevo** | OCR (PaddleOCR o Tesseract) sobre la salida, **fuera** de las zonas del candado | 0 palabras de 2 letras o más con confianza ≥ 0.6. El logo ya está cubierto por el candado |
| **Q4 · Fondo** | Diferencia media (SSIM o similar) entre salida y template **fuera de la persona** (máscara de segmentación de la salida). No aplica a Memory | SSIM ≥ 0.80 |
| **Q5 · Zonas de texto limpias** | Varianza de cada zona de `text-zones.json` en la salida contra el template | Diferencia ≤ 15 % |
| **Q6 · Memory: emblema** | Ninguna caja de cara arriba de `head_ceiling_y` | Escudo-h 0.22 · Escudo-v 0.15 |

**Reintento:** si falla cualquier chequeo, **1 reintento** con el mismo prompt más el sufijo de `prompts-t2.json → retry_suffix` del primer chequeo que falló (`identity`, `people_count`, `text`, `background`).

**Si falla el reintento:** plan B (sección 13). Nunca se entrega una pieza que falló Q1, Q2 o Q3.

Registrar en cada sesión los valores de Q1–Q6: con 2 o 3 días de pruebas se ajustan los umbrales.

---

## 11. Texto sobre el resultado

Igual que el Tótem 1: **la IA nunca escribe texto.** El motor pinta sobre la imagen ya con candado, con `layout/text-zones.json`: coordenadas 0–1, tamaño como fracción del alto, *shrink-to-fit*, fuentes del bloque `fonts`.

| Pieza | Texto |
|---|---|
| Grad Card | "Ing. {nombre} {apellido}" · "{carrera}" · "Generación {anio}" sobre la placa plateada |
| Revista | **INGENIO** (detrás de la cabeza si se cruza) · titular en 2 líneas · firma |
| Moda | **AURA** (detrás de la cabeza si se cruza) · firma |
| Cine | NOMBRE en Cinzel con degradado · "Su historia apenas comienza" · créditos |
| Future Legacy | nombre · "{carrera} · Generación {anio}" · 4 hitos por género · "Tu historia apenas comienza" |
| Memory Booth | "Generación {anio} · {pie_sesion}" sobre degradado oscuro inferior (h, sq y v) |

**Cabecera detrás de la cabeza (Revista y Moda):** como aquí la persona la genera la IA y no es fija, no sirve una máscara precalculada. Se segmenta a la persona **en la salida** (BiRefNet o rembg; BiRefNet ya se probó en este proyecto y en CPU tarda 30–46 s, así que **requiere GPU**) y se ordena: imagen → cabecera → persona recortada → demás textos.

`{pie_sesion}`: individual y pareja = "{nombre} {apellido}" · familia = "Familia {apellido}".

---

## 12. Memory Booth en detalle

Es la razón de ser de este tótem: con IA sí se puede meter a una familia real, con sus cuerpos reales, a un set de foto profesional.

- **Referencia 1:** el set vacío del fondo elegido (`escudo` o `estudio`), en horizontal y en vertical. No lleva personas: así la IA no tiene modelos que copiar y solo coloca a la familia real.
- **Referencia 2:** la foto recortada al grupo (sección 6, paso 3).
- **Personas por sesión:** individual = 1 · pareja = 2 · familia = todas las caras válidas, máximo 8. Si en "familia" hay más de 8, se toman las 8 más grandes.
- **Escala:** `ANCHO_GRUPO` horizontal = min(85, 22 + 12 × N) % · vertical = min(92, 35 + 14 × N) %.
- **Cabezas debajo del emblema:** `HEAD_CEILING_PCT` = `head_ceiling_y` del fondo (`lock-zones.json`).
- **Ropa:** cada quien con su ropa real. Si el graduado trae toga y birrete, se respetan; si no, no se le pone.
- **Encuadre:** si la foto no trae los pies, el prompt pide cortar a medio muslo, sin inventar piernas.

**Formatos que se entregan:**

| Formato | Cómo se obtiene | Export |
|---|---|---|
| Horizontal 3:2 | Llamada con `{fondo}-h.png` | 2400×1600 JPG 92 |
| Cuadrada 1:1 | Recorte central de la horizontal, **antes** de pintar el texto (luego texto con la zona `memory-booth-sq`) | 1600×1600 JPG 92 |
| Vertical 9:16 | Llamada **en paralelo** con `{fondo}-v.png` | 1080×1920 JPG 92 |

- La pantalla de resultado muestra la horizontal. El QR abre una página con las 3 descargas.
- Si la vertical falla el QA dos veces pero la horizontal pasó, se entregan h + sq y la página no muestra la vertical.
- ⚠️ **Falta `estudio-v.png`.** Mientras no exista, con fondo Estudio solo se generan h + sq.
- **Campus:** oculto hasta tener fotos reales del campus y producir `campus-h/v.png`.

---

## 13. Tiempos, errores y mensajes al usuario

**Tiempos:**
- Carga mínima: 6–8 s (anuncio). Tiempo típico: 10–30 s. Máximo antes del plan B: **60 s por intento, 2 intentos**.
- La barra avanza rápido hasta 70 %, luego lento hasta 95 %, y llega a 100 % solo cuando el resultado está listo.

**Errores:**

| Caso | Qué hace el sistema | Mensaje en pantalla |
|---|---|---|
| 0 caras en la foto | Regresa a Foto sin llamar a la IA | "No te vimos bien, intenta de nuevo" |
| Error de red, timeout o respuesta sin imagen | 1 reintento automático | (sigue cargando) |
| QA falla 2 veces o la API falla 2 veces | **Plan B** | "Tuvimos un problema con tu foto. ¿La tomamos de nuevo?" → regresa a Foto con los datos ya capturados |
| Sin internet al iniciar | Banner discreto al operador. Si el Tótem 1 corre en el mismo equipo, ofrecer Card, Poster y Legacy por face swap | — |

**Plan B recomendado:** como los templates, textos y pantallas son los mismos del Tótem 1, Card, Poster y Legacy pueden caer al **motor de face swap** sin que el usuario repita nada. Memory Booth no tiene respaldo: se pide repetir la foto.

---

## 14. Layout de pantallas

Mismo lienzo y reglas que el Tótem 1 (1080×1920, botones por su centro, botón único 446×122). Config completo en `layout/layout-gradbooth.json`.

- **Experiencia (mosaico 2×2):** Grad Card (82, 340) · Grad Poster (550, 340) · Memory Booth (82, 990) · Future Legacy (550, 990), tiles de 448×540. Labels integrados en y 920 y 1570. SIGUIENTE en 540, 1720.
- **Carrusel** (Estilo, Sesión, Fondo): opción activa 206, 546 (667×827) · asomada 903, 740 escala 0.53 · label en 540, 1430 · SIGUIENTE en 540, 1560.
- **Carrera:** 9 tiles 290×160 (x 82/395/708, y 430/614/798) + 3 de generación en y 1110 · SIGUIENTE en 540, 1470. PNG del tile en (x − 30, y − 30) a su tamaño natural 350×220.
- **Foto:** feed 215, 337 (650×1203) con `camera-mask.png` · cuenta en Oswald 455 px · TOMAR FOTO en 540, 1435.
- **Resultado:** imagen en 90, 330 (900×1070, contain, borde marfil 6 px) · QR en 152, 1462 (216×216) · HOME en 712, 1650.
- **Foto en Memory Booth:** mostrar sobre el feed el texto "Que todos quepan en el recuadro" (Montserrat Bold 32 px, marfil, arriba de la ventana). Recomendado para familias grandes.

---

## 15. Entrega final — QR

- Imagen final → storage público → URL → QR. Sin WhatsApp ni correo.
- Card, Poster y Legacy: un archivo (canvas × 2, JPG 92). Memory: página con 3 descargas.
- ⚠️ Pendiente: vida del link y página intermedia vs. descarga directa.

---

## 16. Privacidad, costos y configuración

- **Privacidad:** las fotos de los asistentes **salen del tótem** hacia OpenRouter y de ahí al proveedor del modelo. El **aviso de privacidad** del evento debe decirlo. En la cuenta de OpenRouter, activar las opciones de privacidad disponibles (no permitir uso para entrenamiento, preferir proveedores sin retención). Borrar de nuestro storage las fotos originales cuando se cierre el Yearbook.
- **Costos:** cada pieza = 1 llamada (2 en Memory, más reintentos). Revisar el precio por imagen del modelo en OpenRouter y poner un **límite de gasto** en la cuenta. Registrar llamadas por sesión.
- **Configuración** (`.env` o config del tótem):

```
OPENROUTER_API_KEY=...                  (solo servidor)
OPENROUTER_IMAGE_MODEL=<ID Nano Banana 3>
OPENROUTER_IMAGE_MODEL_FALLBACK=<ID Nano Banana 2>
IA_TIMEOUT_S=60
IA_MAX_INTENTOS=2
MEMORY_VERTICAL_POR_IA=true
MEMORY_FONDOS_ACTIVOS=escudo,estudio
PLAN_B_FACESWAP=true
```

---

## 17. Plan de pruebas y criterios de aceptación

**Set de pruebas mínimo** (fotos reales tomadas con la cámara del tótem, con su luz):
- 10 personas solas: mujer y hombre, distintos tonos de piel, lentes, barba, pelo largo, pelo rizado, hiyab o gorra, complexión delgada y robusta.
- 4 parejas (incluida una con mucha diferencia de estatura).
- 6 familias: 3, 4, 6 y 8 personas; una con bebé en brazos, una con persona mayor, una con silla de ruedas.
- 2 fotos con gente pasando al fondo.

Correr las 4 experiencias (y los 3 estilos de Poster) en graduada y graduado, y 3 carreras distintas en Legacy.

**Criterios de aceptación:**
- [ ] **Identidad:** en una revisión a ciegas, la persona se reconoce a sí misma en ≥ 95 % de los resultados.
- [ ] **Cero texto** generado por la IA en el 100 % de las entregas.
- [ ] **Cero personas inventadas o faltantes** en el 100 % de las entregas (en Memory, mismo número que en la foto).
- [ ] Fondo, marco y logo idénticos al template (el candado se nota cero en las uniones).
- [ ] Zonas de texto limpias: el texto del motor se lee perfecto en todas las piezas.
- [ ] Gente del fondo de la foto nunca aparece en el resultado.
- [ ] Tiempo total desde el flash hasta el resultado ≤ 35 s en el 90 % de los casos.
- [ ] Plan B probado: con la red desconectada el tótem no se congela.

---

## 18. Pendientes

- [ ] **ID exacto de Nano Banana 3** en OpenRouter y verificación de parámetros (sección 7).
- [ ] Calibrar umbrales del QA (sección 10) y escala de Memory con el set de pruebas.
- [ ] Verificar las coordenadas de `lock-zones.json` sobre cada template.
- [ ] **`estudio-v.png`** (fondo de estudio vertical).
- [ ] Fotos reales del campus → `campus-h.png` y `campus-v.png`.
- [ ] Confirmar **INGENIO** como revista de ingeniería.
- [ ] Aviso de privacidad que mencione el procesamiento con IA de un tercero.
- [ ] Licencia completa de **Dasport**.
- [ ] Vida del QR, timeout de inactividad, generaciones con la UANL.
