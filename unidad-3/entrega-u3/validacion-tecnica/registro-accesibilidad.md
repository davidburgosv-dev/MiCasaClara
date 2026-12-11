# Verificación complementaria de accesibilidad V1 — 11-12-2026
Entorno: Chrome remoto, interfaz pública https://micasa-clara-v1-prueba.merelatte32.chatgpt.site/; viewport 1363×936 CSS px, DPR=1. Prototipo V1 publicado anteriormente desde commit e4edb54f342a695e37c9b0576b7c46eaf3745838. Ejecución asistida y automatizada por IA mediante teclas reales en navegador; no evaluación humana, no prueba con lector de pantalla nativo. 
Se partió de cero registros, se creó uno con datos ficticios «QA Accesibilidad 11-12» en almacenamiento local del navegador de prueba. No se enviaron datos a constructora ni se modificó GitHub.
| ID | Resultado | Observación |
|---|---|---|
| AC-P01 | Cumple en recorrido probado | Tab, Shift+Tab, Enter y Espacio: inicio, selección, formulario, foto opcional, revisión, guardado y consulta. Registro ficticio QA Accesibilidad 11-12. |
| AC-P02 | Cumple en estados observados | Contorno visible en inicio, títulos, campo de texto y errores. No se observó ocultación por barra inferior en 1363×936 a escala del navegador sin cambio. |
| AC-P03 | Bloqueado | Ctrl+Plus/Ctrl+= no cambiaron el viewport (1363×936) ni DPR=1; no se confirmó 200 %. AC-12 histórico se conserva. |
| AC-P04 | Parcial | Árbol de accesibilidad: títulos, indicador de avance, botones, campos con etiquetas. DOM: required en title/description, aria-invalid=true, aria-describedby apunta al error, role=alert y foco en error. VoiceOver no disponible; no se verificó anuncio auditivo. |
| AC-P05 | Cumple en casos probados | Al continuar sin habitación: «Selecciona una habitación para continuar». Sin nombre y descripción: «Escribe un nombre y una descripción del problema». Foco en aviso y texto, no solo borde rojo. Se corrigieron campos y se guardó. |

## Datos DOM observados tras validación
- title: required=true, aria-invalid=true, aria-describedby="title-hint error"; etiqueta Nombre breve del problema *.
- location: required=false; etiqueta ¿En qué parte exacta? (opcional).
- description: required=true, aria-invalid=true, aria-describedby="description-hint error"; etiqueta Describe lo que ocurre *.
- Mensaje: p#error, role=alert, tabindex=-1; foco DOM en error.
- Navegación por Tab y Shift+Tab; Espacio seleccionó Baño (valor AX 1); Enter permitió avanzar, guardar y consultar. Al cambiar de paso, foco en h1. Las capturas son reales, tomadas en el navegador de la ejecución.
- Al completar los campos después de un error, el aviso permaneció visible hasta el siguiente intento; al presionar Continuar se avanzó. No se clasifica automáticamente como defecto nuevo.
## Pendientes
La ampliación del navegador no cambió mediante atajos. No probar VoiceOver ni afirmar conformidad WCAG integral. Mantener la barrera histórica AC-12 al ampliar texto como evidencia previa. Repetir zoom al 200 %, VoiceOver y navegación por diálogos en ambiente local; V2 no fue publicada ni evaluada en este navegador en esta ejecución. No se infiere que el foco sea visible en todos tamaños.
