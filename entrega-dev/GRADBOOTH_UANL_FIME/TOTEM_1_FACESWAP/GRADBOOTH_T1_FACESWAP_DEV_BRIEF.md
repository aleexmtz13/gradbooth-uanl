# 🎓 GRADBOOTH · EXPERIENCE (UANL · FIME) — TÓTEM 1 · FACE SWAP
## Dev Brief · Tótem fotográfico con face swap sobre templates
### Versión 2.0 · 18 dic 2026 · reemplaza a `GRADBOOTH_DEV_BRIEF_v1.md` para este tótem

> **Este tótem tiene 3 experiencias: Grad Card, Grad Poster y Future Legacy.** No tiene Memory Booth (fotos de pareja o familia): eso vive solo en el **Tótem 2** (carpeta `TOTEM_2_IA`).
>
> Misma lógica de sistema que **Sport Booth Borregos**: pantallas base en `/screen/`, overlays encima, botones colocados por su centro y un config JSON por pantalla. **El motor es face swap (inswapper) sobre templates ya diseñados**; el texto lo pinta el sistema con coordenadas. **No hay IA generativa en vivo.**
>
> **Solo carreras de ingeniería (FIME).** Todo lo de otras carreras (Derecho, Medicina, Negocios…) se quitó de esta carpeta para no mezclar.

---

## 📋 ÍNDICE

1. Visión general
2. Estructura de la carpeta
3. Flujo de pantallas
4. Variables dinámicas
5. Pipeline de generación (face swap)
6. Layout de pantallas — coordenadas de overlays
7. Animaciones e interacción
8. Tipografías y texto de los resultados
9. Entrega final — QR
10. Reglas absolutas
11. Criterios de aceptación
12. Pendientes

---

## 1. Visión general

Tótem vertical táctil de 85" (1080×1920, cámara centrada arriba). El graduado elige una experiencia, se toma una foto **individual** y descarga la pieza con un **código QR**.

- **Sin detección de cuerpo ni de movimiento:** la cámara solo toma fotos. Todo es por toque.
- **Sin impresión:** entrega solo digital por QR.
- **Una sola persona por foto.** Si en la foto salen varias, se usa la cara más grande (sección 5).

| Experiencia | Qué entrega | Motor |
|---|---|---|
| **Grad Card** | Tarjeta coleccionable vertical 2:3 | Face swap sobre el modelo del template + texto por coordenadas |
| **Grad Poster** | Portada de revista (INGENIO) / editorial de moda (AURA) / póster de cine, vertical | Face swap sobre el modelo del template + texto por coordenadas |
| **Future Legacy** | Lámina conmemorativa: retrato central + 4 medallones (años 5, 10, 15, 20) de **su ingeniería** | Face swap en las 5 caras del template + texto por coordenadas |

Cada sesión se registra (foto original, nombre, carrera, generación) para el **Yearbook Digital**, que se arma después del evento.

---

## 2. Estructura de la carpeta

