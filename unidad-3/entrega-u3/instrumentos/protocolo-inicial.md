> **Nota:** este es el protocolo **planificado** al inicio de la Unidad 3. La ejecución real difirió: cuestionario en línea, sesiones facilitadas por David (U01) y Pablo (U02–U05), sin cronometraje independiente ni pensamiento en voz alta sistemático. El método efectivamente aplicado está en [`../planificacion.md`](../planificacion.md). Las herramientas de sesión que se mencionan (`preparar-sesion.html`, `registro-sesiones.html`) no se publican.

# Plan de evaluación — MiCasa Clara (Unidad 3)

**Título:** Evaluación integral de usabilidad, accesibilidad y propuesta de rediseño del prototipo interactivo MiCasa Clara
**Asignatura:** Interacción Humano Computador · Universidad Mayor · Escuelas de Ingeniería
**Equipo:** David Burgos Vargas, Felipe Farías, Pablo González *(confirmar nombres completos antes de la entrega)*
**Estado del documento:** planificación propuesta. Los campos marcados `[COMPLETAR]` se llenan con lo que realmente se haga.

---

## 1. Contexto y objeto evaluado

MiCasa Clara es el prototipo móvil de la Unidad 2. Sirve para que una persona que recibe una vivienda nueva registre observaciones (defectos de terminaciones) sin vocabulario técnico. La ficha está guiada por habitaciones en cuatro pasos: habitación → descripción → fotografía opcional → revisión. Las observaciones se consultan después en «Mis registros».

| Dato | Valor |
|---|---|
| Versión evaluada (línea base) | `MiCasaClara.html`, commit `e4edb54` de `main` (17-11-2026), último cambio del HTML en `5f030c0` |
| Repositorio | https://github.com/davidburgosv-dev/MiCasaClara |
| Tecnología | HTML/CSS/JS autónomo, sin servidor; datos en `localStorage` del navegador |
| Funciones en alcance | Inicio, asistente de 4 pasos, validación, guardado local, Mis registros, detalle, eliminación con confirmación, exportación JSON, Ayuda |
| Fuera de alcance | Envío a constructora, cuentas, sincronización, almacenamiento de fotografías (solo guarda el nombre del archivo) |

La versión base no se modifica durante la evaluación. Cualquier rediseño se guarda como archivo aparte (`rediseno/` en esta carpeta).

## 2. Carácter de la evaluación

La actividad académica es **sumativa**, porque califica el trabajo de la unidad. La evaluación del prototipo tiene, en cambio, propósito **formativo**: busca detectar problemas mientras el diseño todavía puede cambiar e iterar (material docente del 23-11-2026, diapositiva 10).

## 3. Objetivos

**Objetivo general.** Evaluar la usabilidad, la experiencia de uso y la accesibilidad del prototipo MiCasa Clara mediante métodos con expertos y con personas usuarias, e identificar y priorizar con evidencia los problemas de interacción que fundamenten su rediseño.

**Objetivos específicos.**
1. Aplicar las diez heurísticas de Nielsen (1994) con evaluadores independientes y consolidar los hallazgos con severidad 0–4.
2. Observar a 3–5 personas usuarias realizando tareas realistas y registrar los hallazgos por paso, con evidencia y severidad.
3. Medir eficacia (tasa de éxito), eficiencia (tiempo en tarea, errores, pasos) y percepción (SUS; SEQ como complemento).
4. Verificar la accesibilidad con al menos dos técnicas: navegación por teclado y contraste de color (más ampliación de texto como técnica complementaria).
5. Integrar los resultados cualitativos y cuantitativos y priorizar los problemas según severidad y frecuencia.
6. Proponer al menos tres cambios de diseño trazables a la evidencia y documentar el ciclo en el mismo repositorio GitHub.

## 4. Preguntas de evaluación

| # | Pregunta | Cómo se responde |
|---|---|---|
| P1 | ¿Las personas registran una observación sin ayuda? | T01: tasa de éxito autónomo, tiempo, errores |
| P2 | ¿Comprenden las etapas del asistente y lo que pide cada campo? | Think-aloud y errores en T01/T02, ítems SUS 3 y 10 |
| P3 | ¿Pueden corregir información antes y después de guardar? | T02 y T04 |
| P4 | ¿Encuentran y verifican una observación ya guardada? | T03 |
| P5 | ¿Qué dificultades afectan la eficacia y la eficiencia? | Bitácora de hallazgos US-xx y métricas |
| P6 | ¿Cómo perciben la facilidad de uso? | SUS (y SEQ por tarea) + entrevista de cierre |
| P7 | ¿Existen barreras de teclado, contraste o ampliación de texto? | Evaluación de accesibilidad AC-xx |
| P8 | ¿Qué problemas deben atenderse primero? | Matriz severidad × frecuencia |

## 5. Métodos y justificación

