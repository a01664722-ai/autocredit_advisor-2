# Entrega 4 · Equipo 3 · Auditoría de continuidad B1–B4

**Fecha límite comunicada por el profesor:** lunes **30 de noviembre de 2026, 23:59 (CDMX)**. En ese corte se reevaluarán los cuatro entregables; el avance del 25 de noviembre no es la calificación final.

## Preservación obligatoria de B1 y B2

**No se borran ni se reemplazan** los contratos, prompts y evidencias de B1/B2:

- B1: [contrato del prompt](../contrato-prompt.md), [registro original](../prompts/B1.md), [evidencia](entregable-1.md).
- B2: [contrato de datos](../contrato-datos.md), [registro original](../prompts/B2.md), [evidencia](entregable-2.md), [investigación Anthropic](../investigacion/claude.md).
- La versión antigua `app.py` y las vistas originales se preservan para trazabilidad. La interfaz final de presentación es `app_v3.py`; se debe validar su despliegue en Streamlit Cloud.

## Cierre de presentación visual · 30 de noviembre

**Diseño final:** exclusivamente oscuro, fiel a la V3 auditada. Se eliminó el
selector Claro/Oscuro/Sistema porque coexistía con el tema nativo de Streamlit
y generaba controles blancos en el fondo oscuro. `.streamlit/config.toml`
define ahora un único tema personalizado con `base = "dark"`, colores
originales de V3 y configuración nativa para la tabla y la barra lateral.
No se modifica ningún cálculo, dato, umbral, permiso ni pregunta de negocio de las gráficas; solo su presentación.

**Accesibilidad:** el interruptor «Modo daltónico · símbolos y paleta» aparece
en acceso y barra lateral. Mantiene el fondo oscuro y cambia la codificación
de riesgo a azul/ámbar/rosa y añade símbolos ✓/◇/✕ y patrones/trazos solo al activarse. En normal las etiquetas permanecen sin símbolos. La paleta semántica se aplica a KPIs, progreso, riesgo y estados en Bandeja, Ficha, Mis indicadores, Gerencia y Soporte; las gráficas conservan la identidad de analistas.
La leyenda de la bandeja cambia con el modo seleccionado. El script
`scripts/check_cvd_b3.py` verifica **las dos paletas oscuras realmente
disponibles**, con visión habitual, protanopía y deuteranopía (18 pares).
Aplica la transformación al primer plano y también al fondo. Los resultados
previos de B3 sobre Claro son históricos; no describen el modo final de B4.

**Encabezado P1:** se preserva el espacio superior, sin la leyenda redundante;
el título y la disposición de las tarjetas se conservan.

**Pruebas:** `tests/test_visual_modes_b4.py` valida que el tema nativo es
oscuro, que no hay selector Claro/Sistema y que el control daltónico funciona.
`tests/test_accessibility_entrega4.py` conserva las pruebas de accesibilidad
y navegación con la nueva preferencia única. La prueba Chromium se documenta abajo; la revisión visual de todos los perfiles de la aplicación publicada sigue siendo necesaria.

## Ficha de verificación de paleta inclusiva · resultado final B4

