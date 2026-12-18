# Prompts de producción (tótem)

> ⚠️ **El sistema NO usa estos prompts en vivo.** El motor del tótem es **face swap (inswapper) sobre los templates de `/templates/`** + texto por coordenadas (brief, sección 5). Estos prompts solo sirven para **producir templates nuevos antes del evento** (otra carrera, otro estilo, otro modelo). En ese caso, en lugar de la foto del graduado se usa la foto del modelo.

Prompts maestros para Gemini con la foto del graduado tomada en el tótem como referencia. La IA genera solo la imagen; el template pinta nombre, carrera, generación y logos.

- Idioma del prompt: inglés. Los textos visibles van en español desde el template.
- Referencia 1: foto del graduado. Referencia 2: escudo de la institución (solo como guía de color o para fondos).
- Variables: `{OUTFIT}`, `{SCENE}`, `{COLOR_1}`, `{COLOR_2}`, `{YEARS}`.

## Bloques comunes

`{IDENTITY}`:
```
Use the person in the attached photo as the only subject. Preserve their exact facial features, face shape, skin tone, hair, apparent age, glasses and facial hair. Do not beautify, slim, or change their ethnicity. The person must be immediately recognizable to their own family.
```

`{FINISH}`:
```
Photorealistic, natural skin texture, correct hands and fingers, professional color grading. Absolutely no text, letters, numbers, logos, seals, badges or watermarks anywhere in the image.
```

## Grad Card (vertical 2:3)

```
{IDENTITY}

Create the hero image for a premium collectible graduation card, vertical 2:3. Waist-up portrait of the subject wearing {OUTFIT}, standing in a confident three-quarter pose with a proud, natural smile, looking at the camera. Background: {SCENE}, softly blurred, in {COLOR_1} and {COLOR_2}, with subtle metallic foil light streaks behind the subject. Dramatic studio rim light, sharp focus on the face. Keep the top 12% and bottom 25% of the frame clean and uncluttered for card graphics.

{FINISH}
```

| Carrera | `{OUTFIT}` | `{SCENE}` |
| --- | --- | --- |
| Default | black graduation gown and cap with a gold tassel | an abstract university hall with tall arched windows |
| Derecho | tailored dark suit under an open black graduation gown | a classic law library with leather-bound books and marble columns |
| Ingeniería Industrial | smart navy blazer over an open graduation gown | a modern manufacturing plant with robotic arms and clean geometric light |
| Medicina | white doctor's coat over formal clothes | a bright modern hospital corridor |
| Arquitectura | black turtleneck under an open graduation gown | a concrete and glass atrium with strong geometric shadows |
| Psicología | elegant soft-toned formal outfit under an open graduation gown | a calm, warm, sunlit consulting room with plants |

### Variante MBA (credencial ejecutiva)

```
{IDENTITY}

Create a professional executive headshot for a corporate-style credential, vertical 2:3. Chest-up portrait of the subject wearing an impeccably tailored dark business suit, calm and confident expression, looking directly at the camera. Background: a soft out-of-focus high-rise office with a city skyline at dusk, in {COLOR_1} and neutral grays. Soft window light with a gentle rim light, shallow depth of field. Keep the bottom 30% of the frame clean for credential graphics.

{FINISH}
```

## Grad Poster (vertical 3:4)

### Estilos seleccionables

GP-1 · Revista de negocios
```
{IDENTITY}

Create a business magazine cover photograph, vertical 3:4. Three-quarter portrait of the subject wearing a sharp modern suit, arms crossed, confident direct gaze. Seamless deep charcoal studio backdrop, crisp key light with a soft edge light, shot on medium format. Keep the top 22% of the frame clean for a masthead and the lower 20% dark for headlines.

{FINISH}
```

GP-2 · Editorial de moda
```
{IDENTITY}

Create a high-fashion editorial photograph, vertical 3:4. Full-body or three-quarter pose of the subject wearing an elegant contemporary formal outfit with a graduation gown draped over one shoulder like a cape, in motion. Monumental university staircase at golden hour, long warm shadows, refined film-like color. Keep the top 20% of the frame calm for typography.

{FINISH}
```

GP-3 · Poster cinematográfico
```
{IDENTITY}

Create a cinematic movie poster image, vertical 3:4. Low-angle heroic shot of the subject in graduation gown and cap, walking toward the camera out of a grand university entrance. Golden backlight, drifting haze, confetti suspended in the air, anamorphic lens look, teal and amber grade. Keep the bottom 25% of the frame dark for the title block.

{FINISH}
```

### Por carrera

