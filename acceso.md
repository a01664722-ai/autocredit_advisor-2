# Matriz de acceso y dato sensible

Extracto de B3. Acceso demostrativo por selección de perfil, no prueba de identidad.

## 6. Matriz de acceso por rol y limitación de autenticación

| Perfil | Pantallas / permisos | Restricción |
|---|---|---|
| Adrián, analista A-017 | Bandeja, Ficha, Mis indicadores, Mensajes | Solo sus Loan ID; no controla política ni accede a Soporte |
| Sofía, analista A-022 | Bandeja, Ficha, Mis indicadores, Mensajes | Solo sus Loan ID; no ve casos asignados a Adrián |
| Mariana, gerencia | Métricas del área, Analistas y KPI, Mensajes, Auditoría de accesos | No registra decisiones de préstamos como analista |
| Especialista de Soporte | Centro de soporte, Validación del modelo, Mensajes | No aprueba ni rechaza solicitudes |

**Mecanismo:** `app_v3.py` crea navegación distinta por perfil, separa los préstamos con `ANALISTA_ID`, y `send_decision` comprueba propiedad del préstamo antes de guardarlo. Se borra el estado de navegación al cambiar de perfil; pruebas `tests/test_analyst_isolation.py`, `tests/test_demo_login.py` y `tests/test_v3.py`.

**Limitación explícita:** selección de perfiles **sin verificar identidad**; es una rebanada funcional de demostración, no autenticación institucional ni RBAC seguro para datos reales. La URL es pública y los datos son sintéticos. No hay contraseñas en GitHub.

**Defensa en vivo:** entrar como Adrián, mostrar P1/P2; salir y entrar como Mariana para mostrar pantallas distintas; repetir con Sofía para observar separación de Loan ID; vaciar filtros en P1 para mostrar el estado y `st.stop()`.



No introducir datos personales reales. La asignación por ANALISTA_ID y las pruebas de aislamiento sustentan la separación demostrativa.
