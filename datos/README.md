# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones (implementada)

`posiciones(base)` en `liga.py` (consulta `sql/posiciones.sql`) devuelve `equipo, pj, g, e, p, gf, gc, dg, pts`.
Suma 3 puntos por ganar y 1 por empatar, ordena por pts, dg, gf y nombre, e ignora los partidos sin jugar.
`python liga.py` la muestra debajo de los goles por fecha. Spec: `specs/posiciones/spec.md`.
