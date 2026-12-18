# Ready to Play · Experiencias para Graduaciones

Contexto completo del proyecto para continuar en Claude Code. Última actualización: 9 dic 2026.

## Qué es

Propuesta de **Ready to Play** (marca de interactivos de Ready; Alejandro Martínez lleva lo comercial, lo creativo y la operación) para el mercado de graduaciones: un **tótem fotográfico interactivo con IA** donde el graduado (y su familia) generan piezas personalizadas y las descargan en el momento.

- Cliente objetivo: instituciones educativas. Las imágenes de ejemplo usan la **UANL**, pero la portada del deck no menciona todavía a ninguna institución.
- Fuente original: `brief/ready-graduaciones-documento-interno.pdf`, un documento **interno** con 6 conceptos. Nada de sus notas internas debe llegar al cliente.

## Hardware y plataforma

- Tótem vertical de 85", táctil, con marco negro mate, cámara centrada arriba, panel inferior negro y base con ruedas. Referencia: `assets/referencias/totem-real-borregos.png` (foto real del tótem en el Sport Booth de Borregos).
- La cámara solo toma fotos: no hay detección de cuerpo ni de movimiento, así que todas las interacciones son por toque.
- Lienzo de pantallas: 1080×1920 vertical (×2 si corre en 4K). Las coordenadas se miden desde un PSD maestro; conviene un config JSON por pantalla y colocar los botones por su centro.
- Estructura habitual del repo de assets: `/screen/` (fondos base con título), `/button/`, `/elements/`, `/templates/`, `/fonts/`, `/generation/` (references y prompts). El sistema pinta overlays encima de las pantallas base.
- **Motor de generación (decidido 14 dic 2026): face swap con inswapper sobre los templates de `/templates/`**, como en ALTEA y Borregos. El template ya trae al modelo vestido y en escena; en vivo solo se cambia la cara del modelo por la del usuario y el sistema pinta el texto con las coordenadas de `text-zones.json`. Gemini NO se usa en vivo: solo para producir templates y assets antes del evento.

## Decisiones tomadas con Alejandro (no revertir)

1. **Entrega por código QR**, no por WhatsApp. Todo el texto para el cliente dice “descarga con un código QR”, sin tiempos de “menos de 30 o 60 segundos”.
2. **Sin modelo de patrocinio como financiamiento.** El concepto 5 (“Grad + Patrocinador”, donde la marca paga) se eliminó. Solo se menciona que la experiencia **se puede personalizar con alguna marca o patrocinador, si así lo desean**.
3. Quedan **5 conceptos**: Grad Card, Grad Poster, Memory Booth y Future Legacy (para el graduado) + Yearbook Digital (para la institución) + Personalización opcional.
4. **Sin marcas de terceros**: nada de Panini, Forbes México ni Architectural Digest. Las revistas son ficticias: LEX (Derecho), VITAL (Medicina), ESPACIO (Arquitectura) y CAPITAL (Negocios).
5. Se corrigió el cargo “Presidente del Magisterio de Justicia” (no existe) por **“Presidente del Tribunal Superior de Justicia”**.
6. La story de Instagram es **vertical** (el PDF decía horizontal).
7. **Future Legacy**: el diseño final es una **lámina conmemorativa tipo diploma para enmarcar (souvenir)**, con un retrato grande al centro y 4 medallones de su futuro. Se descartaron la cuadrícula 2×2 y la “escalera ascendente”. La frase final es **“Tu historia apenas comienza”**.
8. Se quitaron de lo que ve el cliente: las notas para el equipo, “alto poder adquisitivo”, “el modelo que se vende solo” y cualquier mención a socios.
9. Los nombres, carreras y generaciones en producción **los pinta el template, no la IA**, para que salgan exactos y con acentos. En los demos de Gemini sí se integran en la imagen.
10. Memory Booth en producción: la IA genera **solo los fondos** y a las personas se les recorta encima, porque regenerar a una familia puede cambiarles la cara.
11. **Nombre de la experiencia: GRADBOOTH · EXPERIENCE.** Su logo de bienvenida es un escudo de la misma familia que Borregos Sportbooth, con el logo de la **UANL** arriba, “GRADBOOTH” al centro y “EXPERIENCE” en el listón (prompt en `prompts/totem-pantallas.md`, 3.0). **Ya está terminado:** `assets/logo/gradbooth-logo.png` (PNG transparente). El escudo se generó con IA y el logotipo oficial de la UANL (`assets/logo/uanl-logo-blanco.png`) se pegó con un script, porque Gemini deforma el logo cuando intenta copiarlo.
12. Todos los assets del tótem se generan con IA, con una **muestra 0 por categoría** como referencia. Nada se arma en PSD.
13. **Las pantallas son solo fondos, sin texto.** Los títulos y los textos chicos son elementos aparte que el sistema pone encima. **Excepción a la regla 12:** se escriben en PSD con fuente (títulos en High School USA con el estilo de GRADBOOTH; textos chicos en DM Sans), como en Borregos (`prompts/totem-pantallas.md`, secciones 1 y 1B).

## Entregables existentes

| Entregable | Dónde | Estado |
| --- | --- | --- |
| Deck para cliente “Experiencias para Graduaciones” (13 láminas) | Artifact Slides: https://claude.ai/artifact/Qvux95WTJkxpviW7qh1KJj | Listo, con las 6 fotos de ejemplo |
| Doc “Prompts de imagen · Photobooth de Graduaciones” | Claude Doc: https://claude.ai/artifact/2jBhCVgjETPdU5x7EXbpeS | Prompts de producción (con placeholders) |
| Prompts de demo para Gemini | `prompts/demo-gemini.md` | Versión final, incluida aquí |
| Imágenes de ejemplo | `assets/ejemplos/` | Generadas; tienen errores, ver abajo |

