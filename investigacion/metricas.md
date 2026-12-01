# Investigación 4 · Métricas de producto y entrega de software

Preparada el 1/12/2026 con datos históricos del 15–30/11. La rúbrica distingue desempeño de negocio y del pipeline. El objetivo de cinco minutos es una hipótesis operativa; medir la tarea completa requiere cronómetro humano, no AUC ni tiempo de ejecución de pruebas.

Las cuatro métricas solicitadas son frecuencia de despliegue, tiempo de cambio, tasa de fallo y restauración. En este proyecto Actions valida, pero Streamlit Community Cloud despliega por separado. Por ello se reportan proxies CI claramente etiquetados; un cambio documental puede disparar varios workflows sin implicar despliegue real. Para medir producción en el futuro se requiere registrar SHA desplegado, instante de disponibilidad, incidentes y restauración real, sin inferirlos del color de Actions.

Método: ventana fija CDMX, rama main, corridas completas, deduplicación adicional por SHA push, denominador explícito y restauración dentro del mismo workflow. Consultar [datos y cálculo](../docs/entregable-4.md#2-cuatro-métricas-del-pipeline).

Referencias: [Rúbrica M4C Entregable 4, Canvas, 2026] (material del curso); Anthropic, [AI-native SDLC playbook](https://academy.claude.com/courses/ai-native-sdlc-playbook/introduction); GitHub, [Workflow runs REST API](https://docs.github.com/en/rest/actions/workflow-runs); DORA, [Software delivery performance metrics](https://dora.dev/guides/dora-metrics-four-keys/).
