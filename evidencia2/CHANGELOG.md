# Changelog

## v1.0 (Sprint 2)
- Actualizada R1 en `calcular_total_renta` para cobrar $1,200.00 por hora cuando la renta inicia a las 22:00 o después, manteniendo $800.00 antes de las 18:00 y $1,050.00 de 18:00 a 21:59, más 15% en fin de semana y $250 por árbitro opcional.
- Agregada R3 en `validar_reserva_r3` para validar reservas por horas completas con máximo de 2 horas por equipo.
- Agregada prueba de requisito no funcional con marca `rnf` en `tests/rnf/test_rnf.py` y actualizadas las suites en `tests/unitarias/test_reglas.py` y `tests/aceptacion/test_aceptacion.py`.

## v0.1 (Sprint 1)
- Implementadas las reglas iniciales R1 y R2 en `src/apartalo/reglas.py` junto con escenarios BDD en `features/`, pruebas unitarias y de aceptación con `pytest`, y consultas SQL iniciales en `metricas/consultas.sql`.