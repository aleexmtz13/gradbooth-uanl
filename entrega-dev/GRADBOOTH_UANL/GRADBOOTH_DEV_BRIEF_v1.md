# 🎓 GRADBOOTH · EXPERIENCE (UANL) — Dev Brief Completo
## Tótem fotográfico interactivo con IA para graduaciones
### Versión 1.0 · 12 dic 2026 · migración a NUC de pruebas

> Misma lógica de sistema que **Sport Booth Borregos**: pantallas base en `/screen/`, overlays encima, botones colocados por su centro y un config JSON por pantalla. Cambian el estilo visual y el flujo (4 experiencias). **El motor es el mismo: face swap (inswapper) sobre templates ya diseñados**, y el texto lo pinta el sistema con coordenadas. No hay IA generativa en vivo.
>
> ⚠️ **Excepción, Memory Booth:** no usa face swap. Se recorta a las personas de la foto real y se componen sobre un fondo vacío. Todo lo de Memory Booth está en **`ANEXO_A_MEMORY_BOOTH_RECORTE.md`**, que manda sobre este brief.

---

## 📋 ÍNDICE

1. [Visión general](#1-visión-general)
2. [Estructura de la carpeta](#2-estructura-de-la-carpeta)
3. [Flujo de pantallas por experiencia](#3-flujo-de-pantallas-por-experiencia)
4. [Variables dinámicas](#4-variables-dinámicas)
5. [Pipeline de generación](#5-pipeline-de-generación)
6. [Layout de pantallas — coordenadas de overlays](#6-layout-de-pantallas--coordenadas-de-overlays)
7. [Animaciones e interacción](#7-animaciones-e-interacción)
8. [Tipografías](#8-tipografías)
9. [Entrega final — QR](#9-entrega-final--qr)
10. [Reglas absolutas](#10-reglas-absolutas)
11. [Pendientes](#11-pendientes)

---

## 1. Visión general

**GRADBOOTH · EXPERIENCE** es un tótem vertical táctil de 85" (1080×1920, cámara centrada arriba) donde el graduado y su familia eligen una experiencia, se toman una foto y descargan la pieza generada con un **código QR**.

- **Sin detección de cuerpo ni de movimiento:** la cámara solo toma fotos. Todo es por toque.
- **Sin impresión:** la entrega es solo digital, por QR.
- **4 experiencias** en el tótem:

| Experiencia | Qué entrega | Motor |
|---|---|---|
| **Grad Card** | Tarjeta coleccionable vertical 2:3 | Face swap sobre el modelo del template + texto por coordenadas |
| **Grad Poster** | Portada de revista / editorial / póster de cine, vertical 3:4 | Face swap sobre el modelo del template + texto por coordenadas |
| **Memory Booth** | Foto individual, de pareja o familiar | **Foto real recortada sobre fondo** (sin face swap) + pie de foto por coordenadas · ver Anexo A |
| **Future Legacy** | Lámina conmemorativa: retrato central + 4 medallones (años 5, 10, 15, 20) | Face swap en las 5 caras del template + texto por coordenadas |

Hay una 5ª pieza, **Yearbook Digital**, que no es pantalla. Cada sesión se registra (foto, nombre, carrera, generación) y el anuncio se arma después del evento.

### Diferencias contra Borregos

| | Borregos | **Gradbooth** |
|---|---|---|
| Generación | Face swap (inswapper) sobre bustos | **Igual: face swap (inswapper)**, pero sobre los templates completos de `/templates/` (el modelo ya viene vestido y en escena) |
| Selección | Formato + template | **Experiencia (mosaico 2×2)** + opciones según experiencia |
| Datos | Nombre, apellido, email | Género (al inicio, para todas), nombre, apellido, carrera, generación |
| Botones | 2 tamaños, 4 alturas | **1 solo tamaño (446×122)**, altura por pantalla en el config |
| QR | Encimado sobre la imagen | **Abajo, fuera de la imagen** |
| Pantallas | 8 | 11 bases (no todas se usan en cada experiencia) |

---

## 2. Estructura de la carpeta

```
GRADBOOTH_UANL/
  GRADBOOTH_DEV_BRIEF_v1.md         → este documento

  /screen/                           → 11 pantallas BASE (fondo + título + elementos fijos ya integrados)
    welcome-screen.png               → solo fondo (auditorio). Logo UANL, escudo y botón son overlays
    experience-screen.png            → ELIGE TU EXPERIENCIA + nombres de las 4 experiencias integrados
    name-screen.png                  → ESCRIBE TU NOMBRE + labels NOMBRE/APELLIDO + 2 campos
    career-screen.png                → ELIGE TU CARRERA + labels CARRERA / GENERACIÓN
    gender-screen.png                → ELIGE TU GÉNERO + labels GRADUADA / GRADUADO
    style-screen.png                 → ELIGE TU ESTILO (carrusel, Grad Poster)
    session-screen.png               → ELIGE TU SESIÓN (carrusel, Memory Booth)
    background-screen.png            → ELIGE TU FONDO (carrusel, Memory Booth)
    photo-screen.png                 → SONRÍE A LA CÁMARA + marco dorado con ventana CHROMA (#00B140 aprox.)
    loading-screen.png               → GENERANDO IMAGEN
    result-screen.png                → TU IMAGEN ESTÁ LISTA + texto "ESCANEA EL QR Y DESCÁRGALA"

  /final-screens/                    → las mismas 11 con overlays puestos (referencia visual, NO se usan en el sistema)

  /elements/
    /buttons/                        → @2x, con 20 px de margen simétrico: el centro del PNG = centro del botón
      start-button.png               → INICIAR
      next-button.png                → SIGUIENTE
      photo-button.png               → TOMAR FOTO
      home-button.png                → HOME (invertido marfil)
    /titles/                         → títulos sueltos con alpha (1030×210, posición x30 y70) por si se requieren aparte
    /labels/                         → etiquetas sueltas con alpha (por ejemplo, las del carrusel: REVISTA, MODA, CINE…)
    /tiles/
      tile-career-off/on.png         → tile de carrera 445×160 (+30 px de margen para el glow). Texto lo pinta el sistema
      tile-generation-off/on.png     → tile de generación 290×160 (+30 px de margen)
      gender-graduada-off/on.png     → tarjeta de género 470×620 con pictograma
      gender-graduado-off/on.png
      exp-grad-card.png …            → previews del mosaico 448×540 (4)
      exp-selected-frame.png         → marco dorado + glow de seleccionado (448×540 + 60 px de margen por lado)
    /options/                        → previews del carrusel 667×827, con variantes -f / -m (falta CAMPUS -f/-m: usa el archivo sin sufijo)
      style-revista / style-moda / style-cine
      session-individual / session-pareja / session-familia
      background-escudo / background-campus / background-estudio
    logo-gradbooth.png               → escudo GRADBOOTH EXPERIENCE con birrete (bienvenida)
    logo-uanl-blanco.png             → logo UANL blanco (bienvenida, arriba)
    ad-loading-screen.png            → anuncio para la pantalla de carga (Feria Laboral UANL)
    loading-bar-track.png            → 283×48
    loading-bar-fill.png             → 270×36 (se recorta al % de progreso)
    qr-card.png                      → tarjeta blanca 244×244 detrás del QR
    camera-mask.png                  → máscara 1080×1920: blanco = donde se ve el feed de cámara

  /fonts/
    Dasport-demo-Regular.otf         → títulos, botones y labels de pantallas (⚠️ demo, ver 8)
    Montserrat-Bold.ttf              → texto tecleado, tiles de carrera/generación, porcentaje
    Oswald-Bold.ttf                  → números (cuenta regresiva)
    SourceSerifPro-Regular/Semibold/Bold.ttf → texto de los templates (Card, Legacy, Memory, titular revista)
    PlayfairDisplay-Bold.ttf         → cabeceras de revista (CAPITAL / LEX / VITAL / ESPACIO)
    TheanoDidot-Regular.ttf          → cabecera AURA (moda)
    Cinzel-Bold.ttf                  → nombre en póster de cine
    CormorantGaramond-MediumItalic.ttf → frase del póster de cine
    EBGaramond12-Italic.ttf          → frase final de Future Legacy
    DMSans-Regular/Medium/Bold.ttf   → firmas y créditos de los templates
    /licencias/                      → licencias SIL OFL de cada familia

  /templates/                        → BASES LIMPIAS por experiencia (sin texto de personalización). -f = graduada, -m = graduado.
                                       Cada base trae un MODELO: a ese modelo se le hace face swap con la cara del usuario (ver 5).
                                       El texto lo pinta el sistema con /layout/text-zones.json (ver 8.1)
    /grad-card/
      grad-card-f.png / -m.png       → tarjeta 2:3
    /grad-poster/
      revista-f.png / -m.png         → estilo REVISTA (cabecera CAPITAL / LEX / VITAL / ESPACIO según carrera)
      moda-f.png / -m.png            → estilo MODA (cabecera AURA)
      cine-f.png / -m.png            → estilo CINE
    /future-legacy/
      future-legacy-f.png / -m.png   → lámina conmemorativa (retrato + 4 medallones), versión Derecho (referencia)
      {carrera}-f.png / -m.png        → una lámina por carrera × género; los 4 medallones muestran los hitos de esa carrera (ej. ing-aeronautica-m.png). Llave = `carrera`
    /memory-booth/                   → ⚠️ cambia según Anexo A: pasan a ser FONDOS VACÍOS (/fondos/escudo|campus|estudio-h|v.png). Los templates actuales con modelos (horizontal-familia, vertical-individual, vertical-pareja -f/-m) quedan solo como referencia de look
    /_referencia-demo/               → ejemplos terminados CON texto (referencia de look, NO se usan en el sistema); /genero/ trae las versiones mujer/hombre con el mismo nombre de experiencia

  /generation/
    /prompts/produccion.md           → prompts con los que se pueden generar MÁS templates (no los usa el sistema en vivo)
    /prompts/demo-gemini.md          → prompts de los ejemplos terminados (referencia)
    /prompts/totem-pantallas.md      → specs de producción de pantallas y assets
    /prompts/assets-genero.md        → prompts de previews mujer/hombre (modelo 0 por categoría)
    /data/hitos-por-carrera.json     → hitos de Future Legacy por carrera (título m/f + escena)
    /references/                     → logo UANL para usar como referencia en prompts

  /layout/
    00_HOJA_GRADBOOTH.png            → hoja de coordenadas de overlays (como la de Borregos)
    01_MAQUETAS_GRADBOOTH.png        → las 11 finales en una hoja
    02_BASES_GRADBOOTH.png           → las 11 bases en una hoja
    03_ZONAS_TEXTO.jpg               → cajas de texto de cada template dibujadas sobre su base
    04_FUENTES_MOCKUPS.jpg           → todas las piezas ya montadas con las fuentes finales
    layout-gradbooth.json            → config de coordenadas de pantallas (sección 6)
    text-zones.json                  → config de textos de los templates: zonas, fuentes, tamaños y rutas de bases (sección 8.1)
    /_referencia-textos/             → solo referencia visual, NO se usan en el sistema
      /mockups/                      → cada pieza montada a tamaño completo
      /prueba-michelle-alejandro/    → prueba con datos reales: Michelle Cortés (Derecho) y Alejandro Martes (Negocios), 16 piezas + 2 hojas

  /video-referencia/                 → recorrido simulado de cada experiencia (1080×1920)
    gradbooth-demo.mp4 (Grad Card) · -poster · -memory · -legacy
```

Mapeo de llaves del JSON → archivo de pantalla: `welcome`→welcome · `experiencia`→experience · `name`→name · `carrera`→career · `genero`→gender · `carrusel`→style/session/background · `photo`→photo · `loading`→loading · `result`→result.

---

## 3. Flujo de pantallas por experiencia

Todas empiezan en **Bienvenida → Género → Experiencia** y terminan en **Foto → Carga → Resultado → (HOME) Bienvenida**.

| Experiencia | Pantallas intermedias |
|---|---|
| **Grad Card** | Nombre → Carrera |
| **Grad Poster** | Estilo (carrusel) → Nombre → Carrera |
| **Memory Booth** | Sesión (carrusel) → Fondo (carrusel) |
| **Future Legacy** | Nombre → Carrera |

| # | Pantalla | Base | Input | Overlays |
|---|---|---|---|---|
| 1 | Bienvenida | `welcome-screen.png` | Toca INICIAR | logo UANL, escudo con latido, `start-button` |
| 2 | Género *(todas)* | `gender-screen.png` | Graduada / Graduado | 2 tarjetas on/off, `next-button` |
| 3 | Experiencia | `experience-screen.png` | Toca 1 de 4 | 4 previews **según género**, marco de seleccionado, `next-button` (aparece al seleccionar) |
| 4 | Nombre | `name-screen.png` | Nombre + apellido (teclado en pantalla) | texto tecleado, cursor, `next-button` |
| 5 | Carrera | `career-screen.png` | 1 carrera + 1 generación | 9 tiles de carrera (3×3) + 3 de generación, `next-button` |
| 6 | Estilo *(solo Poster)* | `style-screen.png` | Desliza y elige | carrusel **según género** + label, `next-button` |
| 7 | Sesión *(solo Memory)* | `session-screen.png` | Individual / Pareja / Familia | carrusel **según género** + label, `next-button` |
| 8 | Fondo *(solo Memory)* | `background-screen.png` | Escudo / Campus / Estudio | carrusel **según género** + label, `next-button` |
| 9 | Foto | `photo-screen.png` | TOMAR FOTO → 3-2-1 → flash | feed de cámara (máscara), cuenta regresiva, `photo-button` |
| 10 | Carga | `loading-screen.png` | — | anuncio, barra de progreso con % |
| 11 | Resultado | `result-screen.png` | HOME | imagen final, QR, `home-button` |

- Botón SIGUIENTE deshabilitado (o no visible) hasta que haya selección o texto válido.
- **Variantes por género:** desde la pantalla 3, toda preview se busca primero con sufijo `-f` (graduada) o `-m` (graduado): `exp-grad-card-m.png`, `style-moda-f.png`, `session-pareja-m.png`… Si la variante todavía no existe, se usa el archivo sin sufijo. Prompts de las variantes en `/generation/prompts/assets-genero.md`.
- Timeout de inactividad sugerido: 60 s → regresa a Bienvenida (confirmar).

---

## 4. Variables dinámicas

| Variable | Pantalla | Valores | Uso |
|---|---|---|---|
| `experiencia` | 3 | `card` \| `poster` \| `memory` \| `legacy` | Define el flujo y el pipeline |
| `nombre`, `apellido` | 4 | texto libre | Lo pinta el **template** (no la IA). Respetar acentos y Ñ |
| `carrera` | 5 | Las 9 de FIME: `ing-mecanica-electrica` \| `ing-mecanica-administracion` \| `ing-mecanica-admin-empresarial-dual` \| `ing-mecatronica` \| `ing-biomedica` \| `ing-manufactura` \| `ing-materiales` \| `ing-aeronautica` \| `ing-automatizacion-sistemas-inteligentes` (lista en `carreras_activas` de `hitos-por-carrera.json`) | Nombre completo en el template (`nombres[carrera].nombre`), nombre corto en el tile (`nombres[carrera].corto`), **elige el template de Legacy** `{carrera}-{genero}.png`, títulos de hitos |
| `generacion` | 5 | `2025` \| `2026` \| `2027` | Texto del template |
| `genero` | 2 | `f` \| `m` | Previews del mosaico y carruseles (`-f`/`-m`), títulos de hitos en femenino/masculino (Legacy), **elige el template `-f` / `-m`** |
| `estilo` | 6 | `revista` \| `moda` \| `cine` | Elige el template de Grad Poster (`revista-f.png`, `cine-m.png`…) |
| `sesion` | 7 | `individual` \| `pareja` \| `familia` | Escala del grupo y texto del pie de Memory Booth (Anexo A) |
| `fondo` | 8 | `escudo` \| `campus` \| `estudio` | Elige el fondo vacío de Memory Booth (Anexo A) |
| `foto_usuario` | 9 | imagen | **Cara(s) fuente del face swap** + registro para Yearbook |

Carreras: Facultad de Ingeniería Mecánica y Eléctrica (FIME, UANL). Los títulos de hitos traen variante por género en `hitos-por-carrera.json`. Las carreras anteriores (Derecho, Medicina…) siguen en el JSON solo como referencia.

---

## 5. Pipeline de generación — face swap sobre template

**Misma técnica que Borregos y ALTEA.** Los templates de `/templates/` ya son la pieza terminada: un modelo vestido, en su escena, con la luz y el arte finales, pero sin textos de personalización. En vivo solo pasan dos cosas: **se le cambia la cara al modelo por la del usuario** y **se pinta el texto en las coordenadas del diseño elegido**. No se genera ninguna imagen con IA durante el evento (los prompts de `/generation/prompts/` solo sirven para producir más templates o assets antes del evento).

1. **Captura** (Pantalla 9). Se guarda la foto completa de la cámara a máxima resolución, no solo lo visible en la ventana.
   - Se corre el detector de caras (insightface). Si no encuentra cara: mensaje "No te vimos bien, intenta de nuevo" y se regresa a Foto (sugerido).
2. **Selección del template** con `experiencia` + `estilo` / `sesion` + `genero`. La ruta exacta está en `text-zones.json → bases` (por ejemplo `templates/grad-poster/cine-f.png`).
3. **Face swap** (insightface `buffalo_l` para detectar + `inswapper_128` para cambiar):
   - **Fuente:** la cara de la foto del usuario.
   - **Destino:** la cara del modelo en el template. Conviene **precalcular y guardar la caja de cada cara de cada template** (zonas de cara, ver pendientes) para no detectar en vivo y saber cuál es cuál.
   - **Restauración:** inswapper trabaja a 128 px y los templates son grandes, así que después del swap se pasa un restaurador de cara (GFPGAN o CodeFormer) solo sobre la zona de la cara, para que quede nítida y con el grano del template.
   - Por experiencia:

   | Experiencia | Caras en el template | Regla |
   |---|---|---|
   | Grad Card | 1 | La cara más grande de la foto → modelo |
   | Grad Poster (revista, moda, cine) | 1 | La cara más grande de la foto → modelo |
   | Future Legacy | 5 (retrato central + 4 medallones) | La **misma** cara del usuario en las 5 |
   | Memory Booth (todas las sesiones) | — | **Sin face swap:** recorte de personas + composición sobre fondo, ver Anexo A |

4. **Texto por coordenadas** sobre el resultado del swap: nombre, carrera, generación, cabecera de revista, hitos y pies de foto con las zonas, fuentes y tamaños de `/layout/text-zones.json` (sección 8.1). El texto va **después** del swap para que quede encima y nítido. Nunca se escribe texto dentro de la imagen.
5. **Export**, subida a storage y QR (sección 9).
6. **Registro para Yearbook:** foto original, nombre, carrera y generación de cada sesión.

⚠️ El face swap tarda pocos segundos. La pantalla de Carga (anuncio) debe quedarse un **mínimo de 6 a 8 s** aunque el resultado ya esté listo, para que el anuncio se vea (sugerido). La barra puede ser una animación que llega a 100 % al terminar.

---

## 6. Layout de pantallas — coordenadas de overlays

- **Lienzo: 1080×1920.** En 4K (2160×3840), multiplicar todo **×2**. Los PNG de botones ya vienen a @2x.
- Formato: `x, y` (esquina superior izquierda) · `w×h` · centro. **Botones y elementos centrados se colocan por su centro.**
- **Botón único: 446×122** visible (en el PNG @2x: 892×244 + 20 px de margen por lado = 932×284).
- Todo va centrado en x = 540, salvo el mosaico, los tiles, el género y el bloque QR/HOME.
- Config completo: `/layout/layout-gradbooth.json`. Referencia visual: `/layout/00_HOJA_GRADBOOTH.png`.

**1 · Bienvenida**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Logo UANL blanco | 350, 70 | 380×160 (contain) | 540, 150 |
| Escudo GRADBOOTH (latido) | — | 826 de ancho (contain) | 540, 800 |
| INICIAR | — | 446×122 | 540, 1400 |

**2 · Género** → ver bloque *5 · Género* (mismas coordenadas; solo cambia su orden en el flujo).

**3 · Experiencia (mosaico 2×2)**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Grad Card | 82, 340 | 448×540 | 306, 610 |
| Grad Poster | 550, 340 | 448×540 | 774, 610 |
| Memory Booth | 82, 990 | 448×540 | 306, 1260 |
| Future Legacy | 550, 990 | 448×540 | 774, 1260 |
| SIGUIENTE | — | 446×122 | 540, 1720 |
- Labels integrados en la base, centrados en y 920 (fila 1) y y 1570 (fila 2).
- Seleccionado: `exp-selected-frame.png` (borde 6 px #E3A72F + glow), colocado en (x − 60, y − 60).

**3 · Nombre**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Campo NOMBRE (en la base) | 82, 530 | 916×120 | 540, 590 |
| Campo APELLIDO (en la base) | 82, 830 | 916×120 | 540, 890 |
| SIGUIENTE | — | 446×122 | 540, 1281 |
- Texto tecleado: Montserrat Bold 54 px, marfil #F5F0E6, x = 110, centrado vertical en el campo. Cursor dorado de 4 px.
- Se dejó la misma altura que Borregos (y 1281) para dejar espacio al teclado en pantalla.

**4 · Carrera**
| Elemento | x, y | w×h | Notas |
|---|---|---|---|
| Tiles de carrera | 82, 430 | 290×160 c/u | 3 columnas (x 82, 395, 708), 3 filas (y 430, 614, 798), gap 23–24. Usa el PNG de tile de generación (290×160) |
| Tiles de generación | 82, 1110 | 290×160 c/u | 3 columnas (x 82, 395, 708) |
| SIGUIENTE | — | 446×122 | centro 540, 1470 |
- Texto del tile: Montserrat Bold, 30 px en 2 líneas, interlineado 1.15, padding lateral 18 px (carrera, nombre corto) y 58 px (generación), centrado. Marfil cuando está apagado y navy #12172B sobre dorado cuando está seleccionado.
- PNG de tile con 30 px de margen: colocarlos en (x − 30, y − 30).

**5 · Género** *(es la pantalla 2 del flujo)*
| Elemento | x, y | w×h |
|---|---|---|
| Graduada | 61, 460 | 470×620 |
| Graduado | 549, 460 | 470×620 |
| SIGUIENTE | centro 540, 1438 | 446×122 |
- Labels integrados en la base (y 1150). Estados: `gender-*-on.png` y `gender-*-off.png`.

**6–8 · Carrusel (estilo · sesión · fondo)**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Opción activa (glow dorado) | 206, 546 | 667×827 | 540, 960 |
| Siguiente asomada (escala 0.53, se corta en x 1080) | 903, 740 | 354×440 | — |
| Label de la opción | — | `/elements/labels/` | 540, 1430 |
| SIGUIENTE | — | 446×122 | 540, 1560 |
- Transición entre opciones: desplazamiento horizontal de 540 px por opción, con escala de 1 → 0.53. Swipe y tap en la asomada.

**9 · Foto**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Feed de cámara (ventana del marco) | 215, 337 | 650×1203 | 540, 938 |
| Cuenta regresiva | — | Oswald Bold 455 px, marfil al 80 %, contorno navy | 540, 878 |
| TOMAR FOTO (dentro del marco, abajo) | — | 446×122 | 540, 1435 |
- La ventana es chroma verde en la base: usar `camera-mask.png` para recortar el feed (object-fit: cover). Proporción ≈ 0.54 (casi 9:16).
- El botón queda **encima del feed**. Se oculta durante la cuenta regresiva y el flash. Flash blanco de 0.3 s.

**10 · Carga**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Panel del anuncio (navy al 80 %, borde dorado) | 73, 376 | 935×1169 | 540, 960 |
| Anuncio (`ad-loading-screen.png`, contain) | 89, 392 | 903×1137 | — |
| Texto % | — | Montserrat Bold 32 px | 540, 1610 |
| Track | 398, 1640 | 283×48 | — |
| Fill | 405, 1646 | 270 × progreso, 36 | anclado a la izquierda |

**11 · Resultado**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Imagen final (contain, borde marfil de 6 px) | 90, 330 | 900×1070 | 540, 865 |
| Tarjeta blanca del QR | 138, 1448 | 244×244 | 260, 1570 |
| QR (con zona de silencio) | 152, 1462 | 216×216 | 260, 1570 |
| "ESCANEA EL QR / Y DESCÁRGALA" (en la base) | — | — | 712, 1468 / 1536 |
| HOME (invertido) | — | 446×122 | 712, 1650 |
- **El QR ya no tapa la imagen.** Funciona igual para las proporciones 2:3, 3:4 y 3:2 porque la imagen va en contain dentro de la caja.

---

## 7. Animaciones e interacción

| Elemento | Animación |
|---|---|
| Escudo de bienvenida | **Latido doble** en loop de 1.2 s: escala 1 → 1.055 (t 0.10 s) → 1 → 1.035 (t 0.32 s) → 1 |
| Cambio de pantalla | Crossfade de 0.35 s |
| Tap | Feedback de onda blanca; el botón baja 4 px al presionarse (sugerido) |
| Selección (mosaico, tiles, género) | Cambio inmediato a estado `on` |
| Carrusel | Easing ease-out de 0.6 s |
| Cuenta regresiva | Cada número entra a escala 1.25 y baja a 0.9 en 1 s |
| Barra de carga | Fill animado con easing |
| Resultado | Fade in de 0.8 s |

Los videos de `/video-referencia/` muestran tiempos y transiciones de cada experiencia.

---

## 8. Tipografías

| Uso | Fuente | Notas |
|---|---|---|
| Títulos, botones, labels | **Dasport** | ⚠️ Archivo **demo**: no trae acentos, Ñ ni números. En los PNG los acentos están dibujados a mano. **Comprar la licencia completa** antes de producción |
| Texto tecleado, tiles, % | Montserrat Bold | OFL |
| Cuenta regresiva | Oswald Bold | OFL (Dasport demo no tiene números) |

Estilo de título: relleno marfil #F5F0E6, filete interior dorado #E3A72F de 2 px, contorno navy #12172B de 9 px y sombra dura #070A14 (9, 11). Paleta: navy #12172B, navy 2 #1E2542, marfil #F5F0E6, dorado #E3A72F.

### 8.1 Texto personalizado de los resultados (templates)

La IA **nunca** escribe nombres ni datos: el template pinta el texto sobre la base limpia de `/templates/<experiencia>/` con las zonas de `/layout/text-zones.json` (coordenadas normalizadas 0–1, tamaño como fracción del alto, *shrink-to-fit* hasta `min_size`, número de líneas, interlineado `line_height` (múltiplo del tamaño; el titular de revista usa 1.05), color, mayúsculas, sombra/degradado). Cada zona indica `font` + `weight`, que se resuelven con el bloque `fonts` del JSON al archivo en `/fonts`.

| Pieza | Fuente | Archivo |
|---|---|---|
| Grad Card (nombre, carrera, generación) | Source Serif Pro Semibold | `SourceSerifPro-Semibold.ttf` |
| Revista: cabecera CAPITAL / LEX / VITAL / ESPACIO | Playfair Display Bold | `PlayfairDisplay-Bold.ttf` |
| Revista: titular | Source Serif Pro Semibold | `SourceSerifPro-Semibold.ttf` |
| Moda: cabecera AURA | Theano Didot | `TheanoDidot-Regular.ttf` |
| Cine: nombre | Cinzel Bold, degradado #FFFFFF→#CFC6B4 + sombra | `Cinzel-Bold.ttf` |
| Cine: “Su historia apenas comienza” | Cormorant Garamond Medium Italic | `CormorantGaramond-MediumItalic.ttf` |
| Future Legacy: nombre y carrera | Source Serif Pro Regular | `SourceSerifPro-Regular.ttf` |
| Future Legacy: hitos (2 líneas) | Source Serif Pro Semibold | `SourceSerifPro-Semibold.ttf` |
| Future Legacy: “Tu historia apenas comienza” | EB Garamond Italic | `EBGaramond12-Italic.ttf` |
| Memory Booth: pie de foto | Source Serif Pro Regular | `SourceSerifPro-Regular.ttf` |
| Firmas, créditos, edición | DM Sans Regular / Medium / Bold | `DMSans-*.ttf` |

Todas tienen licencia **SIL OFL** (uso comercial libre). Se descargaron de FontSpace y sus licencias están en `/fonts/licencias/`. En `/layout/04_FUENTES_MOCKUPS.jpg` y `/layout/_referencia-textos/` se ve cada pieza ya montada; úsenlos como referencia visual del resultado esperado.

Reglas: las cabeceras de revista y AURA van **detrás de la persona** (la cabeza tapa parte del título, como en las revistas). Como el modelo del template no se mueve, basta con una **máscara fija del modelo por template** (precalculada una vez, ver pendientes): orden de capas = template con face swap → cabecera → modelo recortado con la máscara → demás textos. Los 4 hitos de Future Legacy comparten `group: "hitos"`: cada uno se ajusta y luego todos usan el tamaño más chico, para que se vean parejos. El pie dorado de Memory Booth vertical lleva un halo claro suave (glow blanco 50 %, 6 px) para leerse sobre toga o traje oscuro. Prueba completa con datos reales en `/layout/_referencia-textos/prueba-michelle-alejandro/`. En Memory Booth horizontal se pone primero la capa `degradado` (negro al 45 % en el 20 % inferior) para que el pie se lea.

---

## 9. Entrega final — QR

- Imagen final → storage público → URL → QR en Pantalla 11.
- **Sin WhatsApp ni correo:** solo QR.
- Memory Booth: cada sesión entrega los 3 formatos (3:2, 1:1, 9:16) y el QR abre una página con las 3 descargas (Anexo A, sección 2).
- Future Legacy se entrega en alta resolución para imprimir y enmarcar.
- ⚠️ Pendiente: vida del link, página intermedia vs. descarga directa, y aviso de privacidad (los datos se guardan para el Yearbook).

---

## 10. Reglas absolutas

1. **Nombres, carreras y generaciones los pinta el template, nunca la IA.**
2. **Motor = face swap sobre template.** En vivo solo se cambia la cara del modelo y se pinta el texto. No se genera ni se regenera ninguna imagen con IA durante el evento.
3. **Sin marcas de terceros:** las revistas son ficticias (LEX, VITAL, ESPACIO, CAPITAL). Nada de Panini, Forbes ni similares.
4. **Logo UANL:** usar siempre el archivo oficial, compuesto por script. No pedirle a la IA que lo dibuje porque lo deforma.
5. **Cargo correcto:** "Presidente/Presidenta del Tribunal Superior de Justicia".
6. **Story de Instagram en vertical (9:16).**
7. **Los prompts son solo para producir templates y assets antes del evento** (en inglés, sin texto en la imagen). Los textos visibles van en español y los pinta el sistema.
8. **Personalización con marca o patrocinador:** opcional, solo si el cliente lo pide. En este build la única pieza de patrocinio es el anuncio de la pantalla de carga.

---

## 11. Pendientes

- [ ] **Memory Booth:** pendientes propios en el Anexo A, sección 11 (fondos vacíos, guía de encuadre, página de descarga, modelo de recorte).

- [x] **Bases de templates** de las 4 experiencias en `/templates/<experiencia>/` (-f / -m) + zonas de texto y fuentes en `/layout/text-zones.json`.
- [ ] **Zonas de cara** de cada template: caja de cada cara del modelo (1 en Card y Poster, 5 en Legacy; Memory Booth no lleva face swap) para el face swap, en un `face-zones.json` junto a `text-zones.json`. Más la **máscara del modelo** de los templates de revista y moda (`revista-f-mask.png`…) para que la cabeza quede encima de la cabecera.
- [x] **Future Legacy por carrera:** 1 template por carrera × género en `/templates/future-legacy/` (9 carreras de FIME). Revisar en la carpeta que estén las 18.
- [ ] **Grad Card y Grad Poster por carrera:** el vestuario de Grad Card y la cabecera de revista (CAPITAL / LEX / VITAL / ESPACIO) son de otras carreras. Definir cabecera de revista para Ingeniería.
- [x] **Previews por género** (`/elements/tiles/` y `/elements/options/`): variantes -f / -m listas para las 4 experiencias y 8 de 9 opciones de carrusel.
- [ ] **CAMPUS -f / -m** (prompts 4.3 y 4.4): requiere foto real del campus de la institución. Mientras tanto se usa `background-campus.png` sin sufijo.
- [ ] Licencia completa de **Dasport** (con acentos y números).
- [x] Lista de carreras: las 9 de FIME. [ ] Confirmar generaciones con la UANL.
- [ ] Banco de fotos del campus para el fondo CAMPUS de Memory Booth.
- [ ] Teclado en pantalla: confirmar si es del sistema o propio (el config deja la zona de y 1350 hacia abajo libre en Nombre).
- [ ] Definir timeout de inactividad, vida del QR y aviso de privacidad.
- [ ] Barra de sponsors o cintas inferiores: no hay en este build. Si el cliente quiere patrocinador, definir el asset y la zona (en Borregos era 0,1836 → 1080,1920).
