# Evaluación de accesibilidad — MiCasa Clara (versión base `e4edb54`)

**Referencia normativa:** WCAG 2.2, nivel A y AA (W3C, 2024; Recomendación del 12-12-2024). El resultado **no** constituye una declaración de conformidad WCAG integral: se aplicaron técnicas específicas sobre un conjunto definido de pantallas.

**Estado:** la parte **automatizada/instrumental** está ejecutada (09-12-2026). Las verificaciones **manuales** con navegador real, teléfono y lector de pantalla quedan pendientes (sección 5) y debe realizarlas un integrante.

## 1. Alcance y entorno

| Dato | Valor |
|---|---|
| Archivo | `MiCasaClara.html` — blob `510cfd40200bc2f62ffddeec23a1bfda0324caa0` (commit `e4edb54`) |
| Navegador | Chromium 158.0.8127.107, sin interfaz (headless), controlado con Playwright para Python |
| Viewports | 390 × 844 (móvil, táctil), 320 × 640 (móvil pequeño), 1280 × 900 (escritorio) |
| Datos | Solo ficticios, en contextos de navegador aislados, servidos desde `http://127.0.0.1` |
| Estados revisados | Inicio, paso 1, paso 1 con selección, paso 2 con error, paso 3, paso 4 (revisión), confirmación, Mis registros (vacío, con 1 y con 10 registros), detalle, Ayuda |
| Script reproducible | `scripts/inspeccion.py` → `evidencias/inspeccion-tecnica-e4edb54.json` y capturas `evidencias/EV-TEC-*.png` |
| Ejecución | Inspección automatizada preparada y ejecutada con apoyo de IA (ver declaración de uso de IA). Las mediciones son reproducibles con el script. |

## 2. Técnica 1 — Navegación por teclado

**Procedimiento.** En cada pantalla se pulsó Tab (y Shift+Tab en la lista larga) y en cada paso se registró el elemento enfocado, su estilo de contorno, su posición y si otro elemento lo tapaba (`elementFromPoint`). Las habitaciones se activaron con Espacio y los botones con Enter. Se comprobó adónde va el foco al cambiar de pantalla y al validar.

| ID | Pantalla | Criterio WCAG | Verificación | Resultado | Evidencia |
|---|---|---|---|---|---|
| AC-01 | Todas | 2.4.3 Orden del foco (A) | El orden sigue la lectura: contenido principal → Atrás/Cancelar → Continuar → navegación inferior. En el paso 1: Baño, Cocina, Dormitorio, Sala, Patio, Otro (fila por fila) | **Cumple** | JSON `teclado.*` |
| AC-02 | Todas | 2.4.7 Foco visible (AA) | Todos los controles muestran contorno sólido de 3 px `#9a4c00`. Encabezados y error enfocados: 2 px. Contraste del contorno contra blanco: 6,16:1 | **Cumple** | EV-TEC-03 |
| AC-03 | Paso 1, todos los botones | 2.1.1 Teclado (A) | Espacio sobre «Dormitorio» → `aria-pressed="true"` y el foco se mantiene en la tarjeta. Enter activa Continuar/Guardar | **Cumple** | JSON `verificaciones.espacio_activa_habitacion` |
| AC-04 | Todas | 2.1.2 Sin trampas (A) | Tras el último control, Tab sale a la interfaz del navegador y vuelve al primer campo. No hay bloqueos | **Cumple** | JSON `teclado.paso2_tab` |
| AC-05 | Cambio de pantalla y validación | 2.4.3, 3.3.1 Identificación de errores (A), 4.1.2 | Al cambiar de pantalla el foco pasa al `h1`. Al validar con campos vacíos el foco va al mensaje («Escribe un nombre y una descripción del problema.», `role="alert"`) y los campos se marcan con `aria-invalid="true"` | **Cumple** (anuncio con lector: pendiente AC-P2) | EV-TEC-04 |
| AC-06 | Mis registros con 10 registros | 2.4.11 Foco no oculto (AA) | Con texto al 100 %, ningún elemento enfocado quedó bajo la barra inferior fija (`scroll-padding-bottom: 96px`), avanzando y retrocediendo | **Cumple** | EV-TEC-12, JSON `teclado.lista_larga_*` |
| AC-07 | Eliminar y abandonar borrador | 2.1.1 | Los diálogos son `confirm()` nativos del navegador. En modo headless no se pueden operar con teclado real | **No verificado** → AC-P4 | — |

