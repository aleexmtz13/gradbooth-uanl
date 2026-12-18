# Assets por género (mujer / hombre) · previews del mosaico y del carrusel

Con la pantalla de **género al inicio** (Bienvenida → **Género** → Experiencia), todo lo que el usuario ve después se muestra en su versión: mujer (`-f`) u hombre (`-m`). Este documento lista los assets que faltan y da el prompt de cada uno.

## Cómo se usa

- **Modelo 0 = referencia 1 en todos los prompts.** Es la imagen aprobada de la categoría: define diseño, encuadre, luz, color, tipografía y acabado. El prompt solo cambia lo indicado.
- **Orden por categoría:** primero se genera la **muestra 0** (la que no tiene versión aprobada todavía) usando el ejemplo existente como referencia. Ya aprobada, esa muestra 0 se adjunta como **referencia 1** para su contraparte del otro género.
- **Logo UANL = referencia 2** cuando aparece en la imagen (`assets/logo/uanl-logo-blanco-v2.png`, o la versión a color si el fondo es claro). Si Gemini lo deforma, se genera sin logo y se pega por script, como con el escudo de Gradbooth.
- **Mismas personas ficticias** en todo, para que las previews se sientan como "la misma graduada" o "el mismo graduado" en cada estilo:
  - **María González** (mujer): mexicana de unos 24 años, cabello oscuro ondulado y largo, piel morena cálida.
  - **Carlos Treviño** (hombre): mexicano de unos 25 años, cabello oscuro corto, piel morena clara, sin barba.
- **Formato:** previews del carrusel en **vertical 4:5** (se recortan a 667×827) y del mosaico en vertical 4:5 (se recortan a 448×540). Los ejemplos de resultado conservan su formato original (Card 2:3, Poster 3:4, Memory 3:2, Legacy 4:5).
- **Nombres de archivo:** `assets/ejemplos/genero/{categoria}-{opcion}-{f|m}.png`. En la carpeta de dev: `elements/tiles/exp-{experiencia}-{f|m}.png` y `elements/options/{categoria}-{opcion}-{f|m}.png`.

Si Gemini cambia letras o acentos: `Keep everything identical and only correct this text: "..."`

## Inventario

| Categoría | Opción | Mujer (`-f`) | Hombre (`-m`) |
|---|---|---|---|
| Mosaico | Grad Card | ✅ `grad-card.png` (modelo 0) | ⬜ 1.1 |
| Mosaico | Grad Poster | ⬜ 1.2 (= Estilo Revista F) | ✅ `grad-poster.png` (modelo 0) |
| Mosaico | Memory Booth | ✅ `memory-booth.png` (modelo 0) | ⬜ 1.3 (= Sesión Familia M) |
| Mosaico | Future Legacy | ✅ `future-legacy.png` (modelo 0) | ⬜ 1.4 |
| Estilo | Revista | ⬜ = 1.2 | ✅ `grad-poster.png` |
| Estilo | Moda | ⬜ 2.2 | ⬜ 2.1 (muestra 0) |
| Estilo | Cine | ⬜ 2.4 | ⬜ 2.3 (muestra 0) |
| Sesión | Individual | ⬜ 3.1 (muestra 0) | ⬜ 3.2 |
| Sesión | Pareja | ⬜ 3.3 (muestra 0) | ⬜ 3.4 |
| Sesión | Familia | ✅ `memory-booth.png` | ⬜ = 1.3 |
| Fondo | Escudo | ⬜ 4.1 (muestra 0) | ⬜ 4.2 |
| Fondo | Campus | ⬜ 4.3 (muestra 0) | ⬜ 4.4 |
| Fondo | Estudio | ⬜ 4.5 (muestra 0) | ⬜ 4.6 |

**Total por generar: 18 imágenes** (16 prompts, porque 1.2 y 1.3 se usan dos veces).

---

## 1. Mosaico de experiencias (contraparte del ejemplo existente)

### 1.1 Grad Card · hombre → `card-grad-card-m.png`
Ref 1: `assets/ejemplos/grad-card.png` (modelo 0) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same collectible graduation card: same vertical 2:3 format, thin metallic frame, nameplate, layout, law library background, metallic foil light streaks, lighting, color grade and typography. Reference image 2 is the university logo; place it in the top right corner exactly as in reference image 1, reproduced faithfully.