### Estructura del deck (16:9; tipografías Playfair Display + DM Sans)

Paleta: navy `#12172B`, navy 2 `#1E2542`, marfil `#F5F0E6`, marfil claro `#FBF8F1`, dorado `#E3A72F`, dorado oscuro para texto `#8A5F0A`, gris texto `#4A4F60`, gris claro `#CFCBC0`.

1. Portada: “Experiencias para graduaciones · Tótem fotográfico interactivo con IA”. Alejandro la editó y agregó el logo de Ready.
2. La idea: “Cada graduado se lleva su logro convertido en una pieza que quiere guardar y compartir.”
3. Un solo tótem, todas las experiencias (foto del tótem en la fiesta): 85", cámara integrada, IA generativa, descarga por QR.
4. Cinco conceptos para armar su graduación (mapa).
5. Grad Card (foto `grad-card.png`).
6. Grad Poster (foto `grad-poster.png`).
7. Memory Booth (foto `memory-booth.png`): 3 formatos, horizontal para enmarcar, cuadrada para Instagram y vertical para stories.
8. Future Legacy (foto `future-legacy.png`): “Tu historia apenas comienza”.
9. Un futuro distinto para cada carrera (tabla de hitos).
10. Yearbook Digital (foto `yearbook-digital.png`): PDF, microsite privado con contraseña y buscador, mosaico de generación; listo en 24 a 48 h. Incluye solo a quienes pasan por el tótem.
11. Se arma por capas: Experiencias → Yearbook en paralelo → Personalización opcional.
12. Los cinco conceptos de un vistazo (tabla).
13. Siguientes pasos: elegir experiencias, definir si se personaliza con alguna marca, confirmar fecha, sede y carreras, y compartir escudo e imágenes del campus. Contacto: alex@readymkt.mx · interactivos.readymkt.mx.

## Flujos por experiencia (versión cliente)

- **Grad Card**: captura nombre, carrera y generación → foto con conteo → la IA crea la tarjeta con el escudo de la institución → descarga con QR. Variantes: Derecho (generación propia), Ingeniería Industrial (estadísticas aspiracionales ficticias), MBA (formato credencial ejecutiva).
- **Grad Poster**: elige estilo (revista de negocios, editorial de moda o poster de cine) → datos → foto → previsualiza y puede repetir → descarga con QR en alta resolución.
- **Memory Booth**: sesión individual, pareja o familia → fondo (escudo, campus o premium neutro) → temporizador → 3 formatos por QR.
- **Future Legacy**: elige carrera y captura datos → foto → la IA lo muestra en 4 momentos cumbre (años 5, 10, 15 y 20) → lámina conmemorativa por QR. Requiere la base de hitos por carrera (`data/hitos-por-carrera.json`).
- **Yearbook Digital**: cada sesión se registra sola (foto, nombre, carrera, generación) → anuario en 24 a 48 h.

## Pendientes

- [ ] Corregir errores de las imágenes de ejemplo antes de presentar:
  - `totem-en-fiesta.png`: la tarjeta de la pantalla dice “Liicenciatura” y “Generación Iusticia 2006”.
  - `future-legacy.png`: bandera de EE. UU. en el medallón del año 15 y letrero “GONZÁLEZ LEGAL / LAW FIRMS SERVER” en el del año 10.
  - `grad-poster.png`: el logo dice “NUEVO LEDN”.
  - Escudo de la UANL inconsistente en todas; en `memory-booth.png` una cabeza tapa parte de “NUEVO LEÓN”. Compararlo con el logo oficial.
- [ ] Al tener las imágenes corregidas, reemplazarlas en el deck.
- [ ] Poner el nombre de la institución en la portada si el cliente es la UANL. Borrar la nota del orador de la portada que habla de sustituir el nombre.
- [ ] Las notas del orador las ve cualquiera con acceso al deck; revisarlas antes de compartirlo. La liga es privada hasta compartirla.
- [ ] Aviso de privacidad por los datos que se guardan para el Yearbook Digital.
- [ ] Definir la lista final de carreras con la institución y adaptar los títulos al género (Asociado o Asociada, etc.).
- [ ] Banco de imágenes del campus por institución para Memory Booth, antes del evento.
- [ ] Producción: dev brief por experiencia (pantallas, assets, overlays, variables, pipeline, QR), con el formato habitual de Ready.

## Archivos de esta carpeta

- `brief/`: PDF interno original y su texto extraído.
- `assets/ejemplos/`: 6 imágenes generadas que ya están en el deck.
- `assets/referencias/`: foto real del tótem.
- `prompts/produccion.md`: prompts maestros con placeholders para el tótem (foto real del graduado).
- `prompts/demo-gemini.md`: prompts para generar los ejemplos terminados en Gemini (logo como referencia 1).
- `prompts/totem-pantallas.md`: prompts y especificaciones de pantallas, botones, elementos y templates del tótem (estructura tipo Sportbooth Borregos).
- `totem-demo.html`: demo interactivo del tótem (Artifact: https://claude.ai/artifact/X9BaUWb8R7asLy2G3A9247).
- `data/hitos-por-carrera.json`: base de hitos de Future Legacy con títulos y escenas.