## 3. Técnica 2 — Contraste de color

**Procedimiento.** En 11 estados de pantalla se recorrieron todos los nodos de texto visibles. Para cada uno se obtuvo el color de texto computado y el **fondo efectivo**, componiendo los fondos de los ancestros con su transparencia. Se calculó la luminancia relativa sRGB linealizada (v ≤ 0,04045 → v/12,92; si no, ((v+0,055)/1,055)^2,4; L = 0,2126R + 0,7152G + 0,0722B) y la razón (L₁ + 0,05)/(L₂ + 0,05). Umbral 4,5:1 para texto normal y 3:1 para texto grande (≥ 24 px, o ≥ 18,66 px en negrita) y componentes no textuales.

Resultado: **131 mediciones, 20 combinaciones distintas color/fondo/tamaño**. Además se verificaron a mano el texto escrito en los campos, el texto de ejemplo (*placeholder*) y los componentes no textuales.

| ID | Elemento | Primer plano / fondo | Razón | Umbral | Resultado |
|---|---|---|---:|---:|---|
| AC-08 | Texto principal y títulos | `#17323b` / `#ffffff` | 13,50 | 4,5 | Cumple |
| | Encabezado de marca | `#ffffff` / `#123f47` | 11,49 | 4,5 | Cumple |
| | Subtítulo de marca | `#d4e8e9` / `#123f47` | 9,04 | 4,5 | Cumple |
| | Botón principal | `#ffffff` / `#146c74` | 6,13 | 4,5 | Cumple |
| | Botón secundario | `#174750` / `#eef4f5` | 9,20 | 4,5 | Cumple |
| | Botón eliminar | `#9b2319` / `#fff2f0` | 7,25 | 4,5 | Cumple |
| | Párrafos | `#47616a` / `#ffffff` | 6,59 | 4,5 | Cumple |
| | Textos de ayuda (*hint*) | `#4d6570` / `#ffffff` | 6,16 | 4,5 | Cumple |
| | Rótulos del resumen (`dt`, 13,3 px) | `#556d76` / `#ffffff` | **5,48** (mínimo medido) | 4,5 | Cumple |
| | Texto de ejemplo (*placeholder*) | `#526972` / `#ffffff` | 5,80 | 4,5 | Cumple |
| | Mensaje de error | `#ad2424` / `#ffffff` | 6,87 | 4,5 | Cumple |
| | Aviso | `#66491f` / `#fff8e6` | 7,81 | 4,5 | Cumple |
| | Estado «Registrado localmente» | `#234a79` / `#e7effd` | 7,80 | 4,5 | Cumple |
| | Navegación activa / inactiva | `#09646b` · `#38565f` / `#ffffff` | 6,89 · 7,88 | 4,5 | Cumple |
| | Rótulo de sección (*eyebrow*) | `#3c696e` / `#ffffff` | 6,11 | 4,5 | Cumple |
| AC-09 | Borde de campos y tarjetas | `#658288` / `#ffffff` | 4,12 | 3 | Cumple (1.4.11) |
| | Borde de tarjeta seleccionada | `#126d75` / `#ffffff` | 6,05 | 3 | Cumple |
| | Indicador de foco | `#9a4c00` / `#ffffff` | 6,16 | 3 | Cumple |
| | Segmento de progreso completado | `#146c74` / `#ffffff` | 6,13 | 3 | Cumple |
| | Segmento de progreso pendiente | `#dce7e8` / `#ffffff` | 1,26 | 3 | No aplica: el avance también se informa con el texto «Paso N de 4» y `aria-valuetext` |
| | Borde del botón eliminar | `#eac2be` / `#ffffff` | 1,62 | 3 | No aplica: el botón se identifica por su texto y su fondo |
| AC-10 | Selección y error sin depender solo del color | — | — | 1.4.1 (A) | **Cumple**: la selección suma texto «✓ Seleccionada», fondo, borde y `aria-pressed`; el error suma mensaje textual |

Los 14 pares calculados en la revisión previa se recalcularon y **coinciden con dos decimales**. El botón «Exportar» deshabilitado conserva el mismo contraste que el habilitado (9,20:1). Los controles inactivos están exentos de 1.4.3, pero que no se distinga su estado se trata como problema de usabilidad (ver análisis heurístico).

