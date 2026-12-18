# Prompts del Tótem 2 · generación con IA (OpenRouter · Nano Banana 3)

> Fuente de verdad para el sistema: **`prompts-t2.json`**. Este archivo es la misma información para leerla y revisarla.

## Cómo se arma cada llamada

1. El sistema elige el template (IMAGE 1) según experiencia, estilo, género, carrera o fondo.
2. Prepara la foto del tótem (IMAGE 2): recorte del sujeto o del grupo (brief, sección 6).
3. Toma el prompt de la experiencia y reemplaza las variables (`{N_PERSONAS}`, `{ANCHO_GRUPO}`, `{HEAD_CEILING_PCT}`, `{ORIENTATION}`).
4. Envía el mensaje en este orden: texto *IMAGE 1 — BASE TEMPLATE (locked layout):* → imagen 1 → texto *IMAGE 2 — SUBJECT PHOTO (identity source):* → imagen 2 → prompt completo.

Los prompts están en inglés a propósito: el modelo respeta mejor las reglas así. **Ningún prompt pide texto**: todo el texto lo pone el motor de texto después.

## Bloque base (va en todas las llamadas)

```text
You are editing a photograph for a university graduation photo booth. You receive exactly two images, in this order:

IMAGE 1 — BASE TEMPLATE (locked layout). It is the finished design of this photo product. Use it as the exact canvas for the result: same aspect ratio, framing, camera angle, lens, perspective, background, set, props, lighting direction, color grading, film grain, frames, borders, ornaments and logos, all in the same positions and sizes.

IMAGE 2 — SUBJECT PHOTO. A real photo taken seconds ago at the photo booth. It is the ONLY source for the identity and appearance of the people. Ignore its background, lighting, framing, camera angle and any objects or equipment in it.

GOAL: {GOAL}

CRITICAL RULES — all of them are mandatory:
1. IDENTITY. Every person in the result must be unmistakably the real person from IMAGE 2: same face shape, eyes, eyebrows, nose, mouth, teeth, ears, skin tone and skin texture, freckles, moles or marks, apparent age, hairstyle, hair color and length, facial hair, glasses, and body build and weight. Do not beautify, retouch, slim, age, de-age, or change ethnicity or gender presentation.
2. PEOPLE. {PEOPLE_RULE} Never add, invent, duplicate or remove people. No trace of the original model from IMAGE 1 may remain (no face, hair or body parts).
3. NO TEXT. Do not write, add, redraw, translate or alter any text, letters, numbers, captions, names, signatures, watermarks, signs, labels or logos. Every empty area of IMAGE 1 (plates, banners, margins, sky, floor, paper) must stay empty and clean: it is reserved for text that software adds later.
4. BACKGROUND LOCKED. Change only the person or people. Everything else must stay identical to IMAGE 1. Do not extend, crop, zoom, reframe, recolor, relight or restyle the scene. Do not move, redraw or cover the UANL logo or emblem.
5. NOTHING FROM IMAGE 2'S SURROUNDINGS. Do not bring the background, furniture, booth equipment, screens, text, or fragments of other people from IMAGE 2.
6. REALISM. Photorealistic result with natural skin, correct anatomy (two hands, five fingers on each, natural arms and legs), light and shadows on the person matching IMAGE 1, consistent color grading and grain, and clean edges with no halos or cut-out look.
7. OUTPUT. Return exactly one image with the same aspect ratio and composition as IMAGE 1. No borders, collages, split screens, extra panels or variations.

Before answering, check: the identity matches IMAGE 2; the number of people is {EXPECTED_COUNT}; no text was added; the background is unchanged. Output only the image.
```

`{GOAL}`, `{PEOPLE_RULE}` y `{EXPECTED_COUNT}` se llenan con los valores de cada experiencia:

## grad-card

- Templates: `templates/grad-card/grad-card-f.png · templates/grad-card/grad-card-m.png`
- Aspect ratio que se pide: `2:3` · canvas final: `[832, 1248]`
- EXPECTED_COUNT: 1

**GOAL**

```text
Replace the graduate model in IMAGE 1 with the person from IMAGE 2. Keep the model's exact pose, position, scale and head height: half-body studio portrait, body slightly angled, both hands resting on the closed leather book at the lower left. Dress the person in exactly the same outfit as the model in IMAGE 1 (black graduation gown with gold trim and gold hood over a dark suit, white shirt; tie only if the model wears one), fitted naturally to the person's real body. Keep the person's own hairstyle and their natural expression from IMAGE 2 (a natural smile is fine). The silver nameplate at the bottom and the gold frame stay exactly as in IMAGE 1, completely blank.
```

**PEOPLE_RULE**

```text
The result has exactly ONE person: the main person from IMAGE 2, placed exactly where the model is in IMAGE 1.
```

## grad-poster-revista

- Templates: `templates/grad-poster/revista-f.png · templates/grad-poster/revista-m.png`
- Aspect ratio que se pide: `3:4` · canvas final: `[896, 1200]`
- EXPECTED_COUNT: 1

**GOAL**

```text
Replace the model in IMAGE 1 with the person from IMAGE 2 for an editorial business-magazine cover. Same full-body standing pose, position, size and head height as the model: standing in front of the floor-to-ceiling window with the city and mountain view at sunset, facing the camera, arms relaxed. Dress the person in the same dark navy suit and white open-collar shirt as the model, fitted naturally to their real body. Keep the sky above the head clear (a masthead will be placed there) and keep the lower-left area clear (a headline will be placed there).
```

**PEOPLE_RULE**

```text
The result has exactly ONE person: the main person from IMAGE 2, placed exactly where the model is in IMAGE 1.
```

## grad-poster-moda