Change only the subject: a fictional young Mexican man, about 25, with short dark hair, light brown skin and a clean-shaven face. He wears a tailored dark suit and tie under an open black graduation gown, in the same confident three-quarter waist-up pose with a proud smile.

Replace the nameplate text with this exact text and spelling:
"Lic. Carlos Treviño"
"Licenciatura en Derecho"
"Generación Justicia 2026"

Photorealistic, natural skin texture, correct hands. Do not add any other text, brand or logo.
```

### 1.2 Grad Poster · mujer → `poster-grad-poster-f.png` (también es `estilo-revista-f`)
Ref 1: `assets/ejemplos/grad-poster.png` (modelo 0) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same business magazine cover: same vertical 3:4 format, "CAPITAL" serif masthead, high-rise window with the mountains of Monterrey at sunrise, lighting, color grade, dark gradient in the lower third and typography. Reference image 2 is the university logo; place it small in the bottom right corner exactly as in reference image 1, reproduced faithfully.

Change only the subject: a fictional young Mexican woman, about 24, with long dark wavy hair, warm brown skin and natural makeup. She wears a sharp tailored navy suit, standing in the same confident pose by the window, with an optimistic expression.

Use this exact text and spelling:
"CAPITAL"
"La generación que va a cambiar los negocios"
"María González · Generación 2026"

Photorealistic, natural skin texture, correct hands. Do not add a barcode or any other text, brand or logo.
```

### 1.3 Memory Booth · hombre → `memory-memory-booth-m.png` (también es `sesion-familia-m`)
Ref 1: `assets/ejemplos/memory-booth.png` (modelo 0) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same family graduation portrait: same horizontal 3:2 format, elegant wall with the embossed university crest high and centered, soft gallery lighting, color grade, framing and bottom caption style. Reference image 2 is the university logo; render it on the wall exactly as in reference image 1, reproduced faithfully.

Change only the family: a fictional Mexican family of four standing close together and smiling at the camera. In the center, a young man graduate, about 25, with short dark hair, light brown skin and a clean-shaven face, wearing a black graduation gown and cap with a gold tassel. His parents in formal clothes stand on each side, and his younger sister stands in front.

Use this exact caption, centered at the bottom:
"Generación 2026 · Familia Treviño"

Photorealistic, natural skin texture, correct hands and faces. Do not add any other text, brand or logo.
```

### 1.4 Future Legacy · hombre → `legacy-future-legacy-m.png`
Ref 1: `assets/ejemplos/future-legacy.png` (modelo 0) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same commemorative keepsake print: same vertical 4:5 format, ivory cotton paper, double gold foil border, central oval portrait, 4 circular medallions with gold rings and constellation arcs, color grade, layout and typography. Reference image 2 is the university logo; place it top center exactly as in reference image 1, reproduced faithfully.

Change only the person, who appears in all five images and must clearly remain the same man, aging naturally and subtly: a fictional young Mexican man, about 25, with short dark hair, light brown skin and a clean-shaven face, wearing a black graduation gown and cap with a gold tassel in the central portrait.
Upper left: at about 30, leading a meeting in the glass boardroom of an international law firm.
Upper right: at about 35, standing proudly at the plain frosted glass entrance of his own law firm, with no text on the glass.
Lower left: at about 40, speaking at a podium at a formal press conference, with a plain dark curtain behind and no flags or signs.
Lower right: at about 45, presiding from the bench of a grand high court, wearing a black judicial robe.

Use this exact text and spelling:
Top: "Carlos Treviño" / "Licenciatura en Derecho · Generación Justicia 2026"
Upper left: "Año 5 · Asociado senior en despacho internacional"
Upper right: "Año 10 · Socio fundador de su propio despacho"
Lower left: "Año 15 · Fiscal Estatal de Nuevo León"
Lower right: "Año 20 · Presidente del Tribunal Superior de Justicia"
Bottom, large italic serif: "Tu historia apenas comienza"

Photorealistic faces, natural skin texture, correct hands. Keep all text inside the margins. Do not add any other text, signs, flags, brands or logos.
```

---

## 2. Estilo (carrusel de Grad Poster)

Revista ya está cubierta: `grad-poster.png` (M) y 1.2 (F).

