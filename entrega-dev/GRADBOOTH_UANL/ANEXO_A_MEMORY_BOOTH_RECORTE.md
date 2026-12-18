# 🎓 GRADBOOTH · EXPERIENCE (UANL) — Anexo A al Dev Brief
## Memory Booth: foto real recortada sobre fondo (sin face swap)
### Versión 1.0 · 14 dic 2026 · complementa `GRADBOOTH_DEV_BRIEF_v1.md`

> **Este anexo manda sobre el brief en todo lo de Memory Booth.** Donde el brief diga "face swap" para Memory Booth (secciones 1, 4, 5, 9 y 11), aplica lo de aquí. Grad Card, Grad Poster y Future Legacy siguen igual: face swap sobre template.

---

## 📋 ÍNDICE

1. Por qué cambia
2. Qué se entrega al usuario
3. Assets nuevos
4. Flujo de pantallas (cambios)
5. Pipeline de composición
6. Configuración por fondo (`memory-zones.json`)
7. Texto y export por formato
8. Casos de error
9. Montaje en sitio
10. Criterios de aceptación
11. Pendientes de este anexo

---

## 1. Por qué cambia

En Memory Booth la gente llega en grupo: pareja, papás, hermanos, abuelos. El face swap no funciona aquí:

- El template trae un número fijo de modelos con su ropa, estatura y pose. Cada familia es distinta (cuántos son, quién es alto, quién trae toga).
- Cambiar varias caras a la vez es inestable: se cruzan o se mezclan, o alguien sale con la cara de otro.
- En una foto familiar lo que vale es que salgan **ellos**, como venían vestidos.

**Decisión:** en Memory Booth **no se usa face swap**. Se toma la foto real, se **recorta a las personas** con un modelo de segmentación y se **componen sobre un fondo** ya producido (escudo, campus o estudio). Después se pone el pie de foto por coordenadas, igual que en las demás piezas.

| | Grad Card · Grad Poster · Future Legacy | **Memory Booth** |
|---|---|---|
| Motor | Face swap (inswapper) sobre el modelo del template | **Recorte de personas + composición sobre fondo** |
| Qué se ve del usuario | Su cara sobre el cuerpo y el atuendo del modelo | **Las personas reales completas**, con su ropa |
| Número de personas | 1 | **1 a 8** (sugerido) |
| Template | Pieza terminada con modelo | **Fondo vacío, sin personas** |
| Texto | `text-zones.json` | `text-zones.json` (pie de foto) |
| IA en vivo | No (solo swap) | No (solo segmentación) |

---

## 2. Qué se entrega al usuario

Una sola sesión produce **los 3 formatos**, porque las personas recortadas se pueden volver a acomodar sobre cada fondo:

| Formato | Uso | Tamaño de export | Archivo |
|---|---|---|---|
| Horizontal 3:2 | Para imprimir y enmarcar | 2400 × 1600 px, JPG calidad 92 | `memory-{sesionId}-h.jpg` |
| Cuadrada 1:1 | Post de Instagram | 1600 × 1600 px, JPG 92 | `memory-{sesionId}-sq.jpg` |
| Vertical 9:16 | Story | 1080 × 1920 px, JPG 92 | `memory-{sesionId}-v.jpg` |

- El QR de la Pantalla 11 abre una **página de descarga con las 3 imágenes** (las 3 miniaturas con su botón de descarga).
- La previsualización de la Pantalla 11 muestra la **horizontal**.
- Esto resuelve el pendiente del brief "Memory Booth en 3 formatos".

---

## 3. Assets nuevos

Se reemplazan los templates con modelos de `/templates/memory-booth/` por **fondos vacíos**. Los templates con modelos **se mueven** a `/templates/_referencia-demo/memory-booth/`: solo sirven para mostrar cómo se ve el resultado y el sistema no los usa.

```
/templates/
  /memory-booth/
    /fondos/
      escudo-h.png      → 3:2, 3000 × 2000 px, sin personas ni texto
      escudo-v.png      → 9:16, 1440 × 2560 px, sin personas ni texto
      campus-h.png      → 3:2 (requiere foto real del campus, ver pendientes)
      campus-v.png      → 9:16
      estudio-h.png     → 3:2
      estudio-v.png     → 9:16
    marco-h.png         → (opcional) marco o viñeta PNG transparente 3:2
    marco-sq.png        → (opcional) 1:1
    marco-v.png         → (opcional) 9:16
/layout/
  memory-zones.json     → piso, área de personas y escala por fondo (sección 6)
/elements/
  guia-encuadre.png     → (nuevo) guía translúcida para la pantalla de Foto (sección 4)
```