```
TOTEM_1_FACESWAP/
  GRADBOOTH_T1_FACESWAP_DEV_BRIEF.md → este documento

  /screen/                           → 9 pantallas BASE (fondo + título + labels fijos ya integrados)
    welcome-screen.png               → solo fondo (auditorio). Logo UANL, escudo y botón son overlays
    gender-screen.png                → ELIGE TU GÉNERO + labels GRADUADA / GRADUADO
    experience-screen.png            → ELIGE TU EXPERIENCIA con 3 labels: GRAD CARD y GRAD POSTER arriba, FUTURE LEGACY centrado abajo
    name-screen.png                  → ESCRIBE TU NOMBRE + labels NOMBRE/APELLIDO + 2 campos
    career-screen.png                → ELIGE TU CARRERA + labels CARRERA / GENERACIÓN
    style-screen.png                 → ELIGE TU ESTILO (carrusel, solo Grad Poster)
    photo-screen.png                 → SONRÍE A LA CÁMARA + marco dorado con ventana CHROMA
    loading-screen.png               → GENERANDO IMAGEN
    result-screen.png                → TU IMAGEN ESTÁ LISTA + "ESCANEA EL QR Y DESCÁRGALA"

  /final-screens/                    → las mismas 9 con overlays puestos (referencia visual, NO se usan en el sistema)

  /elements/
    /buttons/                        → start / next / photo / home (@2x, 20 px de margen: centro del PNG = centro del botón)
    /titles/                         → títulos sueltos con alpha
    /labels/                         → etiquetas sueltas (REVISTA, MODA, CINE, GRAD CARD…)
    /tiles/
      tile-career-off/on.png, tile-generation-off/on.png
      gender-graduada-off/on.png, gender-graduado-off/on.png
      exp-grad-card(-f|-m).png, exp-grad-poster(-f|-m).png, exp-future-legacy(-f|-m).png → previews del mosaico (ya con textos de ingeniería)
      exp-selected-frame.png
    /options/                        → previews del carrusel de estilo: style-revista / style-moda / style-cine (-f / -m)
    logo-gradbooth.png, logo-uanl-blanco.png, ad-loading-screen.png
    loading-bar-track.png, loading-bar-fill.png, qr-card.png, camera-mask.png

  /fonts/                            → todas las fuentes + /licencias/ (SIL OFL), Dasport demo (ver 8)

  /templates/                        → BASES LIMPIAS (sin texto de personalización), YA AL TAMAÑO EXACTO del canvas de text-zones.json
    /grad-card/grad-card-f.png | -m.png          → 832×1248
    /grad-poster/revista-f|m.png                 → 896×1200 (cabecera INGENIO)
    /grad-poster/moda-f|m.png                    → 895×1120 (cabecera AURA)
    /grad-poster/cine-f|m.png                    → 895×1120
    /future-legacy/{carrera}-f|m.png             → 895×1120 · 9 ingenierías × 2 géneros = 18 láminas

  /layout/
    layout-gradbooth.json            → coordenadas de pantallas (sección 6)
    text-zones.json                  → zonas, fuentes y tamaños del texto de cada template (sección 8)
    /referencia-mockups/             → cada pieza ya montada con texto de ingeniería (solo referencia visual)

  /data/
    carreras-fime.json               → las 9 ingenierías: nombre, nombre corto, hitos de Future Legacy (m/f), revista INGENIO, generaciones

  /generation/references/            → logo y escudo UANL oficiales (para producir más templates antes del evento)
  /video-referencia/                 → recorrido simulado de Grad Card, Grad Poster y Future Legacy
```

---

## 3. Flujo de pantallas

Todas empiezan en **Bienvenida → Género → Experiencia** y terminan en **Foto → Carga → Resultado → (HOME) Bienvenida**.

| Experiencia | Pantallas intermedias |
|---|---|
| **Grad Card** | Nombre → Carrera |
| **Grad Poster** | Estilo (carrusel) → Nombre → Carrera |
| **Future Legacy** | Nombre → Carrera |

| # | Pantalla | Base | Input | Overlays |
|---|---|---|---|---|
| 1 | Bienvenida | `welcome-screen.png` | INICIAR | logo UANL, escudo con latido, `start-button` |
| 2 | Género | `gender-screen.png` | Graduada / Graduado | 2 tarjetas on/off, `next-button` |
| 3 | Experiencia | `experience-screen.png` | 1 de 3 | 3 previews **según género**, marco de seleccionado, `next-button` |
| 4 | Estilo *(solo Poster)* | `style-screen.png` | Revista / Moda / Cine | carrusel según género + label, `next-button` |
| 5 | Nombre | `name-screen.png` | Nombre + apellido | texto tecleado, cursor, `next-button` |
| 6 | Carrera | `career-screen.png` | 1 de 9 ingenierías + 1 generación | 9 tiles (3×3) + 3 de generación, `next-button` |
| 7 | Foto | `photo-screen.png` | TOMAR FOTO → 3-2-1 → flash | feed de cámara (máscara), cuenta regresiva, `photo-button` |
| 8 | Carga | `loading-screen.png` | — | anuncio, barra con % |
| 9 | Resultado | `result-screen.png` | HOME | imagen final, QR, `home-button` |

- SIGUIENTE deshabilitado hasta que haya selección o texto válido.
- **Variantes por género:** desde la pantalla 3, toda preview se busca primero con sufijo `-f` / `-m`; si no existe, se usa el archivo sin sufijo.
- Timeout de inactividad sugerido: 60 s → regresa a Bienvenida.

---

## 4. Variables dinámicas