### 2.1 Moda · hombre · MUESTRA 0 → `estilo-moda-m.png`
Ref 1: `assets/ejemplos/grad-poster.png` (referencia de acabado y de la persona) · Ref 2: logo UANL
```
Reference image 1 is the approved Grad Poster sample. Keep the same man (same face, hair and skin), the same level of finish and the same editorial typography quality, but create a different style: a high-fashion editorial magazine cover, vertical 4:5.

He wears an elegant contemporary black formal outfit with a black graduation gown draped over one shoulder like a cape, caught in motion on a monumental university stone staircase at golden hour, with long warm shadows and refined film-like color.

Use a large, elegant high-contrast serif masthead at the top that says exactly "AURA". In the lower left, in small refined capitals, add this exact text:
"Carlos Treviño"
"Edición Generación 2026"
Reference image 2 is the university logo; place it small in the bottom right corner, reproduced faithfully.

Photorealistic, natural skin texture, correct hands. Do not add a barcode or any other text, brand or logo.
```

### 2.2 Moda · mujer → `estilo-moda-f.png`
Ref 1: `estilo-moda-m.png` (muestra 0 de 2.1, ya aprobada) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same fashion magazine cover: same vertical 4:5 format, "AURA" masthead, staircase at golden hour, gown draped like a cape in motion, lighting, color grade, layout and typography. Reference image 2 is the university logo; keep it in the same place, reproduced faithfully.

Change only the subject: a fictional young Mexican woman, about 24, with long dark wavy hair, warm brown skin and natural makeup, in an elegant contemporary black formal outfit, in the same pose and movement.

Use this exact text: "AURA" · "María González" · "Edición Generación 2026"

Photorealistic, natural skin texture, correct hands. Do not add a barcode or any other text, brand or logo.
```

### 2.3 Cine · hombre · MUESTRA 0 → `estilo-cine-m.png`
Ref 1: `assets/ejemplos/grad-poster.png` (referencia de acabado y de la persona) · Ref 2: logo UANL
```
Reference image 1 is the approved Grad Poster sample. Keep the same man (same face, hair and skin) and the same level of finish, but create a different style: a cinematic movie poster, vertical 4:5.

Low-angle heroic shot of him in a black graduation gown and cap with a gold tassel, walking toward the camera out of a grand university entrance. Golden backlight, drifting haze, confetti suspended in the air, anamorphic lens look, teal and amber color grade. The bottom 25% is dark for the title block.

In the title block, add this exact text and spelling:
Large bold cinematic title: "CARLOS TREVIÑO"
Below, in italic: "Su historia apenas comienza"
Small, at the very bottom: "Próximamente · Generación 2026"
Reference image 2 is the university logo; place it small above the small bottom line, reproduced faithfully.

Photorealistic, natural skin texture, correct hands. Do not add credits blocks, ratings, studio logos or any other text, brand or logo.
```

### 2.4 Cine · mujer → `estilo-cine-f.png`
Ref 1: `estilo-cine-m.png` (muestra 0 de 2.3, ya aprobada) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same movie poster: same vertical 4:5 format, low-angle heroic shot, university entrance, golden backlight, haze, confetti, teal and amber grade, title block layout and typography. Reference image 2 is the university logo; keep it in the same place, reproduced faithfully.

Change only the subject: a fictional young Mexican woman, about 24, with long dark wavy hair and warm brown skin, in a black graduation gown and cap with a gold tassel, in the same pose.

Use this exact text: "MARÍA GONZÁLEZ" · "Su historia apenas comienza" · "Próximamente · Generación 2026"

Photorealistic, natural skin texture, correct hands. Do not add any other text, brand or logo.
```

---

## 3. Sesión (carrusel de Memory Booth)

Fondo de las 3 opciones: el mismo muro con el escudo de `memory-booth.png`, para que solo cambie cuántas personas salen. Familia ya está cubierta: `memory-booth.png` (F) y 1.3 (M).