**Reglas de los fondos:**

- **No llevan género.** El fondo es el mismo para graduada y graduado. Las variantes `-f` / `-m` del carrusel (`elements/options/background-*-f|m.png`) se quedan como están: son solo la ilustración del botón.
- Se producen **antes del evento** con los prompts **MB-1 (escudo), MB-2 (campus) y MB-3 (estudio)** de `generation/prompts/produccion.md`. Se pide en horizontal 3:2 y en vertical 9:16.
- La versión 1:1 se saca del fondo horizontal, recortando al centro.
- El fondo debe tener **perspectiva frontal**, con la cámara a la altura del pecho, y **un piso visible**. Así las personas "pisan" algo y no se ven flotando.
- El logo de la UANL en el fondo se pega por script (como en el logo de Gradbooth), nunca generado por la IA.
- ⚠️ **ESTUDIO:** si el fondo es muy oscuro, la toga negra se pierde. El fondo de estudio debe tener un tono medio, o una luz detrás de las personas al centro (el "light pool" del prompt MB-3).

---

## 4. Flujo de pantallas (cambios)

El orden no cambia: Experiencia → **Sesión** → **Fondo** → Datos → Foto → Carga → Resultado.

| # | Pantalla | Cambio |
|---|---|---|
| 7 | Sesión | Sin cambios visuales. La variable `sesion` ya **no elige template**: solo define la escala sugerida y el texto del pie (sección 7). |
| 8 | Fondo | Sin cambios visuales. La variable `fondo` elige `templates/memory-booth/fondos/{fondo}-h.png` y `-v.png`. |
| 9 | Foto | **Solo en Memory Booth:** encima del feed de la cámara va `guia-encuadre.png`. Es una línea de piso y un rectángulo de zona segura, translúcidos, con el texto "Que todos quepan dentro del recuadro". El conteo y el disparo son igual que en las otras experiencias. |
| 10 | Carga | Igual (anuncio mínimo de 6 a 8 s). |
| 11 | Resultado | Muestra la horizontal. El QR abre la página con los 3 formatos. |

Variables (sustituye las filas del brief, sección 4):

| Variable | Pantalla | Valores | Uso en Memory Booth |
|---|---|---|---|
| `sesion` | 7 | `individual` \| `pareja` \| `familia` | Escala sugerida del grupo y texto del pie. **No** elige template. |
| `fondo` | 8 | `escudo` \| `campus` \| `estudio` | Elige el fondo y su configuración en `memory-zones.json`. |
| `genero` | 4 | `f` \| `m` | Solo para los previews del carrusel. No afecta el resultado. |
| `foto_usuario` | 9 | imagen | Se recorta. También se guarda **original** para el Yearbook. |

---

## 5. Pipeline de composición

Todo corre local en el NUC. **Meta:** menos de 3 s de la foto a las 3 imágenes listas.

### 5.1 Captura
- Foto completa de la cámara a máxima resolución, no solo lo visible en la ventana.
- Se corre el detector de caras (insightface `buffalo_l`, el mismo de las otras experiencias), **solo para contar personas y validar la foto**. No hay swap.

### 5.2 Recorte de personas (segmentación / matting)
- Modelo de *matting* de personas que entregue un **alfa suave** (pelo, velos, borlas del birrete), no una máscara dura.
  - Recomendado con GPU: **BiRefNet** (licencia MIT).
  - Recomendado solo con CPU: **MODNet** (licencia Apache 2.0).
  - Se elige el que corra en menos de 1.5 s en el NUC con calidad aceptable (sección 10).
  - ⚠️ Revisar la licencia de cualquier otro modelo antes de usarlo: varios modelos de quitar fondo son de uso **no comercial**.
- **Limpieza del alfa:**
  1. Quitar islas sueltas que ocupen menos del 1 % del área de la foto.
  2. **Quedarse solo con las siluetas conectadas a una cara detectada.** Así se elimina a la gente que pasa al fondo.
  3. Suavizar el borde 1 a 2 px (*feather*).
  4. Recortar al rectángulo que encierra a todas las personas (*bounding box*).

