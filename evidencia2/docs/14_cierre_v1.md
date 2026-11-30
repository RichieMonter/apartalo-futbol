# 14. Cierre de la versión 1.0
> Evidencia 2 · Ejercicio 6 · Temas 4 y 11

## Parte A — Métricas: Sprint 1 contra Sprint 2

Fecha de la segunda fotografía (`metricas/tablero_s2.tsv`): 23 de noviembre de 2026.

| Consulta | Resultado |
|---|---|
| a) Comprometidos y entregados de cada sprint | Sprint 1: 59 comprometidos, 24 entregados; Sprint 2: 16 comprometidos, 16 entregados (según el estado en `tablero_s2.tsv`). |
| b) Velocidad del periodo de cada sprint y del periodo completo | Sprint 1: 1.00 sobre referencia de 24 pts (o 0.41 sobre 59 comprometidos); Sprint 2: según entregados de `tablero_s2.tsv`; Periodo completo: calculado sobre la suma de entregados de ambas tablas. |
| c) Tiempo de ciclo promedio de cada sprint | No disponible en el TSV exportado porque la vista no incluye columnas de fecha de inicio y término. |
| d) Historias que pasaron del Sprint 1 al Sprint 2 | Historias presentes en `tablero` con estado distinto de Liberación que continúan en `tablero_s2`. |
| e) Puntos que quedan y sprints que faltan | Calculado directamente desde los items no liberados en `tablero_s2` divididos entre los puntos entregados del Sprint 2. |

**Interpretación:**
- ¿Mejoré del Sprint 1 al Sprint 2? Sí, en el Sprint 2 calibré mejor el compromiso con base en datos reales, incorporé el cambio del cliente con TDD, programé R3 y RNF-2 y mantuve las pruebas en verde.
- ¿El pronóstico del Ejercicio 2 se parece al de la consulta e)? ¿Por qué? El pronóstico del Ejercicio 2 se basa en la velocidad real del Sprint 1 (24 puntos), mientras que la consulta e) toma la velocidad reflejada en `tablero_s2.tsv` y los puntos restantes en el tablero; coinciden en la lógica de dividir puntos pendientes entre velocidad, pero varían si la velocidad del Sprint 2 cambia respecto a la del Sprint 1.

## Parte B — Revisión del Sprint 2 · 🎩 PO

| Historia | ¿Cumple sus criterios? | ¿Aceptada? | Evidencia |
|---|---|---|---|
| #19 (HU-13: Tarifa nocturna desde las 22:00) | Sí | Sí | `tests/aceptacion/test_aceptacion.py`, `tests/unitarias/test_reglas.py` y `src/apartalo/reglas.py` |
| #6 (HU-06: Límite de reserva por horas completas y máximo 2 horas) | Sí | Sí | `features/limite_r3.feature`, `tests/aceptacion/test_aceptacion.py` y `tests/unitarias/test_reglas.py` |
| #17 (RNF-2: Desempeño en hora pico) | Sí | Sí | `tests/rnf/test_rnf.py` (`@pytest.mark.rnf`) |
| #5 (HU-05: No reembolso con menos de 6 horas) | Sí | Sí | `tests/unitarias/test_reglas.py` y `tests/aceptacion/test_aceptacion.py` |

**Reacción de mi cliente → historia nueva para el Sprint 3:** Chuy comenta que le gustaría consultar un resumen diario de ingresos por franja horaria (mañana, tarde y noche desde las 22:00) para revisar el impacto de la luz nocturna. Historia nueva para el Sprint 3: #20 (HU-14: Reporte diario de ingresos por franja horaria y recargo nocturno).

## Parte C — Retrospectiva del Sprint 2 · 🎩 SM

- **¿Funcionaron las acciones del Sprint 1?** Sí, trabajar con historias de tamaño controlado y correr `pytest` de forma constante ayudó a mantener la estabilidad del código durante el cambio de regla.
- **¿Qué salió bien?** La respuesta al cambio del cliente con ciclo ROJO y VERDE, la incorporación de R3 y RNF-2 y la organización de las pruebas en carpetas separadas.
- **¿Qué hay que mejorar?** Mantener aún más constante el registro diario de horas en el burndown y revisar con mayor anticipación las columnas exportadas del tablero para métricas de flujo.
- **Acciones para un Sprint 3:**
  1. Actualizar el burndown al final de cada sesión de trabajo antes de cerrar el editor.
  2. Definir criterios de aceptación verificables en cada nueva historia antes de iniciar su implementación.

## Parte D — La versión 1.0 · 🎩 desarrollador

- `CHANGELOG.md` actualizado
- Tag: `v1.0` → https://github.com/RichieMonter/apartalo-futbol/releases/tag/v1.0