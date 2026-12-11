# MiCasa Clara

**Universidad Mayor — Interacción Humano Computador — Evaluaciones sumativas, Unidades 2 y 3**

**Integrantes:** David Burgos Vargas, Felipe Farías y Pablo González.

## Presentación del proyecto

MiCasa Clara es un prototipo móvil interactivo que propone facilitar el registro personal de observaciones detectadas al recibir una vivienda nueva. Su diseño busca que una persona sin conocimientos de construcción pueda identificar la habitación, describir un problema con palabras cotidianas y consultar sus anotaciones posteriormente.

El proyecto aplica las actividades de diseño de interacción solicitadas en la unidad: descubrimiento de requisitos, comparación de alternativas, modelo conceptual, metáfora de interfaz, tipos de interacción, arquitectura de información, flujo, diseño visual-emocional y prototipado.

## Objetivo

Diseñar una interfaz móvil de registro de observaciones que priorice accesibilidad, claridad, prevención de errores y sensación de control de la persona usuaria.

## Solución y recorrido principal

1. Abrir **Registrar problema** desde la pantalla de inicio.
2. Seleccionar la habitación de la vivienda.
3. Describir la observación e indicar opcionalmente su ubicación específica.
4. Seleccionar opcionalmente un archivo de imagen: el prototipo conserva únicamente su **nombre**, no la imagen.
5. Revisar los datos y guardar la observación localmente.
6. Consultar el registro desde **Mis registros**, ver el detalle, eliminarlo con confirmación o exportar los datos en JSON.

La metáfora de interfaz es una **ficha de inspección guiada por habitaciones**. Divide la tarea en decisiones pequeñas y utiliza etiquetas cercanas al lenguaje cotidiano.

## Arquitectura de información y flujo de usuario

La organización de contenidos, las etiquetas principales y el recorrido para registrar y consultar observaciones están documentados en detalle en [`Arquitectura_Informacion_y_Flujo.md`](Arquitectura_Informacion_y_Flujo.md), que incluye el mapa de contenidos, el inventario de etiquetas, los flujos de registro y consulta, y una revisión de la claridad de las pantallas, los botones y los pasos con sus oportunidades de mejora. La estructura es poco profunda, con tres secciones principales, Inicio, Mis registros y Ayuda, y un asistente de cuatro pasos que mantiene a la persona a uno o dos toques de su objetivo.

## Ejecución del prototipo

1. Abrir el archivo `MiCasaClara.html` en un navegador actual, preferentemente desde un equipo o teléfono.
2. Seleccionar **Registrar problema** y completar los pasos guiados.
3. Revisar el mensaje de confirmación y entrar a **Mis registros**.
4. Para explorar las funciones adicionales, consultar **Ayuda**, revisar un detalle y probar la exportación JSON.

No necesita servidor, instalación de paquetes ni conexión con servicios externos. La persistencia depende del almacenamiento local que permita el navegador.

## Funcionalidades implementadas

- Navegación entre **Inicio**, **Mis registros** y **Ayuda**.
- Formulario guiado en cuatro pasos, con avance, retroceso y revisión.
- Selección de habitación, descripción, ubicación opcional y nombre de archivo de imagen opcional.
- Validación de campos obligatorios y mensajes de error.
- Guardado de observaciones de texto en `localStorage`.
- Listado y visualización detallada de registros.
- Eliminación previa confirmación y exportación de datos en JSON.
- Diseño adaptable a pantallas móviles, botones visibles, etiquetas y foco de teclado.

## Alcance y consideraciones de privacidad

Este desarrollo es un **prototipo académico**, no un servicio de posventa de una constructora. Las anotaciones son locales: no se envían, tramitan ni sincronizan solicitudes de garantía o reparación; «Registrado localmente» no indica un avance de reparación.

El prototipo **no guarda fotografías**, sino únicamente sus nombres. Los datos pueden perderse al borrar el almacenamiento local o cambiar de navegador o dispositivo. Para una demostración se recomienda usar datos ficticios y no incorporar información personal sensible.

Las decisiones de accesibilidad se inspiran en WCAG 2.2 y principios de usabilidad; no constituyen una certificación de conformidad ni sustituyen la evaluación con usuarios.

## Metodología y evidencias

