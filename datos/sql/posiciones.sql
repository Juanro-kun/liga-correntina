with resultados as (
    select local as equipo, goles_local as a_favor, goles_visitante as en_contra
    from partidos
    union all
    select visitante as equipo, goles_visitante as a_favor, goles_local as en_contra
    from partidos
)
select
    equipo,
    count(a_favor) as pj,
    coalesce(sum(a_favor > en_contra), 0) as g,
    coalesce(sum(a_favor = en_contra), 0) as e,
    coalesce(sum(a_favor < en_contra), 0) as p,
    coalesce(sum(a_favor), 0) as gf,
    coalesce(sum(en_contra), 0) as gc,
    coalesce(sum(a_favor - en_contra), 0) as dg,
    -- 3 puntos por victoria y 1 por empate (decisión de la spec)
    coalesce(sum(3 * (a_favor > en_contra) + (a_favor = en_contra)), 0) as pts
from resultados
group by equipo
order by pts desc, dg desc, gf desc, equipo asc;
