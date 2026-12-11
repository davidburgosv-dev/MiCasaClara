# Revisión técnica V2 — 11-12-2026
Base V1: e4edb54f342a695e37c9b0576b7c46eaf3745838.
V2 SHA-256: ac8201a65fb5678ec62b0245fd0e40e53bda6dc65baa7750bcf3c706f6181d9c.
| Cambio | Estado observable | Pendiente |
|---|---|---|
| R01 Editar guardado | Lógica: conserva ID y fecha, evita duplicado; 5/5 usuarios fallaron en V1 al intentar edición | Repetir tarea con usuarios en V2 |
| R02 Corregir desde revisión | Acciones Cambiar presentes en código | Recorrido visual y comparación de tiempos |
| R03 Datos dañados | Lógica conserva datos dañados antes de escribir | Comprobar aviso y descarga en navegador |
| R04 Barra y ampliación | ResizeObserver y cambio de barra a estática presentes en código | Prueba visual al 200 % |
| R05 Lenguaje, exportación, ayuda | Textos de copia y orientación presentes; exportación genera archivo en simulación | Confirmar comprensión y anuncio del aviso |
| R06 Control deshabilitado | Estilo diferenciado en fuente | Verificación visual y contraste |
Nueva ejecución independiente asistida por IA: V1 10/12, V2 12/12 en DOM y almacenamiento simulados. Resultado histórico de V2: 34 comprobaciones reportadas; no se presenta como nueva ejecución. V2 sin publicación ni prueba nueva en navegador real. Pendientes: zoom 200 %, lector de pantalla nativo y evaluación de UX con V2. No se afirma conformidad WCAG integral.