| Método | Tipo | Por qué |
|---|---|---|
| Evaluación heurística (pauta docente, 3 evaluadores del equipo) | Inspección por expertos, sin participantes | Barata y rápida. Cubre todas las pantallas, incluidas funciones que las tareas no tocan (exportar, eliminar, errores de almacenamiento). Material del 23-11-2026, diapositivas 22–25 |
| Prueba de usabilidad moderada con think-aloud | Entorno controlado con participantes | Permite observar comportamiento real y causas de las dificultades. El material docente la asocia a la prueba moderada (30-11-2026, diapositiva 6) |
| Métricas de desempeño y actitud | Cuantitativo | Tasa de éxito, tiempo, errores y pasos (Albert y Tullis, 2013, citado en material docente); SUS de 10 ítems con referencia ≈ 68 |
| Accesibilidad: teclado + contraste + ampliación de texto | Inspección técnica y manual | Exigencia mínima de dos técnicas. Criterios WCAG 2.2 nivel AA |

**Enfoque mixto.** Lo cualitativo (comentarios, comportamientos, causas) explica lo cuantitativo (cuánto, cuánto tarda, con qué frecuencia).

**Evaluadores ≠ participantes.** Los tres integrantes evalúan heurísticamente. Las personas usuarias son externas al equipo. Un integrante no puede ser participante.

## 6. Participantes

| Aspecto | Definición |
|---|---|
| Número | 5 personas (mínimo aceptable 3, de acuerdo con la ficha: 3 a 5) |
| Perfil | Adultas (18+), que hayan recibido o revisado una vivienda (nueva o usada, propia o arrendada) o que se proyecten haciéndolo; usan smartphone habitualmente |
| Diversidad buscada | Al menos 1 persona de 50+ años o con baja confianza digital; al menos 1 sin estudios técnicos de construcción ni informática |
| Exclusión | Integrantes del equipo; estudiantes de IHC de la sección; personas que ya vieron el prototipo; personas que participaron en el piloto |
| Reclutamiento | Conveniencia (familiares, conocidos, compañeros de otras carreras). Se informa como limitación |
| Identificación | Códigos U01–U05. Ningún nombre en archivos del repositorio |
| Ficha anónima | Rango etario, experiencia con smartphone (baja/media/alta), experiencia recibiendo vivienda (sí/no), dispositivo, fecha. Ver `ficha-participante.md` |

## 7. Tareas y criterios de éxito

Las tareas se redactan como escenarios y no nombran botones (material docente 30-11-2026, diapositiva 4). Detalle en `tareas.md`.

| Tarea | Escenario (se lee al participante) | Éxito observable | Fracaso |
|---|---|---|---|
| T01 Registrar | «Estás revisando una vivienda recién recibida. En el dormitorio detectas una grieta en una pared. Deja registrada esta observación.» | Se guarda un registro con habitación Dormitorio, nombre y descripción coherentes con la grieta | Abandona, se agotan 5 min, o lo guardado no corresponde (otra habitación o sin la grieta) |
| T02 Corregir antes de guardar | «Encuentras una filtración en el baño. Regístrala.» *(Al llegar a la revisión, el moderador lee:)* «Te acabas de dar cuenta de que la filtración está junto a la ducha. Asegúrate de que quede indicado antes de terminar.» | El registro guardado (Baño) menciona «ducha» en ubicación o descripción, y no se perdió lo escrito | Guarda sin la corrección, pierde los datos o se agota el tiempo |
| T03 Consultar | «Necesitas contarle a la inmobiliaria lo de la grieta del dormitorio. Busca esa observación y revisa lo que quedó anotado.» | Abre el detalle del registro correcto | No lo encuentra o abre otro y lo da por bueno |
| T04 Corregir después de guardar *(recomendada)* | «Al volver a mirar, notas que la grieta del dormitorio en realidad está dentro del clóset. Haz que tu registro lo refleje.» | Existe un registro del dormitorio con «clóset» (por la vía que la persona encuentre, incluida borrar y volver a crear) | Desiste o deja el registro sin el dato |

- **Tiempo límite:** 5 min por tarea (ajustar según el piloto).
- **Clasificación de resultados:** `Éxito sin ayuda` · `Éxito con ayuda` · `Fracaso` · `No evaluable` (interrupción externa o falla técnica ajena a la interfaz).
- **Ayuda:** solo si la persona lo pide dos veces o queda bloqueada más de 90 s. Se registra el contenido exacto de la ayuda.
- **Error observable:** acción que no acerca al objetivo y que la persona debe deshacer (abrir una sección equivocada, validación fallida, borrar algo sin querer, elegir otra habitación).
- **Pasos óptimos** (se cuentan solo las activaciones de botones; escribir y tocar campos de texto no cuenta): T01 = 6 (Registrar problema → Dormitorio → Continuar → Continuar → Continuar → Guardar registro). T02 = 10 (los 6 del registro más Atrás ×2 y Continuar ×2 desde la revisión). T03 = 2 desde Inicio (Mis registros → registro). T04: la versión base no permite editar, así que no hay camino directo. La vía más corta es eliminar y volver a crear: Mis registros → registro → Eliminar → Aceptar → Inicio → Registrar problema → Dormitorio → Continuar ×3 → Guardar = 11. Confirmar en el piloto.