### 3.1 Individual · mujer · MUESTRA 0 → `sesion-individual-f.png`
Ref 1: `assets/ejemplos/memory-booth.png` (modelo 0) · Ref 2: logo UANL
```
Reference image 1 is the approved Memory Booth sample. Keep exactly the same backdrop (elegant wall with the embossed university crest high and centered), soft gallery lighting, color grade and photographic finish. Reference image 2 is the university logo; render it on the wall exactly as in reference image 1, reproduced faithfully.

Create a vertical 4:5 individual graduation portrait: only the young woman graduate from reference image 1 (same face, long dark wavy hair, warm brown skin), alone, three-quarter body, centered, wearing the black graduation gown and cap with a gold tassel, holding a rolled diploma, smiling at the camera. The crest stays visible above her head.

Add one refined caption centered at the bottom with this exact text:
"Generación 2026 · María González"

Photorealistic, natural skin texture, correct hands. Do not add any other people, text, brand or logo.
```

### 3.2 Individual · hombre → `sesion-individual-m.png`
Ref 1: `sesion-individual-f.png` (muestra 0 de 3.1) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same individual graduation portrait: same vertical 4:5 format, wall with the embossed crest, lighting, framing, pose, diploma and caption style. Reference image 2 is the university logo; keep it on the wall, reproduced faithfully.

Change only the subject: a fictional young Mexican man, about 25, with short dark hair, light brown skin and a clean-shaven face, in a black graduation gown and cap with a gold tassel.

Use this exact caption: "Generación 2026 · Carlos Treviño"

Photorealistic, natural skin texture, correct hands. Do not add any other people, text, brand or logo.
```

### 3.3 Pareja · mujer · MUESTRA 0 → `sesion-pareja-f.png`
Ref 1: `sesion-individual-f.png` (muestra 0 de 3.1) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Keep exactly the same backdrop, crest, lighting, color grade, vertical 4:5 format and caption style, and the same young woman graduate.

Now show her as a couple: she stands in the center-left in her black graduation gown and cap with a gold tassel, and beside her is her partner, a fictional young Mexican man of about 26 in an elegant dark suit, his arm around her waist. Both smile at the camera, close and natural. The crest stays visible above them.

Use this exact caption: "Generación 2026 · María y Andrés"

Photorealistic, natural skin texture, correct hands and faces. Do not add any other people, text, brand or logo.
```

### 3.4 Pareja · hombre → `sesion-pareja-m.png`
Ref 1: `sesion-pareja-f.png` (muestra 0 de 3.3) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same couple portrait: same vertical 4:5 format, backdrop, crest, lighting, framing, pose and caption style.

Change the people: the graduate is now a fictional young Mexican man, about 25, with short dark hair, light brown skin and a clean-shaven face, in a black graduation gown and cap with a gold tassel. Beside him is his partner, a fictional young Mexican woman of about 25 in an elegant navy cocktail dress, her hand on his arm.

Use this exact caption: "Generación 2026 · Carlos y Daniela"

Photorealistic, natural skin texture, correct hands and faces. Do not add any other people, text, brand or logo.
```

> Las previews muestran pareja hombre-mujer. El flujo real no lo restringe: la pantalla dice PAREJA y la foto es de quien pase.

---

## 4. Fondo (carrusel de Memory Booth)

La persona va sola y de cuerpo completo para que el protagonista sea el fondo. Los tres fondos corresponden a los prompts de producción MB-1, MB-2 y MB-3 (`produccion.md`).

### 4.1 Escudo · mujer · MUESTRA 0 → `fondo-escudo-f.png`
Ref 1: `assets/ejemplos/memory-booth.png` (modelo 0) · Ref 2: logo UANL
```
Reference image 1 is the approved Memory Booth sample. Keep exactly the same backdrop style: a large elegant wall in the main color of the logo with the university crest from reference image 2 rendered large as a subtle embossed relief, high and centered, reproduced faithfully, a polished floor with a gentle reflection and soft gallery lighting.

Create a vertical 4:5 image where the backdrop is the hero: the young woman graduate from reference image 1 (same face and hair) stands alone, full body, slightly smaller in frame, centered, in her black graduation gown and cap with a gold tassel, smiling. Show plenty of wall and the full crest above her.