## 4. Técnica complementaria — Reflujo y ampliación de texto

**Procedimiento.** A 320 × 640 se fijó el tamaño de fuente raíz en 16, 24 y 32 px (100 %, 150 % y 200 %). Esto simula una ampliación **solo del texto**, como la opción «Ampliar solo el texto» de Firefox, porque el CSS usa `rem` para la tipografía y `px` para los espacios. Luego se desplazó hasta el final del paso 2 y se midió la posición del botón «Continuar» respecto de la barra de navegación fija.

| ID | Pantalla | Criterio WCAG | Hallazgo | Impacto | Resultado | Evidencia |
|---|---|---|---|---|---|---|
| AC-11 | Todas, 320 px | 1.4.10 Reflujo (AA) | Con texto al 100 % no hay desplazamiento horizontal | — | **Cumple** | JSON `texto_ampliado…16px` |
| AC-12 | Paso 2 (y en general, el asistente) | 1.4.4 Cambio de tamaño del texto (AA); 2.4.11 | Al 150 % la barra inferior mide 115 px y tapa 11 px del botón (aún pulsable). **Al 200 % mide 152 px y cubre por completo «Atrás» y «Continuar», incluso con la página desplazada al final**: el punto central del botón devuelve la barra de navegación. Además aparece desplazamiento horizontal y las etiquetas de navegación se parten («Ayud/a»). Causa: la barra es `position: fixed` y la reserva inferior del contenido es fija en píxeles (`padding-bottom: 104px`), mientras el texto escala | Una persona que amplía el texto no puede avanzar ni guardar: **bloquea la tarea principal** en esa condición | **No cumple** (en condición simulada; confirmar en AC-P3) | EV-TEC-15, EV-TEC-16 |

**Recomendación AC-12:** calcular la reserva inferior según la altura real de la barra (`padding-bottom` en `rem`, o medir la barra con JS), o hacer la barra estática cuando el texto se agranda, y permitir que las etiquetas pasen a dos líneas sin partir palabras.

## 5. Herramienta automática (complementaria)

| ID | Herramienta | Resultado |
|---|---|---|
| AC-13 | axe-core 4.14.1 (etiquetas `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa`, `wcag22aa`) en 10 estados | **0 infracciones**. La regla `color-contrast` quedó «incompleta» (axe no pudo decidir), y por eso se reemplazó por el cálculo manual de la sección 3. Un resultado automático limpio no garantiza accesibilidad |

## 6. Verificaciones manuales pendientes (las realiza un integrante)

| ID | Qué hacer | Cómo registrar |
|---|---|---|
| AC-P1 | Recorrer T01–T03 **solo con teclado** en Safari de macOS. Antes, activar *Safari → Ajustes → Avanzado → «Pulsar Tab para resaltar cada ítem de una página web»* (si no, Tab no pasa por los botones). Repetir en Chrome | Tabla: pantalla, control, tecla, esperado, observado, resultado, captura `EV-AC-P1-xx.png` |
| AC-P2 | VoiceOver (Cmd+F5): escuchar el anuncio del encabezado al cambiar de paso, el mensaje de error, el estado «seleccionado» de la habitación y el progreso «Paso N de 4» | Transcribir lo anunciado; resultado por elemento |
| AC-P3 | En el teléfono de pruebas, subir el tamaño de texto del sistema al máximo y usar el zoom del navegador; en Firefox de escritorio, Ver → Zoom → «Ampliar solo el texto» al 200 %. Confirmar o descartar AC-12 | Capturas `EV-AC-P3-xx.png` |
| AC-P4 | Eliminar un registro y abandonar un borrador usando solo teclado: Tab/Enter para aceptar y Esc para cancelar en los diálogos | Resultado y captura |

## 7. Síntesis

- **Fortalezas verificadas:** operación completa por teclado sin trampas; foco visible y bien gestionado entre pantallas y errores; contraste de texto holgado (mínimo 5,48:1); componentes no textuales sobre 3:1; información que no depende solo del color; reflujo correcto a 320 px.
- **Barrera detectada:** AC-12 (texto ampliado → la barra fija tapa los botones del asistente). Prioridad alta propuesta por afectar la tarea principal; frecuencia ND, porque depende de que la persona use ampliación de texto.
- **No verificado aún:** lector de pantalla, Safari, teléfono físico y diálogos nativos.
