-- a) Puntos comprometidos y entregados de cada sprint, en una sola consulta
SELECT 'Sprint 1' AS sprint,
       SUM(puntos) AS puntos_comprometidos,
       SUM(CASE WHEN estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END) AS puntos_entregados
FROM tablero
WHERE sprint = 'Sprint 1'
UNION ALL
SELECT 'Sprint 2' AS sprint,
       SUM(puntos) AS puntos_comprometidos,
       SUM(CASE WHEN estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END) AS puntos_entregados
FROM tablero_s2
WHERE sprint = 'Sprint 2';

-- b) Velocidad del periodo de cada sprint y del periodo completo (entregados / comprometidos)
SELECT 'Sprint 1' AS periodo,
       ROUND(
           SUM(CASE WHEN estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END) * 1.0 /
           NULLIF(SUM(puntos), 0),
           2
       ) AS velocidad_periodo
FROM tablero
WHERE sprint = 'Sprint 1'
UNION ALL
SELECT 'Sprint 2' AS periodo,
       ROUND(
           SUM(CASE WHEN estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END) * 1.0 /
           NULLIF(SUM(puntos), 0),
           2
       ) AS velocidad_periodo
FROM tablero_s2
WHERE sprint = 'Sprint 2'
UNION ALL
SELECT 'Periodo completo' AS periodo,
       ROUND(
           (
               (SELECT COALESCE(SUM(CASE WHEN estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END), 0) FROM tablero WHERE sprint = 'Sprint 1') +
               (SELECT COALESCE(SUM(CASE WHEN estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END), 0) FROM tablero_s2 WHERE sprint = 'Sprint 2')
           ) * 1.0 /
           NULLIF(
               (SELECT COALESCE(SUM(puntos), 0) FROM tablero WHERE sprint = 'Sprint 1') +
               (SELECT COALESCE(SUM(puntos), 0) FROM tablero_s2 WHERE sprint = 'Sprint 2'),
               0
           ),
           2
       ) AS velocidad_periodo;

-- c) Tiempo de ciclo promedio (dias de inicio a terminado) de cada sprint
-- Nota: la exportacion del tablero no incluye columnas 'inicio' ni 'terminado'.
SELECT 'Sprint 1' AS sprint, NULL AS tiempo_ciclo_promedio_dias
UNION ALL
SELECT 'Sprint 2' AS sprint, NULL AS tiempo_ciclo_promedio_dias;

-- d) Historias que pasaron del Sprint 1 al Sprint 2
SELECT t1.titulo,
       t1.puntos AS puntos_s1,
       t1.estado AS estado_s1,
       t2.puntos AS puntos_s2,
       t2.estado AS estado_s2
FROM tablero t1
INNER JOIN tablero_s2 t2 ON t1.titulo = t2.titulo
WHERE COALESCE(t1.estado, '') NOT IN ('Done', 'Liberación')
  AND t2.sprint = 'Sprint 2';

-- e) Puntos que quedan sin liberar en el backlog y sprints que faltan con tu velocidad del Sprint 2
SELECT COALESCE(SUM(CASE WHEN COALESCE(estado, '') NOT IN ('Done', 'Liberación') THEN puntos ELSE 0 END), 0) AS puntos_sin_liberar,
       CASE
           WHEN COALESCE(SUM(CASE WHEN sprint = 'Sprint 2' AND estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END), 0) > 0 THEN
               CAST(
                   (
                       COALESCE(SUM(CASE WHEN COALESCE(estado, '') NOT IN ('Done', 'Liberación') THEN puntos ELSE 0 END), 0) +
                       COALESCE(SUM(CASE WHEN sprint = 'Sprint 2' AND estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END), 0) - 1
                   ) /
                   COALESCE(SUM(CASE WHEN sprint = 'Sprint 2' AND estado IN ('Done', 'Liberación') THEN puntos ELSE 0 END), 0)
               AS INTEGER)
           ELSE NULL
       END AS sprints_faltantes_estimados
FROM tablero_s2;