El informe presenta el problema y los requisitos como **hipótesis iniciales de diseño**, y compara dos alternativas conceptuales. Los tres escenarios de personas incluidos en el informe son **ejemplos simulados para ilustrar situaciones posibles**, no entrevistas ni testimonios.

Se efectuó una comprobación técnica automatizada del flujo en Chromium con datos ficticios y almacenamiento simulado. Esta comprobación no acredita pruebas con personas ni persistencia entre sesiones. La investigación de campo y las pruebas de usabilidad se describen en el informe como actividades propuestas, sin atribuir resultados no observados.

El repositorio conserva los documentos del proyecto y permite consultar las versiones del trabajo.

## Unidad 3: evaluación e iteración

La Unidad 3 evalúa este prototipo (V1, commit `e4edb54`) y propone su iteración a partir de evidencia: evaluación heurística con las diez heurísticas de Nielsen (12 hallazgos consolidados), prueba con cinco personas usuarias, métricas de desempeño y actitud, verificación de accesibilidad (teclado, contraste y ampliación de texto), análisis, matriz de priorización severidad × frecuencia y rediseño.

- Índice y trazabilidad: [`unidad-3/entrega-u3/README.md`](unidad-3/entrega-u3/README.md)
- Prototipo original (sin cambios): [`MiCasaClara.html`](MiCasaClara.html)
- Prototipo iterado V2: [`unidad-3/entrega-u3/rediseno/MiCasaClara-v2.html`](unidad-3/entrega-u3/rediseno/MiCasaClara-v2.html)
- Resultados principales: 15 de 20 intentos exitosos sin ayuda (75 %); T01–T03 con 100 % y T04 (corregir una observación guardada) con 0 %, porque V1 no permite editar. SUS promedio 88/100 (referencia ≈ 68). Hallazgo prioritario H-01 (edición ausente, S3, 5/5 usuarios), seguido de H-03 (barra inferior con texto ampliado) y H-02 (datos dañados sin aviso).
- Aportes: cada integrante publicó su parte desde su propia cuenta (ver historial de commits y `aporte-*.md`). Las capturas de participantes y los cuestionarios originales no se publican.

## Archivos del proyecto

| Archivo | Contenido |
|---|---|
| [`Trabajo_1_ Interacción-humano_computador.docx`](<Trabajo_1_ Interacción-humano_computador.docx>) | Informe académico, nueve apartados exigidos, comparación de alternativas, análisis y anexos. |
| [`MiCasaClara.html`](MiCasaClara.html) | Prototipo interactivo de la Unidad 2 (versión base evaluada en la Unidad 3, commit `e4edb54`). |
| [`unidad-3/entrega-u3/`](unidad-3/entrega-u3/README.md) | Evaluación integral de la Unidad 3: planificación, heurística, pruebas con usuarios, métricas, accesibilidad, análisis, priorización y rediseño. |
| `proceso/`, `pruebas/` | Revisión del issue #1, pruebas técnicas y capturas de la Unidad 2. |
| `README.md` | Descripción, ejecución, alcance y documentación técnica. |
| `Resumen_MiCasa_Clara.md` | Síntesis y matriz de trazabilidad de la rúbrica. |
| [`Arquitectura_Informacion_y_Flujo.md`](Arquitectura_Informacion_y_Flujo.md) | Mapa de contenidos, etiquetas, flujo de usuario y revisión de claridad (apartado 6). |

## Referencias

- Moran, K., y Gordon, K. (2023, 25 de junio). *How to conduct a heuristic evaluation*. Nielsen Norman Group. https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/
- Nielsen, J. (1994, 24 de abril; revisado el 30 de enero de 2024). *10 usability heuristics for user interface design*. Nielsen Norman Group. https://www.nngroup.com/articles/ten-usability-heuristics/
- Universidad Mayor. (2026a). *Ficha de actividad: Interacción Humano Computador, Unidad 2* [Material de asignatura].
- Universidad Mayor. (2026b). *Ficha de actividad: Interacción Humano Computador, Unidad 3* [Material de asignatura].
- World Wide Web Consortium. (2024). *Web Content Accessibility Guidelines (WCAG) 2.2* [Recomendación W3C, 12 de diciembre de 2024]. https://www.w3.org/TR/WCAG22/
