# Tótem de Graduaciones: prompts de pantallas, botones, elementos y templates

Todo se genera con IA (Gemini). Los prompts de las imágenes del graduado no van aquí: siguen en `produccion.md`.

## Cómo se trabaja: la muestra 0

Cada categoría arranca con una **muestra 0**, que fija el estilo de toda la categoría.

1. Genera la muestra 0 con su prompt.
2. Repite hasta que te guste y revisa que el texto salga exacto, con acentos.
3. Para cada pieza de esa categoría, adjunta la muestra 0 como **referencia 1** y usa el prompt de la pieza. Ese prompt dice qué copiar y qué cambiar.

Si alguna pieza sale con una letra mal, corrígela sobre esa misma imagen:
```
Keep everything identical: same design, colors, position, size and typeface. Only correct the text so it reads exactly: "TEXTO CORRECTO".
```

**Lo único que no genera la IA** es lo que cambia en cada persona: la foto, el nombre, la carrera, la generación y el QR. Eso lo pinta el sistema encima, como en Borregos. Las piezas dejan el espacio libre para eso.

**El escudo de la UANL** nunca se dibuja desde cero. En el logo **Gradbooth** se integra adjuntando el logo oficial como referencia (ver 3.0). En las demás pantallas, el sistema coloca el archivo oficial como elemento aparte.

**Las piezas sueltas** (botones, chips, números, marcos) se generan sobre **chroma verde `#00B140`** y se les quita el fondo para dejarlas en PNG transparente. Usamos verde y no el azul de Navidad porque el azul se confunde con el navy de la paleta.

**Formatos de Gemini:** pantallas en 9:16. Los botones y las franjas horizontales se generan en 21:9 con la pieza al centro, y luego se recortan.

---

## 1. `/screen/`: fondos de 1080×1920, sin texto

Las pantallas son **solo fondos**. Los títulos se generan aparte (sección 1B) y el sistema los pone encima, igual que los botones. Así un fondo sirve para varias pantallas y, si un título sale mal, solo se repite ese título.

Los fondos se generan en **9:16** y se exportan a **1080×1920**.

| Fondo | Pantallas donde se usa |
| --- | --- |
| `bg-general.png` (muestra 0) | Elige tu experiencia, nombre, carrera, género, estilo, sesión y fondo |
| `bg-welcome.png` | Bienvenida |
| `bg-photo.png` | Cámara |
| `bg-loading.png` | Creando tu imagen |
| `bg-result.png` | Tu imagen está lista (todas las experiencias) |

**Estilo, como en Borregos:** fotos reales de un lugar de graduación, teñidas de un solo tono navy, con neblina, poco contraste y casi vacías. Nada ilustrado, sin objetos 3D, sin patrones ni rayas, sin confeti encima. El único toque cálido es la luz dorada de los reflectores.

### Muestra 0 de fondos: `bg-general.png`
```
Vertical 9:16 background for a premium university graduation photo booth touchscreen. A real photograph of a large crowd of university graduates in caps and gowns at an evening graduation ceremony, seen from behind and slightly above, with a few caps tossed in the air, shot with a shallow depth of field so everything is softly out of focus and no face is recognizable. The whole image is color graded as a monochrome deep navy duotone (from #0B1020 to #2B3A6B), low contrast, with soft atmospheric haze, like a tinted photo behind a sports broadcast graphic. A smooth darker navy gradient covers the top 15% and the bottom 25%, so titles and buttons read clearly. Calm, elegant, uncluttered and not saturated. Photographic only: no illustration, no 3D objects, no confetti, no patterns, no stripes, no borders. Absolutely no text, letters, numbers, logos or crests.
```

### Fondos que salen de la muestra 0
Para cada uno, adjunta `bg-general.png` aprobado como referencia 1.