| Carrera | Cabecera ficticia | Titular del template |
| --- | --- | --- |
| Derecho | LEX | Los 30 abogados más prometedores de México |
| Medicina | VITAL | La nueva generación de la medicina |
| Arquitectura | ESPACIO | {NOMBRE}: la obra apenas comienza |
| Negocios | CAPITAL | La generación que va a cambiar los negocios |

GP-D · Derecho
```
{IDENTITY}

Create a prestigious legal magazine cover photograph, vertical 3:4. Three-quarter portrait of the subject wearing a dark tailored suit, holding a closed leather folder, serious and self-assured. Courthouse interior with marble columns and warm side light, shallow depth of field. Keep the top 22% clean for a masthead and the lower 20% dark for headlines.

{FINISH}
```

GP-M · Medicina
```
{IDENTITY}

Create a hospital campaign portrait, vertical 3:4. Three-quarter portrait of the subject wearing a crisp white doctor's coat with a stethoscope around the neck, warm and trustworthy expression. Bright modern hospital atrium with soft daylight and a clean blue-white palette. Keep the top 22% clean for a masthead and the lower 20% soft for headlines.

{FINISH}
```

GP-A · Arquitectura
```
{IDENTITY}

Create an architecture and design magazine editorial photograph, vertical 3:4. The subject, in refined minimal black clothing, stands in a Mexican modernist interior with bold colored walls, travertine and a shaft of raking sunlight. Wide, composed framing with generous negative space and precise verticals. Keep the top 20% calm for a masthead.

{FINISH}
```

GP-N · Negocios
```
{IDENTITY}

Create a business magazine cover photograph, vertical 3:4. Three-quarter portrait of the subject wearing a sharp navy suit, standing by a floor-to-ceiling window of a high-rise office with the mountains of Monterrey at sunrise behind them, softly out of focus. Confident, optimistic expression. Keep the top 22% clean for a masthead and the lower 20% dark for headlines.

{FINISH}
```

## Memory Booth (solo fondos, horizontal 3:2)

Las personas se recortan y se componen encima. Deja el centro limpio para sacar también los recortes 1:1 y 9:16.

MB-1 · Escudo de la institución (adjunta el escudo)
```
Create an elegant empty photographic backdrop, horizontal 3:2. A large wall in {COLOR_1} with the attached university crest rendered as a subtle embossed relief, reproduced faithfully, placed high and centered. Soft gallery lighting, a polished floor with a gentle reflection, and an empty center area at human scale for a group of people to be composited later. Do not add people, text or any other logo.
```

MB-2 · Campus icónico (adjunta una foto real del campus)
```
Create a photographic backdrop based on the attached campus photo, horizontal 3:2. Keep the architecture faithful and recognizable. Golden hour light, clean sky, gentle background blur as if shot at f/2.8, and a clear foreground at human scale for a group of people to be composited later. Remove all people, vehicles and signs. No text.
```

MB-3 · Premium neutro
```
Create a seamless premium studio backdrop, horizontal 3:2. Hand-painted canvas texture in deep {COLOR_1} with a soft, warm vignette and a light pool at the center, in the style of a classic portrait studio. Empty scene, no people, no objects, no text.
```

MB-C · Integración de luz (opcional, sobre el compuesto)
```
Edit the attached composite photo. Keep every person exactly as they are: same faces, bodies, expressions, clothing and positions. Change only the light and color so the people blend naturally with the background, adding soft contact shadows on the floor. Do not add, remove or redraw anyone. No text.
```

## Future Legacy

Diseño final: lámina conmemorativa (ver `demo-gemini.md`). En producción se generan por separado los **4 medallones** y el **retrato central**, y el template arma la lámina con marco, textos y escudo.

Medallones (uno por año; `{YEARS}` = 5, 10, 15, 20; `{SCENE}` de `data/hitos-por-carrera.json`):
```
{IDENTITY}

Show this same person {YEARS} years in the future, naturally and subtly older, in a defining moment of their career. Scene: {SCENE}. Candid documentary-style photograph, as if captured by a professional photographer at that moment, not a posed portrait. Square 1:1 for a circular crop, subject centered, face clearly visible and well lit, warm cinematic color grade with a consistent golden tone.

{FINISH}
```

Para 15 y 20 años, si la cara se aleja demasiado, agrega: `Only add slight lines and a few gray hairs; the face must stay clearly the same person.`

Retrato central:
```
{IDENTITY}

Create a classic graduation portrait, vertical 4:5 for an oval crop. Chest-up, the subject wearing a black graduation gown and cap with a gold tassel, proud and warm smile, looking at the camera. Soft painted studio backdrop in warm brown tones, gentle window light.

{FINISH}
```
