https://a01664722-ai.github.io/autocredit_advisor-2/
https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46561735432

# Entregable 4 · Maintain · AutoCredit Advisor · Equipo 3

**Complemento extemporáneo del 1 de diciembre de 2026.** La primera línea es la URL prevista de Pages; requiere habilitación y publicación verificadas (sección 6). La segunda es la corrida verde histórica del 30 de noviembre, no una corrida de esta revisión. [Estado original evaluado](https://github.com/a01664722-ai/autocredit_advisor-2/tree/5f214ec2efb80192e636ff66ef0873351a09f118) (30/11, 20:31:29 CDMX). No se modifica la aplicación, el modelo, los datos ni las evidencias B1–B3. Se distingue evidencia existente al cierre de documentación preparada posteriormente.

## 1. Métricas de producto contra la línea base y la meta

**Decisión:** el analista evalúa una solicitud, contrasta PD y política, y registra aceptar, condicionar o rechazar con justificación si discrepa. La tarea termina al confirmar el registro, no al mostrar una predicción.

| Indicador | Línea base B1 | Meta B1 | Resultado y ventana | Implicación |
|---|---|---|---|---|
| Tiempo por solicitud | 14 min por caso sobre 20 casos: propuesta, no medición acreditada | ≤ 5 min | Sin observación cronometrada verificable al 30/11 | No se puede afirmar ahorro ni cumplimiento de la meta |
| Decisiones registradas | No disponible | Meta mensual configurable | Indicador implementado y verificado por pruebas, no sustituye tiempo | Permite seguimiento de productividad |
| Priorización del riesgo alto | No disponible | 60% inicial editable | Indicador implementado; numerador y denominador definidos en la ficha de KPI | Evalúa priorización, no default ni pérdidas evitadas |

Fuentes: [B1](entregable-1.md), [KPI de riesgo](kpis-riesgo-integracion.md), [pruebas](../tests/test_risk_kpi_integration.py). La línea base sugerida equivale a una reducción objetivo de 9 minutos (64.29%) **solo como objetivo hipotético**, no resultado. No se extrapolan tiempos de CI a la productividad humana.

**Medición necesaria para cerrar:** [protocolo y hoja de registro](medicion-producto.md). Una persona puede completar una observación real según la rúbrica; para comparación válida debe medir también el procedimiento anterior sobre casos comparables. Registrar fechas reales, sin retrodatación.

## 2. Cuatro métricas del pipeline

Ventana fija: 15/11/2026 00:00 a 30/11/2026 23:59:59 CDMX (16 días). Rama main; corridas iniciadas y terminadas dentro de la ventana; todos los workflows, última conclusión disponible. Fuente: [Actions](https://github.com/a01664722-ai/autocredit_advisor-2/actions), [exportación histórica de 91 corridas](pipeline-historico.csv). 87 éxitos, 2 fallos, 2 action_required. Se reportan aproximaciones operativas de CI, no despliegues efectivos de Streamlit: ningún workflow de esa fecha registra el instante en que Cloud publica el cambio.

| Métrica solicitada | Resultado observado | Implicación y límite |
|---|---|---|
| Frecuencia de despliegue (proxy CI) | 87 corridas verdes/16 días = 5.44/día; 49 commits push distintos con al menos una verde = 3.06/día | Actividad sostenida; varias pruebas pueden corresponder al mismo cambio. No acredita 87 publicaciones |
| Tiempo commit a despliegue (proxy CI) | Media 62.53 s, n=87, rango 38–89 s; timestamp del commit a updated_at de corrida verde | Retroalimentación rápida; no mide disponibilidad en Cloud |
| Tasa de fallo del cambio (proxy CI) | 2/91 = 2.20%; entre concluidas éxito/fallo 2/89 = 2.25% | Detecta fallos de validación; no tasa de incidentes de producción; 2 action_required separados |
| Tiempo de restauración (proxy CI) | Media 256 s = 4 min 16 s; dos incidentes, 60 y 452 s | Tiempo entre fin de roja y fin de siguiente verde del mismo workflow, no recuperación de servicio |

| Roja | Verde posterior | Intervalo |
|---|---|---|
| [45742168741](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/45742168741) | [45742247891](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/45742247891) | 60 s |
| [46552578279](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46552578279) | [46553629893](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46553629893) | 452 s |

[Investigación 4 y definiciones](../investigacion/metricas.md). [Script reproducible](../scripts/resumen_pipeline_b4.py). Las corridas del 1 de diciembre UTC hasta 05:59:59 corresponden al 30 de noviembre CDMX. No se incluyen cambios posteriores a la fecha de cierre.

## 3. Design thinking: del mockup al producto

Fuente contemporánea recuperada: [síntesis del documento de octubre](../investigacion/1-user-persona.md), pp. 4–5 y 15–17 de User Persona Riesgo Crediticio v2; el PDF original se entregó por separado y no está adjunto aquí. La siguiente reconstrucción se redacta hoy a partir de documentos y commits anteriores, no constituye una bitácora fechada en octubre.

| Etapa / evidencia | Antes → después | Motivo y artefacto |
|---|---|---|
| Empatizar / definir, octubre, pp. 4–5 | Analista sin PD y gerencia sin segmentación → ficha de riesgo y simulador de política | Reducir incertidumbre, separar recomendación de decisión humana; [contrato](../contrato-prompt.md), [B1](entregable-1.md) |
| Idear / prototipar, octubre, pp. 15–17 | Recorrido de Adrián y Mariana, operación Luis → dos analistas con carteras separadas, gerente y especialista de soporte | Diferenciar tareas y datos; [investigación](../investigacion/1-user-persona.md), [acceso](../src/profile_state.py) |
| Probar / iterar, exposición 21/10 y evidencia B1 | Error de ingreso como única bifurcación → recuperación por folio/dato inválido y protección del expediente | Retroalimentación docente O-1/O-2; [B1](entregable-1.md), [estado histórico](https://github.com/a01664722-ai/autocredit_advisor-2/commit/6f3a4b12736e66e1bd99a5d1c02930dee50e642d) |
| Iterar, 25/11 CDMX | Productividad como énfasis → tres KPI de riesgo y uno de productividad, metas editables y coherencia entre perfiles | Priorizar riesgo; [KPI](kpis-riesgo-integracion.md), [commit](https://github.com/a01664722-ai/autocredit_advisor-2/commit/659eb95f7f66751babff7722285e2e9e1c3bf984) |
| Probar y mantener, 26/11 CDMX | CI sobre rama fija → checkout del commit main | Evitar regresiones no evaluadas; [commit](https://github.com/a01664722-ai/autocredit_advisor-2/commit/bb15187fc5e5ece778831dfdd8f3ba492f834149) |
| Iterar, 30/11 CDMX | Tema mixto con controles claros → oscuro único y modo daltónico optativo, con etiquetas siempre | Conservar legibilidad e identidad; [commit](https://github.com/a01664722-ai/autocredit_advisor-2/commit/cbecb409b49480a9a601a0973003fc35a7e200f6), [verificación de contraste](evidencia-daltonismo.svg) |

No se atribuyen pruebas con usuarios, alternativas descartadas o mediciones no conservadas. La prueba del navegador documenta acceso y bandeja, no todas las interacciones.

## 4. Análisis del registro de prompts por etapa del SDLC

Unidad: entradas principales documentadas (no mensajes individuales). B1: 3; B2: 3; B3: 4; total histórico: 10. Se asigna una etapa dominante por entrada, aunque abarque varias; la clasificación es retrospectiva. B4 incorpora extractos recuperados y la solicitud real de corrección del 1/12, separadas por fecha.

| Etapa dominante | Entradas históricas | Conteo | Delegado / reservado |
|---|---|---:|---|
| Planeación | B2 15/11 | 1 | Organización de archivos; equipo define alcance |
| Diseño | B1 P-002 | 1 | Estructuración de propuesta; equipo decide personas y tareas |
| Implementación | B1 P-001/P-003; B2 12/11; B3 P-003 | 4 | Código, KPI y estilo; equipo define política, metas y revisión |
| Pruebas | B2 11/11; B3 P-002 | 2 | Generación de pruebas; equipo decide criterios y verifica evidencia |
| Documentación | B3 P-001 | 1 | Organización de ficha; equipo conserva fuentes y límites |
| Revisión / mantenimiento | B3 P-004 | 1 | Corrección de accesibilidad y CI; equipo autoriza preservación |
| Total | B1–B3 | 10 | 100% del universo documental histórico |

El 40% corresponde a implementación y 20% a pruebas; no es proporción de horas ni de todos los prompts enviados. La revisión de B4 evidencia la necesidad de comparar la rúbrica completa antes de aceptar cambios. No se delega la aprobación crediticia, la medición humana, la autoría individual ni la aceptación académica.

Fuentes: [B1](../prompts/B1.md), [B2](../prompts/B2.md), [B3](../prompts/B3.md), [B4 recuperado y complemento](../prompts/B4.md).

## 5. Guía para calificar los cuatro entregables

Corte histórico: [commit](https://github.com/a01664722-ai/autocredit_advisor-2/commit/5f214ec2efb80192e636ff66ef0873351a09f118). Cuatro corridas verdes de ese mismo SHA: [contrato](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46561735326), [interfaz](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46561735339), [WCAG/CVD](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46561735432), [Chromium](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46561735253). Las cuatro concluyeron el 30/11 CDMX. No se equipara CI local con verificación de la URL de producción.

### B1 (25 puntos)

| Criterio | Evidencia | Estado |
|---|---|---|
| URL y base (6) | [README](../README.md), [B1](entregable-1.md) | Evidencia histórica; verificar incógnito y otra máquina |
| Observaciones 21/10 (6) | [B1 O-1/O-2](entregable-1.md) | Documentado |
| Contrato prompt (5) | [contrato](../contrato-prompt.md) | Literal histórico incompleto, declarado |
| Objetivo/base/meta (4) | [negocio](../negocio.md), sección 1 | Meta definida; medición pendiente |
| Registro (4) | [B1](../prompts/B1.md)–[B4](../prompts/B4.md) | B4 complementado 1/12 |

### B2 (25 puntos)

| Criterio | Evidencia | Estado |
|---|---|---|
| Tres cambios (5) | [investigación](../investigacion/claude.md), [B2](entregable-2.md) | Documentado |
| Investigación tres preguntas (2.5) | [investigación](../investigacion/claude.md) | Evidencia existente |
| Tipos (3.75) | [verificador](../scripts/verificar_contrato.py), [CI](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46561735326) | Prueba verde; visualización V3 por verificar |
| Contrato (3.75) | [datos](../contrato-datos.md) | Evidencia existente |
| Bloqueo (3) | [corrida roja](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/43777208621) | Evidencia histórica |
| Tabla (2) | [test integración](../tests/test_integracion_contrato.py), [app V3](../app_v3.py) | Test histórico revisa app.py/vistas; cobertura V3 no demostrada completa |
| Compromiso individual (3) | [avance](../avance/A01664722.md) | Un registro; cada integrante acredita el suyo |
| Idea individual (2) | [ideas](../ideas/) | Seis archivos |

### B3 (25 puntos)

| Criterio | Evidencia | Estado |
|---|---|---|
| Preguntas (5) | [24 gráficas](graficas.md), [test](../tests/test_b3_rubric.py) | Acreditado |
| WCAG (4) | [verde](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/46561735432), [roja](https://github.com/a01664722-ai/autocredit_advisor-2/actions/runs/45742168741) | Verde final; roja histórica verificar causa específica, no asumir fallo cromático |
| Jerarquía (4) | [user persona](../investigacion/1-user-persona.md), [anexo](b4-accesibilidad-historica.md) | Investigación 1 específica del curso no acreditada |
| Paleta inclusiva (3) | [SVG](evidencia-daltonismo.svg), [script](../scripts/check_cvd_b3.py) | 18/18, mínimo 8.51:1, reconocido |
| Vacío (3) | [test](../tests/test_b3_rubric.py), [app](../app_v3.py) | Acreditado |
| Controles y conteo (3) | [B3](entregable-3.md) | Acreditado |
| Acceso (2) | [matriz](../acceso.md), [aislamiento](../tests/test_analyst_isolation.py) | Demostrativo, no autenticación real |
| Prompts/investigación (1) | [B3](../prompts/B3.md), [investigación](../investigacion/B3.md) | Evidencia existente |

### B4 (25 puntos)

| Criterio | Evidencia | Estado |
|---|---|---|
| Dos familias (6) | Secciones 1–2, [CSV](pipeline-historico.csv) | CI medido; producto y deploy efectivo pendientes |
| Seis binarios juntos (5) | Cuatro corridas del SHA histórico anteriores | CI verde; no se declara completo por falta de validación conjunta de versión publicada y criterios pendientes |
| Design thinking (5) | Sección 3 | Reconstrucción trazable; PDF/mockups originales por adjuntar si disponibles |
| Documentación viva (3) | Sección 6 | Workflow preparado; publicación requiere activar Pages |
| Análisis prompts (3) | Sección 4 y [B4](../prompts/B4.md) | Complementado 1/12 |
| Presentación/defensa (3) | Canvas y retroalimentación docente | Profesor informó 3/3 |

[Historial de commits](https://github.com/a01664722-ai/autocredit_advisor-2/commits/main/) conserva autorías reales; no se generan contribuciones a nombre de otros integrantes. La nota de cierre anterior sigue disponible como [anexo histórico](b4-accesibilidad-historica.md).

## 6. Documentación viva publicada

URL prevista: https://a01664722-ai.github.io/autocredit_advisor-2/

El workflow [documentación Pages](../.github/workflows/documentacion-b4.yml) genera un sitio a partir de una lista explícita de documentos versionados y publica el artefacto mediante GitHub Actions. No expone bases, secretos ni bitácoras operativas. Activación por administrador: Settings → Pages → Build and deployment → Source: GitHub Actions; después Actions → Documentación viva B4 → Run workflow → main. Confirmar corrida verde y URL pública antes de afirmar que quedó publicada.

Estado al cierre 30/11: Pages no publicado. Estado de esta revisión: configuración de workflow preparada; la activación administrativa y verificación HTTP no están acreditadas todavía. No se altera la URL Streamlit ni el producto.