**`bg-welcome.png`.** Es la escena principal, como el estadio con reflectores de Borregos.
```
Reference image 1 is the approved master background. Use exactly the same monochrome deep navy duotone color grade, low contrast, haze and photographic style. Create a different scene: the stage of a grand university auditorium seen from the center aisle, with two banks of bright stage spotlights high on the upper left and upper right, their light beams cutting through soft haze toward the center, an empty stage with a large dark backdrop, and rows of empty seats softly out of focus at the bottom. The only warm accent is a faint golden tint in the spotlights. Keep a calm, empty, softly lit area in the center from 8% to 45% of the height for a large logo, a calm band from 48% to 70% for a title, and the bottom 25% darker and calm for a button. Calm, elegant and not saturated. Photographic only: no illustration, no 3D objects, no graduation caps, no confetti, no patterns, no stripes. Absolutely no text, letters, numbers, logos, crests or people.
```

**`bg-photo.png`**
```
Reference image 1 is the approved master background. Keep exactly the same photo, color grade, haze and darker gradients. Add only a slim brushed gold frame with rounded corners that encloses a large rectangle from 16% to 80% of the height and 85% of the width. The inside of that rectangle must be a perfectly flat solid chroma key green (#00B140), uniform, with no gradient, texture or shadow, because the live camera feed will be placed there. No other changes. Absolutely no text, letters, numbers, logos or crests.
```
> Al verde se le quita el fondo para dejar el hueco transparente, igual que con las piezas sueltas.

**`bg-loading.png`**
```
Reference image 1 is the approved master background. Keep exactly the same photo, color grade and haze, but make the whole image about 30% darker and more out of focus, with a soft round glow of light centered at about 45% of the height, where a loading ring will be placed. Calm and not saturated. No other changes. Absolutely no text, letters, numbers, logos or crests.
```

**`bg-result.png`**
```
Reference image 1 is the approved master background. Keep exactly the same photo, color grade, haze and darker gradients, with a few more caps tossed high in the air near the top edge, still softly out of focus. Darken the center from 15% to 72% of the height slightly and evenly, so an image placed there stands out, and keep the band from 74% to 92% calm for a QR card and buttons. Calm and not saturated. Photographic only, no confetti, no patterns. Absolutely no text, letters, numbers, logos or crests.
```

---

## 1B. `/elements/titles/`: títulos y textos de pantalla, con fuente

Los títulos y los textos chicos **no se generan con IA**: se escriben en PSD con una fuente, como en Borregos, y se exportan en PNG transparente. Así salen exactos y con acentos.