Photorealistic, natural skin texture, correct hands. No text, no caption, no other people, brands or logos.
```

### 4.2 Escudo · hombre → `fondo-escudo-m.png`
Ref 1: `fondo-escudo-f.png` (muestra 0 de 4.1) · Ref 2: logo UANL
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same image: same vertical 4:5 format, wall, embossed crest, floor, lighting, framing and scale of the person. Reference image 2 is the university logo; keep the crest reproduced faithfully.

Change only the subject: a fictional young Mexican man, about 25, with short dark hair, light brown skin and a clean-shaven face, full body, in a black graduation gown and cap with a gold tassel, smiling.

Photorealistic, natural skin texture, correct hands. No text, no other people, brands or logos.
```

### 4.3 Campus · mujer · MUESTRA 0 → `fondo-campus-f.png`
Ref 1: `fondo-escudo-f.png` (muestra 0 de 4.1, para persona, escala y acabado) · Ref 2: **foto real del campus UANL** (por ejemplo, la Torre de Rectoría en Ciudad Universitaria)
```
Reference image 1 is the approved sample for this category: keep the same young woman graduate (same face, hair, gown and cap with gold tassel), the same full-body scale in frame and the same photographic finish.

Reference image 2 is a real photo of the university campus. Use it as the backdrop and keep the architecture faithful and recognizable. Golden hour light, clean sky, gentle background blur as if shot at f/2.8. Remove all other people, vehicles and signs.

Create a vertical 4:5 image where the campus is the hero: she stands alone, full body, centered in the foreground, smiling, with the landmark building clearly visible behind her.

Photorealistic, natural skin texture, correct hands. No text, no other people, brands or logos.
```

### 4.4 Campus · hombre → `fondo-campus-m.png`
Ref 1: `fondo-campus-f.png` (muestra 0 de 4.3) · Ref 2: `fondo-escudo-m.png` (para la cara del graduado)
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same image: same vertical 4:5 format, campus backdrop, golden hour light, blur, framing and scale of the person.

Change only the subject: the young man graduate from reference image 2 (same face, short dark hair, light brown skin, clean-shaven), full body, in a black graduation gown and cap with a gold tassel, smiling.

Photorealistic, natural skin texture, correct hands. No text, no other people, brands or logos.
```

### 4.5 Estudio · mujer · MUESTRA 0 → `fondo-estudio-f.png`
Ref 1: `fondo-escudo-f.png` (muestra 0 de 4.1, para persona, escala y acabado)
```
Reference image 1 is the approved sample for this category: keep the same young woman graduate (same face, hair, gown and cap with gold tassel), the same full-body scale in frame and the same photographic finish.

Replace the backdrop with a seamless premium studio backdrop: a hand-painted canvas texture in deep navy blue (#12172B to #2B3A6B) with a soft warm vignette and a light pool behind her, in the style of a classic portrait studio. Soft key light from the front left, gentle rim light.

Create a vertical 4:5 image: she stands alone, full body, centered, smiling, with the painted backdrop clearly visible around her.

Photorealistic, natural skin texture, correct hands. No text, no props, no other people, brands or logos.
```

### 4.6 Estudio · hombre → `fondo-estudio-m.png`
Ref 1: `fondo-estudio-f.png` (muestra 0 de 4.5) · Ref 2: `fondo-escudo-m.png` (para la cara del graduado)
```
Reference image 1 is the approved design (sample 0). Recreate exactly the same image: same vertical 4:5 format, painted navy studio backdrop, vignette, light pool, lighting, framing and scale of the person.

Change only the subject: the young man graduate from reference image 2 (same face, short dark hair, light brown skin, clean-shaven), full body, in a black graduation gown and cap with a gold tassel, smiling.

Photorealistic, natural skin texture, correct hands. No text, no other people, brands or logos.
```

---

## Orden recomendado de generación

1. **Mosaico:** 1.1, 1.2, 1.3 y 1.4, que son contrapartes directas de ejemplos ya aprobados.
2. **Muestras 0:** 2.1, 2.3, 3.1 y 4.1. Revisarlas y aprobarlas antes de seguir.
3. **Contrapartes y derivadas:** 2.2, 2.4, 3.2, 3.3, 3.4, 4.2, 4.3 (necesita la foto del campus) y 4.5.
4. **Al final:** 4.4 y 4.6, que dependen de 4.2.

Cuando estén listas, el script las recorta a 448×540 (mosaico) y 667×827 (carrusel) y las coloca en `elements/tiles/` y `elements/options/` con el sufijo `-f` o `-m`.