### 5.3 Ajuste de color (que no se vean "pegados")
- Corrección **parcial** de las personas hacia el fondo: se mueven media y desviación de luminancia y temperatura en espacio LAB **un 30 a 40 %** hacia las del fondo. No al 100 %, porque cambiaría el tono de piel.
- Opcional, *light wrap*: mezclar 2 a 3 px del fondo desenfocado sobre el borde de las personas.

### 5.4 Colocación
Para cada formato (h, sq, v), con los datos de `memory-zones.json`:

1. **Escala:** el grupo se escala para que su altura sea `alto_objetivo[sesion]` del alto del lienzo (sección 6). Si a esa escala el grupo es más ancho que `area_personas.w`, se reduce hasta caber.
2. **Posición horizontal:** centrado en `area_personas`.
3. **Posición vertical:** el borde inferior del grupo (los pies, o el borde inferior de la foto si salen cortados) va en `piso_y`.
   - Si la foto corta a las personas a media pierna, se ancla el borde inferior **al borde inferior del lienzo**, para que no se vea un corte flotando.

### 5.5 Sombra de contacto
- Debajo del grupo, una sombra suave: el alfa del grupo aplastado verticalmente al 8 %, desenfoque gaussiano de 20 a 30 px, negro al 35 %, sobre `piso_y`.
- No va cuando las personas están ancladas al borde inferior.

### 5.6 Capas (orden de render)

```
1. Fondo ({fondo}-h|v.png, o recorte 1:1 del horizontal)
2. Sombra de contacto
3. Personas recortadas (con ajuste de color)
4. Marco / viñeta (marco-h|sq|v.png, opcional)
5. Degradado inferior (solo si el pie va sobre las personas, ver sección 7)
6. Pie de foto (texto por coordenadas)
```

### 5.7 Export, storage y QR
- Se exportan los 3 archivos (sección 2), se suben a storage y se genera **un QR por sesión** que abre la página con las 3 descargas.

### 5.8 Yearbook
- Se guarda la **foto original sin recortar** y la horizontal final, con nombre, carrera, generación y sesión.

---

## 6. Configuración por fondo (`memory-zones.json`)

Coordenadas **normalizadas 0–1** sobre cada lienzo, igual que `text-zones.json`. Los valores de abajo son de arranque (sugerido): se afinan con cada fondo final.

```json
{
  "version": 1,
  "alto_objetivo": {
    "individual": 0.78,
    "pareja": 0.74,
    "familia": 0.66
  },
  "max_personas": 8,
  "fondos": {
    "escudo": {
      "h":  { "archivo": "templates/memory-booth/fondos/escudo-h.png", "piso_y": 0.90, "area_personas": { "x": 0.10, "w": 0.80 } },
      "sq": { "desde": "h", "recorte_centro": true, "piso_y": 0.90, "area_personas": { "x": 0.06, "w": 0.88 } },
      "v":  { "archivo": "templates/memory-booth/fondos/escudo-v.png", "piso_y": 0.86, "area_personas": { "x": 0.04, "w": 0.92 } }
    },
    "campus":  { "...": "misma estructura" },
    "estudio": { "...": "misma estructura" }
  }
}
```

- `piso_y`: la línea donde van los pies.
- `area_personas`: la franja horizontal donde puede ir el grupo (deja libres los lados si el fondo tiene columnas o el escudo).
- `alto_objetivo`: qué tan grande sale el grupo según la sesión. Una familia sale un poco más chica para que quepa a lo ancho.
- **En vertical 9:16 una familia de 5 o más queda chica.** Es normal: la story es el formato secundario.

---

## 7. Texto y export por formato

Se reutilizan las zonas de `text-zones.json`:

- `memory-booth-horizontal` sirve para el formato **h** y se aplica igual al **sq**.
- `memory-booth-vertical` sirve para el formato **v**.
- Hay que **cambiar sus `bases`** a los nuevos fondos (sección 3) y su `canvas` a los tamaños de export (sección 2).

Texto del pie (`{pie_sesion}`), sin cambios:

| Sesión | Pie |
|---|---|
| Individual | `Generación {anio} · {nombre} {apellido}` |
| Pareja | `Generación {anio} · {nombre} {apellido}` |
| Familia | `Generación {anio} · Familia {apellido}` |

Reglas:

- El pie va **debajo de la línea del piso**, en la franja libre. Si en algún formato las personas tapan esa franja (porque quedaron ancladas al borde inferior), se pone primero la capa `degradado` (negro al 45 % en el 20 % inferior) para que el pie se lea.
- Color del pie:
  - Sobre fondo claro (escudo): dorado `#8E6E32` con halo blanco.
  - Sobre fondo oscuro (estudio): `#E3C88B`.
  - Sobre campus: blanco con sombra (como la horizontal actual).
- Si el nombre no cabe, *shrink* hasta `min_size`. Si aún no cabe, se usa **primer nombre + primer apellido**.

---

## 8. Casos de error

| Caso | Qué hace el sistema |
|---|---|
| 0 caras detectadas | Mensaje "No te vimos bien, intenta de nuevo" y regresa a Foto. |
| Más de `max_personas` caras | Se compone igual (se escala para caber). No se bloquea. |
| Alguien sin cara visible (de espaldas, tapado) | Su silueta no se conserva, porque no está conectada a una cara. Se acepta. |
| Una persona cortada a un lado de la foto | Se conserva cortada. La guía de encuadre en pantalla debe evitarlo. |
| Gente pasando detrás | Se elimina con la regla de "silueta conectada a cara". Si queda pegada a alguien del grupo, se acepta. |
| El recorte falla (error del modelo) | Respaldo: la foto original completa, con marco y pie, sin cambiar el fondo. **Nunca se entrega una pantalla de error sin resultado.** |

---

## 9. Montaje en sitio

El recorte sale bien o mal según la luz y lo que hay detrás. Para Memory Booth:

- **Luz frontal pareja:** dos softboxes o un aro grande a los lados del tótem, a la altura de la cara. Sin contraluces fuertes ni ventanas detrás de la gente.
- **Fondo físico liso detrás de la gente:** un backdrop gris medio o blanco roto a 1.5–2 m detrás. **No es obligatorio**, pero mejora mucho el pelo y los bordes, y quita el problema de la gente que pasa. No se recomienda verde: refleja color en la toga y la piel.
- **Marcas en el piso** (vinil) a 2–2.5 m del tótem, para que las familias sepan dónde pararse y salgan de cuerpo completo.
- **Verificar el campo de visión de la cámara:** a 2.5 m tienen que caber 6 personas de hombro a hombro (unos 3 m de ancho). Si no caben, bajar `max_personas` o mover la marca del piso.

---

## 10. Criterios de aceptación

Antes del evento, probar con por lo menos **10 fotos reales** en el lugar (1, 2, 4 y 6 personas, con y sin toga, con birrete y borla, con pelo suelto y rizado). Se aprueba si:

- [ ] El borde del pelo y de la borla no tiene halo del fondo original visible a tamaño 100 %.
- [ ] La toga negra se distingue del fondo en los 3 fondos.
- [ ] No queda ninguna persona ajena al grupo en el resultado.
- [ ] Los pies (o el borde inferior) caen en `piso_y` y nadie se ve flotando.
- [ ] El tono de piel no cambia de forma notoria contra la foto original.
- [ ] El pie de foto se lee completo en los 3 formatos.
- [ ] De la foto a las 3 imágenes listas: menos de 3 s en el NUC.
- [ ] El QR abre la página con las 3 descargas en iPhone y Android.

---

## 11. Pendientes de este anexo

- [ ] **Generar los 6 fondos vacíos** (escudo, campus y estudio, en h y v) con MB-1, MB-2 y MB-3. Campus requiere foto real del campus de la institución.
- [ ] **Diseñar `guia-encuadre.png`** (1080 × 1920, translúcida, sin texto horneado, como las demás pantallas: el texto va aparte).
- [ ] **Marcos opcionales** `marco-h | sq | v.png`: decidir si se usan o si el pie basta.
- [ ] **Página de descarga del QR** con 3 formatos: diseño, vida del link y aviso de privacidad (ya en pendientes del brief).
- [ ] **Elegir el modelo de recorte** según el hardware del NUC (GPU o solo CPU) y validar su licencia.
- [ ] **Afinar `memory-zones.json`** con los fondos finales.
- [ ] Mover los templates con modelos de `/templates/memory-booth/` a `/templates/_referencia-demo/memory-booth/` y actualizar las `bases` de `text-zones.json`.