| Variable | Pantalla | Valores | Uso |
|---|---|---|---|
| `genero` | 2 | `f` \| `m` | Previews `-f`/`-m`, **elige el template `-f`/`-m`**, títulos de hitos en femenino/masculino |
| `experiencia` | 3 | `card` \| `poster` \| `legacy` | Flujo y pipeline |
| `estilo` | 4 | `revista` \| `moda` \| `cine` | Template de Grad Poster |
| `nombre`, `apellido` | 5 | texto libre (máx. 22 caracteres c/u) | Lo pinta el **template**. Respetar acentos y Ñ. Capitalizar cada palabra |
| `carrera` | 6 | `ing-mecanica-electrica` \| `ing-mecanica-administracion` \| `ing-mecanica-admin-empresarial-dual` \| `ing-mecatronica` \| `ing-biomedica` \| `ing-manufactura` \| `ing-materiales` \| `ing-aeronautica` \| `ing-automatizacion-sistemas-inteligentes` | `nombres[carrera].nombre` en el template, `nombres[carrera].corto` en el tile, **elige la lámina de Legacy** `{carrera}-{genero}.png`, hitos |
| `anio` | 6 | `2025` \| `2026` \| `2027` | "Generación {anio}" |
| `foto_usuario` | 7 | imagen | Cara fuente del face swap + registro para Yearbook |

Constantes de este tótem (en `data/carreras-fime.json`):
- `{titulo}` = **Ing.** para todas las carreras y ambos géneros (Grad Card: "Ing. María González").
- `{revista}` = **INGENIO** y `{titular_revista}` = "La generación que va / a diseñar el futuro" (⚠️ propuesta por confirmar).

---

## 5. Pipeline de generación — face swap sobre template

Los templates de `/templates/` ya son la pieza terminada: modelo vestido, en escena, con luz y arte finales, sin textos. En vivo solo pasan dos cosas: **se cambia la cara del modelo por la del usuario** y **se pinta el texto**. No se genera ninguna imagen con IA durante el evento.

1. **Captura** (pantalla 7): foto completa de la cámara a máxima resolución (no solo lo visible en la ventana).
2. **Detección de cara** (insightface `buffalo_l`).
   - 0 caras → "No te vimos bien, intenta de nuevo" → regresa a Foto.
   - Varias caras → se usa **la más grande** (es quien está más cerca del tótem).
3. **Template:** `experiencia` + `estilo` + `genero` (+ `carrera` en Legacy). Rutas en `text-zones.json → templates → bases`.
4. **Face swap** (`inswapper_128`):
   - Fuente: la cara elegida del usuario. Destino: la(s) cara(s) del modelo en el template.
   - **Restauración:** después del swap, GFPGAN o CodeFormer **solo sobre la zona de la cara**, para nitidez y grano del template.
   - Precalcular y guardar la caja de cada cara de cada template en `face-zones.json` (pendiente, sección 12) para no detectar en vivo.

   | Experiencia | Caras en el template | Regla |
   |---|---|---|
   | Grad Card | 1 | Cara del usuario → modelo |
   | Grad Poster (revista, moda, cine) | 1 | Cara del usuario → modelo |
   | Future Legacy | 5 (retrato central + 4 medallones) | La **misma** cara del usuario en las 5. En los medallones hay otras personas (colegas, equipo): **solo se cambia la cara del protagonista**, nunca la de los demás |

5. **Texto por coordenadas** sobre el resultado del swap, con `/layout/text-zones.json` (sección 8). Siempre **después** del swap.
6. **Export**, subida a storage y QR (sección 9).
7. **Registro para Yearbook:** foto original, nombre, carrera, generación, experiencia.

⚠️ La pantalla de Carga se queda un **mínimo de 6 a 8 s** aunque el resultado ya esté listo, para que se vea el anuncio.

---

## 6. Layout de pantallas — coordenadas de overlays

- **Lienzo 1080×1920.** En 4K multiplicar ×2. Los PNG de botones ya vienen @2x.
- Botones y elementos centrados se colocan **por su centro**. **Botón único: 446×122.**
- Config completo: `/layout/layout-gradbooth.json`.

**1 · Bienvenida**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Logo UANL blanco | 350, 70 | 380×160 (contain) | 540, 150 |
| Escudo GRADBOOTH (latido) | — | 826 de ancho | 540, 800 |
| INICIAR | — | 446×122 | 540, 1400 |

**2 · Género**
| Elemento | x, y | w×h |
|---|---|---|
| Graduada | 61, 460 | 470×620 |
| Graduado | 549, 460 | 470×620 |
| SIGUIENTE | centro 540, 1438 | 446×122 |