**Datos de sesión.** Con `herramientas/preparar-sesion.html` se cargan seis registros ficticios previos (otras habitaciones), para que «Mis registros» no tenga solo uno o dos elementos y T03 sea realista. Si T01 falla, se carga el registro de respaldo de la grieta sin mostrar la navegación, y se anota en la bitácora.

## 8. Procedimiento de la sesión (20–25 min)

1. Preparación (sin participante): ejecutar `preparar-sesion.html` → «Sesión nueva», comprobar Inicio y abrir la planilla o `registro-sesiones.html`.
2. Bienvenida y consentimiento (3 min). Guion en `guion-moderador.md`.
3. Ficha anónima (1 min).
4. Práctica de think-aloud con un objeto neutro (1 min).
5. T01 → T02 → T03 → T04, una a la vez. Escenario impreso + lectura. Cronómetro desde que termina la lectura hasta éxito, abandono o límite (12–16 min).
6. SEQ tras cada tarea (opcional, 5 s).
7. SUS al final de todas las tareas (3 min).
8. Entrevista breve de cierre (3 min).
9. Agradecimiento. Borrar datos de la sesión (`preparar-sesion.html` → «Vaciar»).

## 9. Entorno, dispositivos y roles

| Elemento | Plan | Real |
|---|---|---|
| Modalidad | Presencial, moderada | `[COMPLETAR: presencial / remota por videollamada]` |
| Dispositivo | Smartphone del equipo (preferente) o notebook con vista móvil | `[COMPLETAR por sesión: modelo, SO, navegador y versión]` |
| Acceso al prototipo | GitHub Pages (si se habilita) o archivo local en el dispositivo | `[COMPLETAR]` |
| Versión | Commit `e4edb54` (verificar SHA-1 del archivo antes de cada sesión) | `[COMPLETAR]` |
| Moderador/a | Lee escenarios, conduce, ayuda solo según criterio | `[COMPLETAR por sesión]` |
| Observador/a | Cronometra, cuenta errores y pasos, transcribe frases textuales | `[COMPLETAR por sesión]` |
| Evidencia | Notas, capturas de pantalla anonimizadas; grabación de pantalla solo con consentimiento | `[COMPLETAR]` |

**Propuesta de roles (por confirmar en equipo; no se atribuye nada hasta que ocurra):** David — evaluación heurística E1, verificación de accesibilidad e informe; Felipe — evaluación heurística E2, moderación de sesiones; Pablo — evaluación heurística E3, observación, registro de evidencias y prototipo iterado. Todos participan en la consolidación.

## 10. Consideraciones éticas

- Consentimiento informado separado para participar, tomar notas y capturas, y grabar (la grabación se puede rechazar sin dejar de participar).
- Solo datos ficticios en el prototipo. No se pide dirección ni datos de viviendas reales.
- No se publican firmas, voces, rostros ni nombres. Los consentimientos firmados se guardan fuera del repositorio (custodia: `[COMPLETAR integrante]`) y se eliminan al cerrar la asignatura.

## 11. Prueba piloto

- Una sesión completa con una persona externa que **no** participa después.
- Se comprueba: comprensión de los escenarios, el tiempo límite, el momento de la intervención en T02, el funcionamiento de `preparar-sesion.html` en el dispositivo real, la exportación del registro de sesiones y la duración total.
- Los datos del piloto **no** se suman a los resultados. Si cambia el protocolo, se documenta el cambio en `protocolo-pruebas.md` (sección «Cambios tras el piloto»).

## 12. Plan de análisis (anticipado)

1. Heurística: checklist y hojas E1–E3 → consolidación C-xx en la pauta → severidad promedio.
2. Usuarios: bitácoras → hallazgos US-xx con paso, evidencia y severidad.
3. Métricas: tasa de éxito autónoma (éxitos sin ayuda / intentos válidos × 100) y asistida por separado; tiempo medio de los éxitos; errores; SUS individual y promedio; SEQ por tarea.
4. Accesibilidad: tabla AC-xx (técnica, criterio WCAG, resultado).
5. Consolidación HE + US + AC → H-xx sin duplicados, conservando los IDs de origen.
6. Priorización: P = S × F (S = severidad consensuada 0–4; F = afectados/expuestos). Severidad 4 = crítica aunque F sea baja. F no medida = ND (nunca 0).
7. Rediseño de ≥ 3 hallazgos priorizados, con criterio de aceptación y validación.

## 13. Limitaciones previstas

- Muestra pequeña y por conveniencia: los resultados no son generalizables. Con 5 personas, una persona equivale a 20 puntos porcentuales.
- El think-aloud alarga los tiempos. Se interpretan como relativos, no como tiempos de uso real.
- Los evaluadores heurísticos son estudiantes del mismo equipo que diseñó el prototipo (posible sesgo de familiaridad).
- Contexto controlado: no se evalúa el uso real dentro de una vivienda (luz, movimiento, interrupciones).
- Las verificaciones automáticas de accesibilidad no equivalen a conformidad WCAG integral.

## Referencias del plan

Ver `../README.md` (sección Referencias).
