# Fichas de gráficas V3

Extracto de la ficha histórica B3, no modificación de la app.

## 1. Gráficas y preguntas visibles

| Persona / gráfico V3 | Pregunta mostrada en la propia gráfica o arriba | Archivo |
|---|---|---|
| Analista · indicador de PD | ¿La PD de este caso supera el corte de la política crediticia? | `app_v3.py` |
| Analista · histograma TEST | ¿Dónde se ubica la PD del caso frente a las solicitudes de TEST? | `app_v3.py` |
| Analista · endeudamiento | ¿Cómo se compara el endeudamiento del caso con los grupos de TRAIN? | `app_v3.py` |
| Analista · perfil relativo | ¿Qué indicadores superan la mediana de buenos pagadores? | `app_v3.py` |
| Analista · percentiles | ¿Qué percentil ocupa cada indicador del caso dentro de TRAIN? | `app_v3.py` |
| Gerencia · escenarios de corte | ¿Cómo cambian los casos condicionados y rechazados al mover el corte? | `app_v3.py` |
| Gerencia · default condicional | ¿Qué incumplimiento se observó en la zona condicional de TEST? | `app_v3.py` |
| Gerencia · cumplimiento individual | ¿Qué tan cerca está cada analista de su meta individual? | `src/manager_overview.py` |
| Gerencia · evolución | ¿Cómo avanzan las decisiones de los analistas frente a la meta? | `src/manager_overview.py` |
| Gerencia · incidencias | ¿Qué categorías concentran las incidencias de Soporte? | `src/manager_overview.py` |
| Gerencia · estados | ¿Cuáles son los estados de los casos de Soporte? | `src/manager_overview.py` |
| Analistas · evolución mensual | ¿Cómo evolucionan las decisiones del mes frente a la meta? | `src/kpi_views.py` |
| Analistas · composición | ¿Qué proporción de decisiones fue aceptar, condicionar o rechazar? | `src/kpi_views.py` |
| Analistas · riesgos atendidos | ¿Cuántos casos se atendieron por nivel de riesgo frente a la meta? | `src/kpi_views.py` |
| Analistas · procedimientos | ¿Qué tan cerca están los indicadores de procedimiento de sus metas? | `src/kpi_views.py` |
| Gerencia · indicador elegido | ¿Qué nivel de riesgo o cumplimiento presenta cada analista? | `src/kpi_views.py` |
| Gerencia · acumulado mensual | ¿Cómo evoluciona el número de decisiones por analista durante el mes? | `src/kpi_views.py` |
| Gerencia · riesgo XGBoost | ¿Qué niveles de riesgo atiende cada analista? | `src/kpi_views.py` |
| Soporte · ROC | ¿Qué tan bien distinguen los modelos el incumplimiento? | `src/support_views.py` |
| Soporte · precisión/recall | ¿Qué precisión obtiene cada modelo al aumentar la detección de incumplimientos? | `src/support_views.py` |
| Soporte · matriz | ¿Cuántos casos clasifica correcta e incorrectamente XGBoost? | `src/support_views.py` |
| Soporte · PD por clase | ¿Cómo se distribuye la PD entre créditos cumplidos e incumplidos? | `src/support_views.py` |
| Soporte · importancia | ¿Qué variables tienen mayor importancia interna en XGBoost? | `src/support_views.py` |
| Soporte · calibración | ¿Coinciden las probabilidades estimadas con el incumplimiento observado? | `src/support_views.py` |

Se conserva el cálculo y la geometría de cada gráfica; solo cambia el título por una pregunta. La tabla «Resumen visual de decisión» también tiene una pregunta, aunque no cuenta como gráfica.