**Fecha de ejecución:** 30 de noviembre de 2026, 19:29 h (Ciudad de México; 1 de diciembre, 01:29 UTC).  
**Versión auditada:** [`cbecb409` en main](https://github.com/a01664722-ai/autocredit_advisor-2/commit/cbecb409b49480a9a601a0973003fc35a7e200f6).  
**Evidencia reproducible:** [GitHub Actions, ejecución 46553629917](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46553629917), paso «Simular protanopia y deuteranopia».

### Método y criterio de aceptación

Se evaluaron los tres estados de decisión (Aceptar, Condicionar y Rechazar) de cada una de las dos paletas oscuras vigentes, sobre el fondo de referencia `#0F1110`. Se aplicaron las matrices de Machado, Oliveira y Fernandes (2009) a RGB linealizado, con severidad 1.0 para protanopía y deuteranopía, tanto al color del texto como al fondo. Después se calculó la relación de luminancia relativa `(L_mayor + 0.05) / (L_menor + 0.05)`. Se adoptó el umbral de **4.5:1** para texto de tamaño normal, de acuerdo con WCAG 2.2, criterio 1.4.3; su aplicación a las simulaciones constituye una comprobación adicional del equipo, no una certificación WCAG por sí sola.

**Resultados numéricos de las paletas vigentes** (relaciones de contraste; valores extraídos del log de la ejecución, sin redondeo adicional):

| Paleta | Estado / etiqueta visible | Color original | Visión habitual | Protanopía | Deuteranopía | Resultado |
|---|---|---|---:|---:|---:|---|
| Oscuro original | Aceptar | `#82eac0` | 13.07:1 | 13.90:1 | 12.45:1 | Cumple |
| Oscuro original | Condicionar | `#f4ce82` | 12.63:1 | 11.87:1 | 13.13:1 | Cumple |
| Oscuro original | Rechazar | `#fb9fa7` | 9.58:1 | 8.51:1 | 10.31:1 | Cumple |
| Oscuro daltónico | ✓ Aceptar | `#74D5FF` | 11.47:1 | 12.49:1 | 10.83:1 | Cumple |
| Oscuro daltónico | ◇ Condicionar | `#FFD166` | 13.14:1 | 12.21:1 | 13.77:1 | Cumple |
| Oscuro daltónico | ✕ Rechazar | `#F7A3CF` | 10.01:1 | 9.12:1 | 10.66:1 | Cumple |

**Resultado:** 18 de 18 combinaciones evaluadas superaron 4.5:1. El mínimo observado fue **8.51:1**, correspondiente a Rechazar en la paleta oscura original bajo protanopía. En la paleta daltónica, el mínimo fue **9.12:1**, también en Rechazar bajo protanopía. El verificador complementario informó 74 estilos de texto con contraste ≥ 4.5:1 y 24 colores de series con contraste ≥ 3:1, dentro del alcance de los tokens analizados.

### Identificación independiente del color (WCAG 2.2, criterio 1.4.1)

| Estado | Modo normal | Modo daltónico | Señal adicional en modo daltónico |
|---|---|---|---|
| Aceptar / riesgo bajo | Verde neón + texto | Azul `#74D5FF` + ✓ + texto | Borde continuo; patrón liso en barras |
| Condicionar / riesgo medio | Ámbar + texto | Ámbar `#FFD166` + ◇ + texto | Borde doble; patrón diagonal |
| Rechazar / riesgo alto | Rojo rosado + texto | Rosa `#F7A3CF` + ✕ + texto | Borde discontinuo; patrón cruzado |

Las palabras identifican cada categoría aun cuando el color no pueda distinguirse. Los símbolos y patrones son redundancias adicionales, visibles al activar el modo daltónico. La codificación se aplica a las tarjetas de Bandeja, Ficha, Mis indicadores, Gerencia y Soporte, incluidas barras de progreso y gráficas correspondientes, sin modificar los datos, reglas ni decisiones. El modo normal conserva la identidad neón auditada. El contraste mide legibilidad frente al fondo, no distancia perceptual entre categorías; por ello se mantienen las etiquetas y señales no cromáticas.

### Evidencia de navegador y regresión

La [prueba Chromium en main](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46553629893) y la [prueba Chromium en V3](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46553635997) finalizaron correctamente. Con el esquema del sistema configurado en claro, se comprobó fondo oscuro en acceso, selector de perfil, barra lateral, buscador, filtro y botón Restablecer, así como activación del modo daltónico y presencia/ausencia de símbolos en la leyenda. La tabla nativa presentó **95.5% de píxeles oscuros en modo normal** y **95.4% en modo daltónico** en la ejecución de main. Son mediciones de la captura de la tabla, no un indicador general de accesibilidad. Las capturas se conservan en los artefactos del workflow.

**Alcance:** los resultados corresponden a tokens de color y pruebas automatizadas de código y navegador; no sustituyen la inspección visual de todos los perfiles en Streamlit Cloud ni pruebas de percepción con personas. Los resultados anteriores de la ficha B3 (tema claro) permanecen como evidencia histórica, pero esta sección es la referencia vigente para la evaluación final B4.

**Reproducción:** `python -m scripts.check_cvd_b3`; `python scripts/check_contrast_b3.py`; `python -m pytest -q`; prueba de navegador mediante `.github/workflows/browser-theme-b4.yml`. Los workflows `contraste-v3.yml` y `check_dashboard.yml` evalúan el commit correspondiente a la rama que dispara la ejecución, sin checkout fijo a V3.

**Referencias metodológicas:** Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics, 15*(6), 1291–1298. https://doi.org/10.1109/TVCG.2009.113. W3C (2023), *Web Content Accessibility Guidelines (WCAG) 2.2*, criterios [1.4.1 Uso del color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) y [1.4.3 Contraste mínimo](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

## Revisión de observaciones de la Evidencia 3

| Requisito del profesor | Implementación / evidencia | Estado verificable |
|---|---|---|
| 24 gráficas con pregunta | `docs/entregable-3.md`, secciones 1 y 4; `tests/test_b3_rubric.py` | Conservado y probado |
| Estado vacío y `st.stop()` | Bandeja y Ficha de `app_v3.py` | Conservado y probado |
| Dos controles activos y conteo visible | Estado / Recomendación, contador en P1 | Conservado y probado |
| Aislamiento de Adrián/Sofía | Filtro `ANALISTA_ID`, autorización de registro, `tests/test_analyst_isolation.py` | Conservado y probado |
| Registro de prompts | `prompts/B1.md`, `prompts/B2.md`, `prompts/B3.md` | Conservado sin cambios; esta ficha registra el ajuste |
| Contraste + simulación bajo protanopía y deuteranopía | `scripts/check_contrast_b3.py`, `scripts/check_cvd_b3.py`, `investigacion/B3.md`, `docs/evidencia-daltonismo.svg` | 18/18 combinaciones aprobadas; mínimo 8.51:1; tabla vigente en esta ficha |
| Estado de riesgo independiente del color | Símbolos ✓/◇/✕, leyendas y etiquetas, patrones/trazos de gráficas | Código y pruebas aprobados; revisión visual de todos los perfiles en Cloud pendiente |
| Tema oscuro legible y modo daltónico | `.streamlit/config.toml` y `src/accessibility_theme.py`: tema nativo único, sin selector Claro/Sistema | Prueba Chromium aprobada (acceso y Bandeja); revisión completa en Cloud pendiente |
| Investigación 1 del curso Y estudio de user persona | La ficha distingue ambas referencias sin sustituirlas | **Pendiente: referencia bibliográfica exacta de Investigación 1 del curso** |
| CI verifica commit de `main` | `.github/workflows/contraste-v3.yml`: checkout sin `ref` fijo a V3, incorpora tests V3 y daltonismo | Ver corrida de GitHub Actions sobre `main` |
| B1/B2 sin borrar | No eliminar archivos `docs/entregable-{1,2}.md`, `prompts/B{1,2}.md`, contratos, `app.py` | Confirmar en diff del PR |

## Pasos de verificación funcional en la app

Entrar como Adrián desde Pantalla 0; verificar fondo oscuro nativo, activar **Modo daltónico**, comprobar que ✓/◇/✕ acompañan Aceptar/Condicionar/Rechazar. Revisar Bandeja, Ficha y Mis indicadores, incluidos gráfico, leyendas, menú de Decisión rápida y estado vacío con filtros sin resultados. Cambiar a Sofía (verificar que no accede a Loan ID de Adrián), luego Mariana (Métricas del área y Analistas y KPI, metas y diagramas), y Soporte (gráficos y tarjetas). Confirmar que al volver al acceso permanecen preferencias pero se borra el perfil anterior.

**Inspección automatizada de acceso y Bandeja aprobada en Chromium.** Queda pendiente confirmar visualmente todos los perfiles en Streamlit Cloud; la evidencia automatizada no equivale a una auditoría completa de todas las pantallas.

## Criterios técnicos y métodos

`python -m compileall -q app.py app_v2.py app_v3.py src vistas scripts`  
`python scripts/check_contrast_b3.py`  
`python -m scripts.check_cvd_b3`  
`python -m pytest -q`

El pipeline debe ejecutar estos comandos con checkout del **commit evaluado** en main y el de la rama V3. Los modelos y sus parámetros no deben modificarse para cumplir requisitos de accesibilidad.

**Importante:** el checklist colaborativo `checklist_entrega4.json` contiene también tareas de SAS / modelo / conclusiones que requieren evidencia del equipo. **No declarar completado el Entregable 4 global basándose solo en los cambios de accesibilidad.**
