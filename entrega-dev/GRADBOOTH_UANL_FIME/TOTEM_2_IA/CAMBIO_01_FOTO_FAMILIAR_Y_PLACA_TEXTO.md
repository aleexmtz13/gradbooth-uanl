# CAMBIO 01 · Tótem 2 (IA) · Foto familiar en horizontal y placa azul marino detrás del texto

**Aplica solo al Tótem 2 (IA).** El Tótem 1 (face swap) no cambia.
Este documento manda sobre lo que diga `GRADBOOTH_T2_IA_DEV_BRIEF.md` en estos dos puntos.

---

## Cambio A · Ventana de cámara horizontal para la foto familiar

### Qué cambia
Cuando el usuario elige **Memory Booth → sesión Familia**, la pantalla de foto muestra la ventana de cámara **en horizontal (3:2)** en vez de vertical, para que toda la familia quepa a lo ancho y se vean en pantalla.

**Todo lo demás sigue en vertical, igual que hoy:** Grad Card, Grad Poster, Future Legacy y Memory Booth en sesión Individual y Pareja.

### Regla de selección
```
si experiencia == "memory" y sesion == "familia":
    usar pantalla  photo_familia   (horizontal)
si no:
    usar pantalla  photo           (vertical, sin cambios)
```

### Assets nuevos (ya incluidos)
| Archivo | Qué es |
|---|---|
| `screen/photo-screen-h.png` | Fondo base 1080×1920 con el marco dorado horizontal y la ventana chroma verde |
| `elements/camera-mask-h.png` | Máscara de la ventana (blanco = video de cámara) |
| `final-screens/photo-screen-h-final.png` | Referencia de cómo se ve armada (preview + conteo + botón) |

### Coordenadas (lienzo 1080×1920; ×2 en 4K)
Ya están en `layout/layout-gradbooth.json → photo_familia`.

| Elemento | Valor |
|---|---|
| Ventana de cámara | x **60**, y **600**, w **960**, h **640** (3:2), esquinas radio 22 |
| Texto "CÁMARA" | centro (540, 632) |
| Conteo 3-2-1 | centro (540, 920), tamaño 360 |
| Botón TOMAR FOTO | centro (540, **1370**), 446×136 · **fuera del marco, debajo**, para no tapar a la familia |

### Cámara y captura
- El preview muestra la imagen de la cámara **recortada a 3:2 horizontal** y en espejo (como el preview vertical actual). La foto que se guarda **no** va en espejo.
- **Revisar el montaje de la cámara:**
  - Si la cámara está montada **horizontal** (sensor apaisado), usar el cuadro completo del sensor recortado a 3:2. Es lo ideal.
  - Si está montada **girada a vertical**, el recorte horizontal sale del ancho del sensor y pierde resolución y campo de visión. Probar en sitio que una familia de 6 a 8 personas quepa de lado a lado a la distancia de uso; si no, considerar montar la cámara horizontal o usar un lente más abierto.
- Resolución mínima de la foto capturada: **1920 px de ancho**.
- La foto original horizontal se guarda igual para el Yearbook.

### Efecto en el pipeline de IA (sección 6 del brief)
- **Paso 3, Memory · familia:** la Referencia 2 ahora sale de la foto horizontal. Se sigue igual: caja que une todas las caras válidas (máx. 8) + 15 % de margen, tapar caras ajenas con gris #808080, lado largo a 1536 px.
- Las salidas no cambian: horizontal 3000×2000, cuadrada (recorte al centro de la horizontal) y vertical 1440×2560, generadas con los mismos prompts.

### Pruebas
1. Familia → la pantalla de foto sale horizontal; Individual y Pareja → vertical.
2. Grad Card, Poster y Legacy → vertical, sin cambios.
3. Familia de 6 personas a 2–3 m: todos completos dentro de la ventana.
4. El botón no tapa a nadie en el preview.

---

## Cambio B · Placa azul marino detrás del texto en Memory Booth

### Qué cambia
En las fotos de **Memory Booth** (horizontal, cuadrada y vertical, en las 3 sesiones) el texto personalizado se perdía con el fondo de la foto. Ahora lleva una **placa azul marino** detrás, del mismo azul del tótem.

- Se **quita** la capa de degradado oscuro inferior y la sombra del texto. La placa los reemplaza.
- El texto no cambia: `Generación {anio} · {pie_sesion}`.

### Especificación de la placa
Ya está en `layout/text-zones.json → memory-booth-h / -sq / -v → zona "placa"`.

| Propiedad | Valor |
|---|---|
| Color | **#12172B** (azul marino del tótem) |
| Opacidad | **92 %** |
| Forma | rectángulo redondeado, radio = 18 % de su alto |
| Ancho | ancho del texto + 2 × (1.0 × tamaño de letra) |
| Alto | alto de línea + 2 × (0.45 × tamaño de letra) |
| Posición | centrada horizontalmente; centro vertical en y **0.925** (h y sq) y **0.93** (v) |
| Texto | Source Serif Pro Regular, color **#F5F0E6** (marfil), sin sombra, centrado sobre la placa |
| Tamaño de letra | h y sq: 0.046 × alto · v: **0.030 × alto** (antes 0.024; se subió para que se lea) |

**Orden de pintado:** imagen generada → placa → texto. En la cuadrada, la placa y el texto se pintan **después** del recorte (no se recortan de la horizontal).

Si el texto es muy largo, primero se reduce la letra hasta su `min_size`; la placa siempre se ajusta al texto final.

### Referencias visuales
`layout/referencia-mockups/cambio-01/`
- `mock-memory-h-placa.jpg` · horizontal (familia)
- `mock-memory-sq-placa.jpg` · cuadrada
- `mock-memory-v-placa.jpg` · vertical (pareja)
- `photo-screen-h-final.png` · pantalla de foto familiar

### Pruebas
1. Texto legible sobre fondo claro (escudo) y sobre ropa oscura.
2. Nombre largo (ej. "Familia Rodríguez Villarreal"): la placa crece con el texto y no se sale de la imagen.
3. La placa no tapa caras (queda en la franja inferior, a la altura de piernas o cintura).
