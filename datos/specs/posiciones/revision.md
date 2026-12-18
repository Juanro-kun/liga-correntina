# Revisión: Tabla de posiciones (datos)

**Revisor:** agente `revisor` (contexto limpio)
**Contra:** `spec.md`, `docs/estandares/general.md`, `docs/estandares/datos.md`
**Veredicto:** aprobado con observaciones

## Criterios

| ID | Estado | Test |
|---|---|---|
| HU-1 | Cumplida | `tests/test_e2e.py:18` `test_hu1_muestra_la_tabla_de_posiciones` |
| CA-1 | Cumplido | `tests/test_liga.py:10` `test_ca1_calcula_la_fila_de_un_equipo` |
| CA-2 | Cumplido (orden verificado a mano contra el CSV) | `tests/test_liga.py:16` `test_ca2_ordena_por_puntos_diferencia_y_goles` |
| CA-3 | Cumplido | `tests/test_liga.py:26` `test_ca3_partido_sin_jugar_no_cuenta` |

`tasks.md`: T1 a T5 están marcadas y coinciden con lo hecho. Desde los archivos no se puede comprobar el orden T3 → T4, porque no queda historial.

## Hallazgos

| # | Archivo:línea | Severidad | Detalle |
|---|---|---|---|
| 1 | `liga.py:45` | media | `imprimir_posiciones` no estaba en el plan, que imprimía en `__main__`. Es razonable, pero hay que anotarla en `plan.md`. |
| 2 | `liga.py:50` | baja | El ancho `12` es un número mágico. Pasarlo a una constante (`ANCHO_EQUIPO`). |
| 3 | `sql/posiciones.sql:17` | baja | El `3` (puntos por victoria) y el `1` implícito del empate no tienen nombre. Explicarlos con un comentario. |
| 4 | `liga.py:48` | baja | La línea tiene unos 95 caracteres y desarma 9 variables. Se lee mejor partida en dos. |
| 5 | `tests/test_liga.py:19` | baja | `next(zip(*tabla))` cuesta leerlo. |
| 6 | `tests/test_e2e.py:21` | baja | El E2E solo revisa la primera fila. No comprueba que la tabla salga debajo de los goles ni que haya una línea por equipo. |
| 7 | spec, Decisiones | baja | Un borde sin definir: un partido con un solo gol vacío se cuenta como jugado para un equipo y no para el otro. |

## Estándares y alcance

- **Límites:** OK. El SQL tiene 20 líneas (máximo 25) y las funciones no pasan de 20 líneas ni de 3 parámetros.
- **SQL:** OK. Minúsculas, alias `AS`, sin `select *` y los `NULL` tratados con `count`/`coalesce`.
- **Python:** OK. Las funciones nuevas tienen type hints y docstring. Las viejas no se tocaron.
- **Tests:** OK. Los nombres llevan el ID y siguen Dado/Cuando/Entonces, sin `if`/`for`.
- **Alcance:** OK. Solo se tocó `datos/` y no hay dependencias nuevas. Los dos archivos de código están justificados en el plan por el README.

## Recomendaciones

1. Anotar `imprimir_posiciones` en `plan.md`.
2. Ponerle nombre a los números mágicos (`12`, `3`).
3. Definir en la spec qué pasa con un partido que tiene un solo gol vacío, o dejarlo como fuera de alcance.

## Correcciones aplicadas

- 1: `imprimir_posiciones` quedó anotada en `plan.md`.
- 2: el ancho pasó a la constante `ANCHO_EQUIPO`.
- 3: se agregó un comentario en `posiciones.sql` que explica el puntaje.
- 4: la línea larga se partió en dos.
- 5: no se cambia, porque una comprensión agrega un `for` al test y `general.md` lo prohíbe.
- 6: no se cambia, porque `general.md` pide un solo E2E por tarea, del caso principal.
- 7: quedó como fuera de alcance en `spec.md`.

Tests después de corregir: 6 passed.
