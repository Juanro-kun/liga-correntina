from liga import cargar, goles_por_fecha, posiciones

ENCABEZADO_CSV = "fecha,local,visitante,goles_local,goles_visitante\n"


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_la_fila_de_un_equipo():
    tabla = posiciones(cargar())

    assert ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4) in tabla


def test_ca2_ordena_por_puntos_diferencia_y_goles():
    tabla = posiciones(cargar())

    equipos = next(zip(*tabla))
    assert equipos == (
        "boca-unidos", "sportivo", "camba-cua", "mandiyu",
        "alvear", "boca", "river", "curupay",
    )


def test_ca3_partido_sin_jugar_no_cuenta(tmp_path):
    ruta = tmp_path / "partidos.csv"
    ruta.write_text(ENCABEZADO_CSV + "1,a,b,2,0\n2,c,a,,\n", encoding="utf-8")

    tabla = posiciones(cargar(ruta))

    assert tabla == [
        ("a", 1, 1, 0, 0, 2, 0, 2, 3),
        ("c", 0, 0, 0, 0, 0, 0, 0, 0),
        ("b", 1, 0, 0, 1, 0, 2, -2, 0),
    ]