- Templates: `templates/grad-poster/moda-f.png · templates/grad-poster/moda-m.png`
- Aspect ratio que se pide: `4:5` · canvas final: `[895, 1120]`
- EXPECTED_COUNT: 1

**GOAL**

```text
Replace the model in IMAGE 1 with the person from IMAGE 2 for a fashion-editorial cover. Same full-body pose, stride, position, size and head height as the model: walking down the stone stairs of the historic building, the open black graduation gown flowing behind them over a black suit. Same outfit as the model, fitted naturally to their real body. Keep the upper area of the image clear (a masthead will be placed there).
```

**PEOPLE_RULE**

```text
The result has exactly ONE person: the main person from IMAGE 2, placed exactly where the model is in IMAGE 1.
```

## grad-poster-cine

- Templates: `templates/grad-poster/cine-f.png · templates/grad-poster/cine-m.png`
- Aspect ratio que se pide: `4:5` · canvas final: `[895, 1120]`
- EXPECTED_COUNT: 1

**GOAL**

```text
Replace the model in IMAGE 1 with the person from IMAGE 2 for a cinematic movie poster. Same full-body pose, position, size and head height as the model: walking toward the camera through the stone arcade, wearing the same black graduation gown and cap with gold tassel, with the same falling gold confetti. Same outfit as the model, fitted naturally to their real body. Keep the lower part of the image (below the knees) clear: the title and credits will be placed there.
```

**PEOPLE_RULE**

```text
The result has exactly ONE person: the main person from IMAGE 2, placed exactly where the model is in IMAGE 1.
```

## future-legacy

- Templates: `templates/future-legacy/{carrera}-f.png · templates/future-legacy/{carrera}-m.png`
- Aspect ratio que se pide: `4:5` · canvas final: `[895, 1120]`
- EXPECTED_COUNT: 1 person shown 5 times (plus the secondary people that already exist in IMAGE 1 medallions)

**GOAL**

```text
Replace the protagonist in all five photos of this commemorative career sheet with the person from IMAGE 2. Keep each scene exactly as in IMAGE 1: the central oval is a studio graduation portrait with black gown and cap with gold tassel; each medallion keeps its own scene, outfit (safety vest, lab coat, work clothes or suit, exactly as the model wears it), pose and framing. Only the inside of the central oval and of the four circles changes. The cream paper, gold rings, lines, ornaments, logo and all the blank areas for text stay identical to IMAGE 1.
```

**PEOPLE_RULE**

```text
The graduate is the person from IMAGE 2 and appears FIVE times: once in the central oval portrait and once in each of the four round medallions, always as the main person of that scene and in the same place, pose and size as the model in IMAGE 1. All five must be the same identity and the same age as in IMAGE 2 (do not age them). The secondary people in the medallions (colleagues, team, patients, audience) stay exactly as in IMAGE 1, must not take the subject's face, and no new people are added.
```

## memory-booth

- Templates: `templates/memory-booth/fondos/{fondo}-h.png · templates/memory-booth/fondos/{fondo}-v.png`
- Aspect ratio que se pide: `{'h': '3:2', 'v': '9:16'}` · canvas final: `{'h': [3000, 2000], 'v': [1440, 2560]}`
- EXPECTED_COUNT: {N_PERSONAS}

**GOAL**

```text
IMAGE 1 is an empty photo-studio set with no people. Create a professional {ORIENTATION} graduation group portrait by placing the people from IMAGE 2 into this exact set, as if they had been photographed there. Each person keeps their own clothing, accessories, graduation gown and cap if they wear them, and their real height differences. Keep their left-to-right order and who stands next to whom as in IMAGE 2. Arrange them standing close together (or seated if they are seated in IMAGE 2), facing the camera, relaxed and natural, eyes to the camera, centered horizontally. The group occupies about {ANCHO_GRUPO}% of the image width. Every head must stay below {HEAD_CEILING_PCT}% of the image height from the top, so the UANL emblem on the wall stays fully visible and is never covered. If IMAGE 2 shows full bodies, show them full-length standing on the floor with soft natural contact shadows; if it does not, frame the group from mid-thigh up with their bodies continuing past the bottom edge of the image (never invent legs or feet). No face in the bottom 15% of the image. Soft, even studio lighting matching IMAGE 1.
```

**PEOPLE_RULE**

```text
The result has exactly {N_PERSONAS} people: exactly the people visible in IMAGE 2, each one once. Include babies, children and people in wheelchairs or with mobility aids exactly as they appear. Do not add, invent, duplicate or remove anyone.
```

## Sufijos de reintento

Si el QA automático falla, se reintenta una sola vez agregando al final el sufijo del error detectado:

- **identity:** `IMPORTANT CORRECTION: the previous attempt did not preserve the identity of the person from IMAGE 2. The face must be the exact person from IMAGE 2 — copy their facial features faithfully.`
- **people_count:** `IMPORTANT CORRECTION: the previous attempt had the wrong number of people. The result must contain exactly {EXPECTED_COUNT}.`
- **text:** `IMPORTANT CORRECTION: the previous attempt added text or letters. The result must contain no new text at all.`
- **background:** `IMPORTANT CORRECTION: the previous attempt changed the background or framing. Everything except the people must be identical to IMAGE 1.`

## Escala del grupo en Memory Booth

- Horizontal: `ANCHO_GRUPO = min(85, 22 + 12 × N)` %
- Vertical: `ANCHO_GRUPO = min(92, 35 + 14 × N)` %
- `HEAD_CEILING_PCT` = `head_ceiling_y` del fondo en `layout/lock-zones.json` × 100 (escudo-h 22, escudo-v 15, estudio 10).
- Son valores iniciales: ajustarlos con las pruebas.