**Títulos**
- **Fuente:** [High School USA](https://www.fontspace.com/high-school-usa-font-f16127) (freeware de FontSpace; trae acentos, Ñ y ¿). Antes de entregar al cliente, confirma la licencia en el archivo del zip.
- **Estilo**, igual que "GRADBOOTH" en el logo:
  - relleno marfil `#F5F0E6`;
  - trazo interior dorado `#E3A72F`, delgado;
  - contorno exterior navy `#12172B`, grueso;
  - sombra sólida navy hacia abajo y a la derecha, sin difuminar.
- Todos los títulos con la misma altura de letra. Los de dos líneas, centrados.

Los textos son los mismos de Borregos. Solo se agregan los de las pantallas que Borregos no tenía (experiencia, carrera, sesión y fondo), con la misma fórmula "ELIGE TU…". La bienvenida no lleva título, igual que en Borregos: solo el logo y el botón.

| Archivo | Título | Pantalla | En Borregos |
| --- | --- | --- | --- |
| `title-experiencia.png` | ELIGE TU EXPERIENCIA | Elige tu experiencia | (nueva) |
| `title-nombre.png` | ESCRIBE TU NOMBRE | Nombre | ESCRIBE TU NOMBRE |
| `title-carrera.png` | ELIGE TU CARRERA | Carrera y generación | (nueva) |
| `title-genero.png` | ELIGE TU GÉNERO | Graduada o graduado (Future Legacy) | ELIGE TU GÉNERO |
| `title-estilo.png` | ELIGE TU ESTILO | Grad Poster: estilo | ELIGE TU ESTILO |
| `title-sesion.png` | ELIGE TU SESIÓN | Memory Booth: sesión | (nueva) |
| `title-fondo.png` | ELIGE TU FONDO | Memory Booth: fondo | (nueva) |
| `title-camara.png` | SONRÍE A LA CÁMARA | Cámara | SONRÍE A LA CÁMARA |
| `title-generando.png` | GENERANDO IMAGEN | Carga | GENERANDO IMAGEN |
| `title-lista.png` | TU IMAGEN ESTÁ LISTA | Resultado | TU IMAGEN ESTÁ LISTA |

**Etiquetas**
Como en Borregos, no hay textos de apoyo: solo las etiquetas de los campos y de las opciones. Van en sans geométrica bold, en mayúsculas y en marfil `#F5F0E6` (Montserrat ExtraBold, la misma letra de los botones).

- **Campos:** NOMBRE, APELLIDO.
- **Opciones de Grad Poster:** REVISTA, MODA, CINE (Borregos: PÓSTER, TARJETA).
- **Opciones de Memory Booth:** INDIVIDUAL, PAREJA, FAMILIA · ESCUDO, CAMPUS, ESTUDIO.

---

## 2. Botones: los mismos 4 de Borregos

Son los mismos botones, con los mismos nombres de archivo y los mismos textos que en Borregos. Solo cambia el estilo a la paleta de Gradbooth. No hay botones extra.

| Archivo | Texto | Tipo |
| --- | --- | --- |
| `start-button.png` (muestra 0) | INICIAR | Principal |
| `next-button.png` | SIGUIENTE | Principal |
| `photo-button.png` | TOMAR FOTO | Principal |
| `home-button.png` | HOME | Invertido |

**Estructura, igual a Borregos:** píldora horizontal con relleno de color, un aro grueso alrededor y un borde inferior más oscuro que le da relieve. El texto va centrado en sans geométrica extra bold, en mayúsculas. HOME es la versión invertida: relleno claro, aro de color y texto de color.

### Muestra 0: `start-button.png`
```
A single wide horizontal pill-shaped touchscreen button, flat graphic style with a slight 3D depth. Solid deep navy fill (#12172B) with a subtle lighter navy gradient toward the top, surrounded by a thick polished gold ring (#E3A72F) all around the pill, and a darker navy edge along the bottom of the pill that gives it a raised, pressable look. Centered on the button, the exact text "INICIAR" in heavy extra bold uppercase geometric sans-serif letters, similar to Montserrat ExtraBold, warm ivory color (#F5F0E6). Front view, flat even lighting. Wide 21:9 canvas with the button centered and generous margin. Background: perfectly flat solid chroma key green (#00B140), uniform, no gradient, no cast shadow, no reflections. Spell the text exactly as written. No other text, no icons.
```

### `next-button.png` y `photo-button.png`
La referencia 1 es `start-button.png`.
```
Reference image 1 is the approved master button. Recreate it exactly: same pill shape, height, navy fill, gold ring, bottom edge, typeface, text size and ivory color, on the same flat chroma key green (#00B140) background. Change only the text to exactly: "TEXTO". Adjust the width only if the text needs it. Spell it exactly as written. No other text, no icons.
```
Textos: **SIGUIENTE** y **TOMAR FOTO**.

### `home-button.png`
La referencia 1 es `start-button.png`.
```
Reference image 1 is the approved master button. Create its inverted version: same pill shape, size, gold ring, bottom edge, typeface and text size, but with a solid warm ivory fill (#F5F0E6) and the text in deep navy (#12172B). The exact text is "HOME". Same flat chroma key green (#00B140) background, no cast shadow, no reflections. Spell the text exactly as written. No other text, no icons.
```

### Íconos de género: `femenine-genre.png` y `masculine-genre.png`
Igual que en Borregos: pictograma simple de cuerpo completo (mujer con falda y hombre), plano, sin contorno. Se usan en la pantalla ELIGE TU GÉNERO de Future Legacy.
```
A single simple flat pictogram icon of a standing woman, full body, wearing a skirt, like a restroom sign: round head and a solid body shape, no face, no outline, no details. Solid polished gold color (#E3A72F). Front view, centered, 1:1 canvas with generous margin. Background: perfectly flat solid chroma key green (#00B140), uniform, no shadow. No text.
```
Para `masculine-genre.png`, adjunta el de mujer como referencia 1 y pide: `Same style, size, color and position. Change only the figure to a standing man, full body, no skirt.`

---

## 3. `/elements/`

### 3.0 Logo Gradbooth: `logo-gradbooth.png`
Es el escudo de bienvenida, de la misma familia que el de Borregos Sportbooth. Va grande en `bg-welcome`, en el hueco de arriba del título.

**Ya está terminado** en `assets/logo/`: hay una versión con el logo de la UANL (`gradbooth-logo.png`), una con el de Ready (`gradbooth-logo-ready.png`) y el escudo vacío (`escudo-gradbooth-sin-logo-transparente.png`). Los prompts de abajo solo sirven para rehacerlo.

Se hace **en dos pasos**. Si se pide todo junto, Gemini cambia el logo de la UANL por la palabra “UANL”.

**Paso 1.** Generar el escudo con un espacio marfil vacío donde irá el logo. Hay dos estructuras a elegir:

**Opción A · Medalla con laureles**
```
Create an elegant emblem logo for a university graduation photo booth. Structure: a large round medal in polished gold metal (#E3A72F) framed by a gold laurel wreath around its lower two thirds; a black graduation cap with a gold tassel resting tilted on top of the medal. Inside the medal, an ivory inner circle (#F5F0E6) whose upper half is a completely empty, clean, flat ivory area, with no drawings, no text and no texture, reserved for a logo that will be added later. Across the middle of the medal, a wide deep navy banner (#12172B) with gold edges extends beyond both sides of the medal, carrying the exact text "GRADBOOTH" in huge bold condensed uppercase letters, ivory with a thin gold outline. Below it, a gold foil ribbon curves across the bottom of the medal with the exact text "EXPERIENCE" in navy uppercase serif letters. Premium, symmetrical, front view, centered with generous margin. Background: perfectly flat solid chroma key green (#00B140), uniform, no gradient, no shadow, no reflections. Spell all text exactly as written. No other text, no logos, no crests.
```

**Opción B · Placa con birrete y diploma**
```
Create an elegant emblem logo for a university graduation photo booth. Structure, from top to bottom: a wide ivory plaque (#F5F0E6) with rounded corners and a polished gold frame (#E3A72F), completely empty, clean and flat inside, with no drawings, no text and no texture, reserved for a logo that will be added later; a black graduation cap resting tilted on the top right corner of the plaque, with its gold tassel hanging down the side; two gold laurel branches behind the plaque on both sides. Below the plaque, an unrolled ivory diploma scroll spread horizontally, wider than the plaque, with curled ends and a thin gold border, carrying the exact text "GRADBOOTH" in huge bold condensed uppercase letters, deep navy (#12172B) with a thin gold outline. Under the scroll, a deep navy ribbon with gold edges and forked tails, with the exact text "EXPERIENCE" in gold uppercase serif letters. Premium, symmetrical, front view, centered with generous margin. Background: perfectly flat solid chroma key green (#00B140), uniform, no gradient, no shadow, no reflections. Spell all text exactly as written. No other text, no logos, no crests.
```

**Paso 2.** Sobre la imagen aprobada del paso 1, poner el logo de la UANL. La **referencia 1** es el escudo del paso 1 y la **referencia 2** es el logo oficial de la UANL, en alta resolución y recortado justo sobre fondo blanco o transparente.
```
Reference image 1 is the approved graduation badge. Keep it completely identical: same shapes, colors, text, materials, lighting and green background.

Reference image 2 is the official UANL university logo. Place an exact copy of reference image 2 inside the empty ivory area of reference image 1, centered, as large as fits with a small margin, like a perfectly printed decal applied flat on the ivory surface. It must be an identical reproduction of reference image 2: the same circular seal, the same shield with the torch and the same lettering, the same ring text, the same colors and the same proportions. Do NOT redraw, simplify, stylize, recolor or reinterpret it, and do NOT replace it with plain text or with the letters "UANL" alone. Do not change anything else in the image.
```

**Si el logo sigue saliendo mal:**
- Repite el paso 2 con la referencia en mejor resolución y recortada al ras.
- Pon el logo oficial como **referencia 1** y el escudo como **referencia 2**, y cambia los números en el prompt. Gemini respeta más la primera referencia.
- Antes de aprobar, compara letra por letra con el oficial: “UNIVERSIDAD AUTÓNOMA DE NUEVO LEÓN” y el lema.

### 3.1 Tarjetas de experiencia (pantalla “Elige tu experiencia”)

**Muestra 0: `exp-card.png`.** La referencia 1 es `assets/ejemplos/grad-card.png`, ya corregida.
```
Create a single vertical selection card for a touchscreen menu, 2:3 aspect ratio. The top 72% of the card shows reference image 1 cropped to fill the area, focused on the person's face and upper body, with rounded top corners. The bottom 28% is a solid navy panel (#1E2542) with the title "Grad Card" in an elegant high-contrast classic serif typeface, ivory color (#F5F0E6), and below it, smaller, in a clean modern sans-serif at 70% opacity, the exact text "Tu tarjeta oficial de graduado con el escudo de tu institución." on two lines. The card has rounded corners and a thin gold border (#E3A72F) at 30% opacity. Front view, flat lighting. Background around the card: perfectly flat solid chroma key green (#00B140), no shadow. Spell all text exactly as written. No other text, no logos.
```

**El resto.** La referencia 1 es `exp-card.png` y la referencia 2 es la imagen de ejemplo de esa experiencia.
```
Reference image 1 is the approved master card. Recreate it exactly: same size, proportions, rounded corners, gold border, navy panel, typefaces, sizes and text positions, on the same chroma key green background. Replace the photo area with reference image 2, cropped the same way. Change the title to exactly "TÍTULO" and the description to exactly "DESCRIPCIÓN". Spell all text exactly as written. No other text, no logos.
```
| Archivo | Referencia 2 | Título | Descripción |
| --- | --- | --- | --- |
| `exp-poster.png` | `grad-poster.png` | Grad Poster | Tu portada de revista, editorial de moda o poster de cine. |
| `exp-memory.png` | `memory-booth.png` | Memory Booth | La foto con tu familia, lista en 3 formatos. |
| `exp-legacy.png` | `future-legacy.png` | Future Legacy | Tu futuro profesional en una lámina para enmarcar. |

### 3.2 Opciones (estilo de póster, sesión y fondo)

**Muestra 0: `opt-negocios.png`.**
```
Create a single wide horizontal option card for a touchscreen menu, 21:9 canvas with the card centered. The card is a solid navy panel (#1E2542) with rounded corners and a thin ivory border at 15% opacity. On the left, a square rounded thumbnail image showing a floor-to-ceiling window of a high-rise office at sunrise over a mountain skyline, with warm amber light and no people. To the right of the thumbnail, the title "Revista de negocios" in an elegant high-contrast classic serif typeface, ivory (#F5F0E6), and below it, smaller, in a clean modern sans-serif at 70% opacity, the exact text "Tu portada en CAPITAL, como líder de tu generación." On the far right, an empty circle outline in ivory at 30% opacity. Front view, flat lighting. Background around the card: perfectly flat solid chroma key green (#00B140), no shadow. Spell all text exactly as written. No other text, no logos.
```

**El resto.** La referencia 1 es `opt-negocios.png`.
```
Reference image 1 is the approved master option card. Recreate it exactly: same size, panel, border, thumbnail size and position, typefaces, sizes and text positions, empty circle on the right, on the same chroma key green background. Replace the thumbnail with: THUMBNAIL. Change the title to exactly "TÍTULO" and the description to exactly "DESCRIPCIÓN". Spell all text exactly as written. No other text, no logos.
```
| Archivo | Miniatura | Título | Descripción |
| --- | --- | --- | --- |
| `opt-moda.png` | a monumental stone university staircase at golden hour with a black graduation gown draped on the steps, no people | Editorial de moda | Una sesión de estudio con luz y estilo de revista. |
| `opt-cine.png` | a grand university entrance at night from a low angle, strong golden backlight, haze and floating confetti, no people | Poster de cine | Eres protagonista de tu propio estreno. |
| `opt-individual.png` | one simple flat ivory silhouette of a person's head and shoulders on navy | Individual | Solo tú, con toga y birrete. |
| `opt-pareja.png` | two simple flat ivory silhouettes of heads and shoulders side by side on navy | Pareja | Tú y la persona que te acompañó. |
| `opt-familia.png` | four simple flat ivory silhouettes of heads and shoulders of different heights on navy | Familia | Todos los que celebran contigo. |
| `opt-escudo.png` | a light ivory wall with an embossed relief of a generic shield shape, soft gallery light | Muro con el escudo | El escudo de tu institución en relieve. |
| `opt-campus.png` | a university campus building at golden hour, softly blurred, no people | Campus | Los lugares más reconocibles de tu escuela. |
| `opt-neutro.png` | a seamless hand-painted studio backdrop in deep navy with a warm light pool | Estudio premium | Un fondo neutro y elegante, como de estudio fotográfico. |

**Palomita de seleccionada: `selected-check.png`.** El sistema la pone sobre el círculo de la opción elegida y le dibuja el borde dorado.
```
Reference image 1 is the approved master option card. Using the same style, create only a single solid gold circle (#E3A72F) with a bold navy checkmark inside, the same size as the empty circle on the card. 1:1 canvas, generous margin, perfectly flat solid chroma key green (#00B140) background, no shadow. No text.
```

### 3.3 Chips de datos (pantalla “Tus datos”)

Cada chip lleva dos estados: **off** (sin elegir) y **on** (elegido).

**Muestra 0 off: `chip-derecho-off.png`.**
```
A single horizontal pill-shaped selection chip for a touchscreen form: transparent dark navy fill (#12172B) with a thin ivory outline (#F5F0E6) at 30% opacity, and the exact text "Derecho" centered in a clean modern sans-serif, medium weight, ivory color. Front view, flat lighting. 21:9 canvas with the chip centered and generous margin. Background: perfectly flat solid chroma key green (#00B140), no shadow. Spell the text exactly as written. No other text.
```
**Muestra 0 on: `chip-derecho-on.png`.** La referencia 1 es la muestra 0 off.
```
Reference image 1 is the approved chip. Recreate it exactly with the same size, shape, typeface and text, but in its selected state: solid gold fill (#E3A72F), no outline, text in bold deep navy (#12172B). Same chroma key green background. Spell the text exactly as written. No other text.
```
**El resto.** La referencia 1 es la muestra 0 del mismo estado.
```
Reference image 1 is the approved chip. Recreate it exactly: same height, shape, fill, outline, typeface, weight and color, on the same chroma key green background. Change only the text to exactly: "TEXTO". Adjust the width only if the text needs it. Spell it exactly as written, with correct Spanish accents. No other text.
```
Textos de los chips, cada uno en off y en on:
- **Carreras:** Derecho, Medicina, Arquitectura, Negocios, Psicología, Ingeniería Industrial.
- **Generación:** 2025, 2026, 2027.
- **Títulos (solo Future Legacy):** Graduada, Graduado.

**Campo de nombre: `name-field.png`.** El sistema escribe el nombre adentro, y el teclado en pantalla es el mismo del sistema de Borregos.
```
Reference image 1 is the approved chip in its off state. Using the same style, create a single wide rounded rectangle text field: solid warm ivory fill (#FBF8F1), a 4-pixel gold border (#E3A72F), and completely empty inside. Above it, aligned to the left, a small label with the exact text "NOMBRE" in uppercase modern sans-serif, ivory at 70% opacity, with wide letter spacing. 21:9 canvas, same chroma key green background, no shadow. Spell the text exactly as written. No other text.
```

### 3.4 Guías de silueta (pantalla de cámara)

**Muestra 0: `guide-1.png`.**
```
A single person outline guide for a camera screen: the head-and-shoulders silhouette of one person, drawn only as a thick dashed ivory line (#F5F0E6), no fill, front view, symmetrical, centered and touching the bottom edge. Vertical 3:4 canvas. Background: perfectly flat solid chroma key green (#00B140), no shadow. No text.
```
**El resto.** La referencia 1 es `guide-1.png`.
```
Reference image 1 is the approved outline guide. Using exactly the same dashed ivory line, thickness and style, draw NUMBER silhouettes side by side, evenly spaced, slightly overlapping, with small natural differences in height, all touching the bottom edge. Same canvas and chroma key green background. No text.
```
Archivos: `guide-2.png` (2 personas) y `guide-4.png` (4 personas).

### 3.5 Números del conteo

**Muestra 0: `count-3.png`.**
```
A single large number "3" in an elegant high-contrast classic serif typeface, made of polished warm gold metal (#E3A72F) with soft bevels and a subtle glow, front view. 1:1 canvas, centered, generous margin. Background: perfectly flat solid chroma key green (#00B140), uniform, no shadow, no reflections, no green rim light. Only the number, no other text.
```
**El resto.** La referencia 1 es `count-3.png`.
```
Reference image 1 is the approved countdown number. Recreate it exactly: same typeface, size, gold material, bevel, glow and position, on the same chroma key green background. Change only the number to "N". Only the number, no other text.
```
Archivos: `count-2.png` y `count-1.png`.

### 3.6 Elemento de carga: `loading-cap.png`
```
A single deep navy graduation cap (#12172B, not black) seen from slightly above, with a thin polished gold trim along the edges of its flat top, a polished gold tassel and a gold button on top, elegant studio lighting with a soft gold rim light, centered and symmetrical. 1:1 canvas with generous margin. Background: perfectly flat solid chroma key green (#00B140), uniform color, no gradient, no floor, no cast shadow, no reflections, no green rim light. No text.
```
El sistema lo hace girar dentro del aro de progreso.

### 3.7 Tarjeta del QR: `qr-card.png`
El sistema pinta el QR en el cuadro blanco.
```
A single wide horizontal card for a touchscreen result screen, 21:9 canvas with the card centered. Warm ivory card (#FBF8F1) with rounded corners. On the left, an empty pure white square with small rounded corners, where a QR code will be placed. To its right, the title "Escanea para descargar" in an elegant high-contrast classic serif typeface, deep navy (#12172B), and below it, smaller, in a clean modern sans-serif, gray (#4A4F60), the exact text "Abre la cámara de tu celular y guarda tu imagen en alta resolución." Front view, flat lighting. Background around the card: perfectly flat solid chroma key green (#00B140), no shadow. Spell all text exactly as written. No other text, no logos.
```

---

## 4. `/templates/`: el marco de cada experiencia

La foto del graduado sale de `produccion.md` y el sistema la pone en la ventana verde. Encima pinta el nombre, la carrera, la generación y el escudo en los espacios vacíos.

### 4.1 Grad Card

**Muestra 0: `card-frame.png` (2:3).**
```
Vertical 2:3 flat design of a premium collectible graduation card frame. A thin polished gold metal border with fine engraved line detail around the whole card. Across the bottom 22%, a brushed silver-white nameplate with a thin gold edge, completely empty with no text. In the top right corner, an empty area of about 18% of the width, free of any detail, for a crest. Everything inside the border above the nameplate, except that corner area, is a perfectly flat solid chroma key green (#00B140), uniform, no gradient, no shadow. Front view, flat lighting. No text, no letters, no logos.
```
**Variante MBA: `card-frame-mba.png`.** La referencia 1 es `card-frame.png`.
```
Reference image 1 is the approved card frame. Using the same gold border, engraving and materials, turn it into an executive credential layout, vertical 2:3: the chroma key green (#00B140) photo window takes the top 62% with square corners, and the bottom 38% is a solid deep navy panel (#12172B) with a thin gold divider line at its top, completely empty with no text. Keep the empty crest area in the top right. No text, no letters, no logos.
```

### 4.2 Grad Poster (3:4)

**Muestra 0: `poster-capital.png`.**
```
Vertical 3:4 flat design of a magazine cover overlay. At the top, the masthead with the exact word "CAPITAL" in very large white uppercase letters, in an elegant high-contrast classic serif typeface, spanning almost the full width. Across the bottom 24%, a solid deep navy band (#12172B) with a hard top edge; inside it, on the left, the headline with the exact text "La generación que va a cambiar los negocios" in an elegant serif, white, on two lines, with an empty line below it for a name, and an empty area on the right for a small crest. Everything else, including the area behind the masthead letters, is a perfectly flat solid chroma key green (#00B140), uniform, no gradient, no shadow. Spell all text exactly as written. No other text, no barcode, no logos.
```
**El resto.** La referencia 1 es `poster-capital.png`.
```
Reference image 1 is the approved magazine cover overlay. Recreate it exactly: same layout, masthead typeface and size, navy band, headline typeface, size and position, empty name line and crest area, and the same chroma key green everywhere else. Change only the masthead to exactly "MASTHEAD" and the headline to exactly "HEADLINE". Spell all text exactly as written, with correct Spanish accents. No other text, no barcode, no logos.
```
| Archivo | Cabecera | Titular |
| --- | --- | --- |
| `poster-lex.png` | LEX | Los 30 abogados más prometedores de México |
| `poster-vital.png` | VITAL | La nueva generación de la medicina |
| `poster-espacio.png` | ESPACIO | La obra apenas comienza |

En ESPACIO, el sistema pone el nombre en la línea vacía, justo arriba del titular.

Para Editorial de moda y Poster de cine, en lugar de cabecera de revista, usen la misma base con estos cambios:
- **`poster-moda.png`:** sin cabecera arriba. La franja de abajo es marfil `#F5F0E6` con texto navy, y el titular dice exactamente **Generación 2026**.
- **`poster-cine.png`:** sin cabecera arriba. La franja de abajo es negra con el titular **Generación 2026** en letras grandes, como el título de una película, y una línea de créditos chica que diga exactamente **Una historia de esfuerzo, familia y sueños**.

### 4.3 Memory Booth: franja inferior

**Muestra 0: `memory-bar-h.png`.** Es la franja del formato horizontal: 1800 px de ancho y 12 % de alto.
```
A single wide horizontal caption band for the bottom of a family graduation photo, 21:9 canvas filled edge to edge: warm ivory (#F5F0E6) with a fine gold line along its top edge. In the center, the exact text "Generación 2026" in an elegant high-contrast classic serif typeface, deep navy (#12172B). On the right side, an empty area for a small crest. Flat design, front view. Spell the text exactly as written. No other text, no logos.
```
Para el formato cuadrado y el vertical, el sistema usa la misma franja recortada a lo ancho. Si se ve apretada, genera `memory-bar-v.png` con `memory-bar-h.png` como referencia 1 y este pedido: “same band, narrower proportions for a 1080 px wide vertical photo, text centered”.

### 4.4 Future Legacy: lámina

**Muestra 0: `legacy-frame.png` (4:5).**
```
Vertical 4:5 flat artwork of a luxury commemorative graduation print: warm ivory cotton paper (#F5F0E6) with a subtle paper texture, a fine double gold foil border with generous margins. A large gold oval ring in the center, filling about 45% of the height. Four smaller circular thin gold rings placed symmetrically, one toward each corner, all the same size, connected to the central oval by fine gold arcs with tiny star details, like a constellation. Inside the oval and inside the four circles, a perfectly flat solid chroma key green (#00B140), uniform, no gradient, no shadow. Leave an empty band at the top for a crest, a name and a career line, and an empty space beside each small circle for a caption. At the bottom center, the exact text "Tu historia apenas comienza" in a large elegant italic serif, deep navy (#12172B). Flat artwork only, no frame, no wall, no mockup. Spell the text exactly as written. No other text, no logos.
```
El sistema coloca el retrato central, los 4 medallones, el escudo, el nombre, la carrera y los textos de cada año de `hitos-por-carrera.json`.

---

## 5. Orden sugerido

1. Fondos: la muestra 0 (`bg-general`) y luego los otros 4.
2. Títulos y textos chicos en PSD, con la fuente (sección 1B).
3. Las otras muestras 0: botón principal, chip, tarjeta de experiencia, opción, conteo y marcos de los templates. Aprueba cada una y revisa que su texto salga exacto antes de seguir.
4. Botones (los 4 de Borregos), íconos de género, chips y opciones.
5. Tarjetas de experiencia, ya con las imágenes de ejemplo corregidas.
6. Guías, carga y tarjeta del QR.
7. Templates, probados con imágenes reales de `produccion.md`.