**3 · Experiencia (3 tiles)** ← cambia contra v1
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Grad Card | 82, 340 | 448×540 | 306, 610 |
| Grad Poster | 550, 340 | 448×540 | 774, 610 |
| **Future Legacy** | **316, 990** | 448×540 | **540, 1260** |
| SIGUIENTE | — | 446×122 | 540, 1720 |
- Labels integrados en la base: GRAD CARD / GRAD POSTER en y 920, **FUTURE LEGACY centrado en x 540, y 1570**.
- Seleccionado: `exp-selected-frame.png` en (x − 60, y − 60).

**4 · Estilo (carrusel)**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Opción activa | 206, 546 | 667×827 | 540, 960 |
| Siguiente asomada (escala 0.53) | 903, 740 | 354×440 | — |
| Label de la opción | — | `/elements/labels/` | 540, 1430 |
| SIGUIENTE | — | 446×122 | 540, 1560 |

**5 · Nombre**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Campo NOMBRE | 82, 530 | 916×120 | 540, 590 |
| Campo APELLIDO | 82, 830 | 916×120 | 540, 890 |
| SIGUIENTE | — | 446×122 | 540, 1281 |
- Texto tecleado: Montserrat Bold 54 px, marfil #F5F0E6, x = 110. Cursor dorado de 4 px. Zona de y 1350 hacia abajo libre para el teclado.

**6 · Carrera**
| Elemento | x, y | w×h | Notas |
|---|---|---|---|
| 9 tiles de carrera | 82, 430 | 290×160 c/u | columnas x 82, 395, 708 · filas y 430, 614, 798 |
| 3 tiles de generación | 82, 1110 | 290×160 c/u | columnas x 82, 395, 708 |
| SIGUIENTE | — | 446×122 | centro 540, 1470 |
- Texto del tile: Montserrat Bold 30 px, hasta 4 líneas, interlineado 1.15, padding lateral 18 px, centrado (generación: 58 px). Marfil apagado / navy #12172B sobre dorado seleccionado.
- El PNG del tile trae 30 px de margen: colocarlo en (x − 30, y − 30) **a su tamaño natural (350×220)**. Ojo: si el contenedor tiene `max-width: 100%` el PNG se encoge y el texto se sale (ya pasó en el demo).

**7 · Foto**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Feed de cámara | 215, 337 | 650×1203 | 540, 938 |
| Cuenta regresiva | — | Oswald Bold 455 px, marfil 80 %, contorno navy | 540, 878 |
| TOMAR FOTO | — | 446×122 | 540, 1435 |
- Ventana chroma: recortar el feed con `camera-mask.png` (object-fit: cover). El botón se oculta durante la cuenta y el flash (0.3 s).

**8 · Carga**
| Elemento | x, y | w×h |
|---|---|---|
| Panel del anuncio | 73, 376 | 935×1169 |
| Anuncio (contain) | 89, 392 | 903×1137 |
| Texto % | centro 540, 1610 | Montserrat Bold 32 px |
| Track / Fill | 398, 1640 / 405, 1646 | 283×48 / 270×36 |

**9 · Resultado**
| Elemento | x, y | w×h | Centro |
|---|---|---|---|
| Imagen final (contain, borde marfil 6 px) | 90, 330 | 900×1070 | 540, 865 |
| Tarjeta del QR | 138, 1448 | 244×244 | 260, 1570 |
| QR | 152, 1462 | 216×216 | 260, 1570 |
| HOME | — | 446×122 | 712, 1650 |

---

## 7. Animaciones e interacción

| Elemento | Animación |
|---|---|
| Escudo de bienvenida | Latido doble, loop 1.2 s: 1 → 1.055 (0.10 s) → 1 → 1.035 (0.32 s) → 1 |
| Cambio de pantalla | Crossfade 0.35 s |
| Tap | Onda blanca; el botón baja 4 px |
| Selección | Cambio inmediato a `on` |
| Carrusel | ease-out 0.6 s, desplazamiento 540 px, escala 1 → 0.53, swipe y tap |
| Cuenta regresiva | Cada número entra a 1.25 y baja a 0.9 en 1 s |
| Resultado | Fade in 0.8 s |

---

## 8. Tipografías y texto de los resultados

