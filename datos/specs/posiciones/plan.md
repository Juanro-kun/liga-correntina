# Plan: Tabla de posiciones

**Módulo:** datos
**Spec:** `spec.md`

## Archivo de código
- `sql/posiciones.sql` (consulta nueva) y `liga.py` (función `posiciones` y salida en `__main__`), como pide el README del módulo.

## Enfoque
- CTE que "desdobla" cada partido en dos filas (local y visitante) con goles a favor y en contra.
- Agrupar por equipo. Los conteos ignoran los `NULL`, y `coalesce` deja en 0 a los equipos sin partidos jugados.
- Ordenar por pts, dg, gf (desc) y equipo (asc).
- `posiciones(base)` solo llama a `consultar`. `imprimir_posiciones(base)` da formato a la tabla y `__main__` la llama debajo de los goles (agregado tras la revisión).

## Estándares que aplican
- SQL en minúsculas, alias con `AS`, sin `select *`, máximo 25 líneas, `NULL` tratado de forma explícita.
- Type hints y docstring de una línea. Tests `test_ca<N>_...`, E2E con `@pytest.mark.e2e`.

## Riesgos y casos borde
- Equipo con todos sus partidos sin jugar: hay que evitar que aparezcan `NULL` en lugar de 0.
