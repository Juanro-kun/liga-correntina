# Tabla de posiciones

**Módulo:** datos
**Estado:** implementada

## Problema
Se quiere ver la tabla de posiciones del torneo a partir de `data/partidos.csv`.

## Decisiones
- Puntos: 3 por ganar, 1 por empatar, 0 por perder.
- Columnas: `equipo, pj, g, e, p, gf, gc, dg, pts`.
- Orden: pts ↓, dg ↓, gf ↓, equipo ↑ (alfabético).
- Partidos sin jugar (goles vacíos) no cuentan para nada.
- Un equipo sin partidos jugados aparece igual, con todo en 0.
- Solo la tabla total, sin filtro por fecha.
- `python liga.py` sigue mostrando los goles por fecha y abajo la tabla, una línea por equipo.
- Supuesto: `boca` y `boca-unidos` son equipos distintos. Los nombres se muestran tal cual vienen en el CSV.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | hincha | ver la tabla de posiciones al correr `python liga.py` | saber cómo va el torneo |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | el CSV de ejemplo | pido las posiciones | la fila de boca-unidos es `(boca-unidos, 2, 1, 1, 0, 4, 1, 3, 4)` |
| CA-2 | HU-1 | el CSV de ejemplo | pido las posiciones | el orden es boca-unidos, sportivo, camba-cua, mandiyu, alvear, boca, river, curupay |
| CA-3 | HU-1 | un CSV donde un equipo solo tiene un partido sin jugar | pido las posiciones | ese equipo aparece con todo en 0 y el partido no suma para su rival |

## Fuera de alcance
- Filtro por fecha, desempate por resultado entre los dos equipos, exportar la tabla a un archivo.
- Partidos con un solo gol vacío (dato inválido): no se validan.