| Uso | Fuente |
|---|---|
| Títulos, botones, labels de pantallas | **Dasport** ⚠️ archivo demo (sin acentos, Ñ ni números). Comprar licencia completa antes de producción |
| Texto tecleado, tiles, % | Montserrat Bold |
| Cuenta regresiva | Oswald Bold |

Paleta: navy #12172B, navy 2 #1E2542, marfil #F5F0E6, dorado #E3A72F.

### 8.1 Texto de los templates (`/layout/text-zones.json`)

El texto **nunca** lo pone la IA. Se pinta sobre el resultado con: coordenadas normalizadas 0–1, tamaño como fracción del alto, *shrink-to-fit* hasta `min_size`, líneas, `line_height`, color, mayúsculas, sombra o degradado. `font` + `weight` se resuelven con el bloque `fonts` al archivo de `/fonts`.

| Pieza | Texto | Fuente |
|---|---|---|
| Grad Card | "Ing. {nombre} {apellido}" · "{carrera}" · "Generación {anio}" | Source Serif Pro Semibold |
| Revista | cabecera **INGENIO** · titular en 2 líneas · firma | Playfair Display Bold · Source Serif Pro Semibold · DM Sans |
| Moda | cabecera AURA · firma | Theano Didot · DM Sans |
| Cine | NOMBRE (degradado + sombra) · "Su historia apenas comienza" · créditos | Cinzel Bold · Cormorant Garamond Italic · DM Sans |
| Future Legacy | nombre · "{carrera} · Generación {anio}" · 4 hitos (2 líneas, grupo `hitos`) · "Tu historia apenas comienza" | Source Serif Pro · EB Garamond Italic |

Reglas:
- Las cabeceras INGENIO y AURA van **detrás de la cabeza** si se cruzan: capas = template con swap → cabecera → modelo recortado con su máscara fija → demás textos.
- Los 4 hitos comparten `group: "hitos"`: todos usan el tamaño más chico resultante.
- Hitos: `carreras[carrera][i].titulo[genero]` de `data/carreras-fime.json`.
- Referencia del resultado esperado: `/layout/referencia-mockups/`.

---

## 9. Entrega final — QR

- Imagen final → storage público → URL → QR en la pantalla 9. Sin WhatsApp ni correo.
- Export: JPG calidad 92 al tamaño del template ×2 (upscale tipo Real-ESRGAN recomendado). Future Legacy también en alta para imprimir.
- ⚠️ Pendiente: vida del link, página intermedia vs. descarga directa, aviso de privacidad.

---

## 10. Reglas absolutas

1. **Nombres, carreras y generaciones los pinta el sistema, nunca la IA.**
2. **Motor = face swap sobre template.** No se genera ni regenera ninguna imagen con IA durante el evento.
3. **Solo las 9 ingenierías de FIME.** Ninguna otra carrera en pantallas, datos ni templates.
4. **Sin Memory Booth ni fotos de pareja o familia en este tótem.**
5. **Sin marcas de terceros:** revistas ficticias (INGENIO, AURA).
6. **Logo UANL:** siempre el archivo oficial que ya trae el template.
7. En Future Legacy solo se cambia la cara del protagonista; los colegas de los medallones no se tocan.

---

## 11. Criterios de aceptación

- [ ] Las 3 experiencias completan el flujo de punta a punta sin errores, en graduada y graduado.
- [ ] Con 2 personas en la foto, el swap usa la cara más grande.
- [ ] En Future Legacy salen las 5 caras del usuario y las caras de los colegas siguen intactas.
- [ ] Acentos y Ñ correctos en todos los textos ("Ing. José Peña Treviño").
- [ ] El nombre más largo (22 + 22 caracteres) cabe en todas las piezas con *shrink-to-fit*.
- [ ] La cara del swap se ve nítida a tamaño de export (restauración aplicada).
- [ ] La pantalla de Carga dura al menos 6 s.

---

## 12. Pendientes

- [ ] **`face-zones.json`:** caja de cada cara de cada template (1 en Card y Poster, 5 en Legacy) + **máscara fija del modelo** en revista y moda (para que la cabeza quede encima de la cabecera).
- [ ] **Confirmar INGENIO** y su titular como revista de ingeniería.
- [ ] Licencia completa de **Dasport**.
- [ ] Confirmar generaciones con la UANL.
- [ ] Teclado en pantalla: del sistema o propio.
- [ ] Timeout de inactividad, vida del QR y aviso de privacidad.
