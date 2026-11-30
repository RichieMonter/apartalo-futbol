# 11. TDD del Sprint 2
> Evidencia 2 · Ejercicio 3 · Temas 8 y 9 · 🎩 desarrollador

## 11.1 Una regresión de verdad

**Commit ROJO** (pruebas con la regla nueva): ROJO: pruebas con la regla nueva de tarifa nocturna desde las 22:00
**Commit VERDE** (código corregido): VERDE: tarifa nocturna desde las 22:00 en calcular_total_renta

Salida de pytest en ROJO:

FAILED tests/aceptacion/test_aceptacion.py::test_aceptacion_r1_tarifa_nocturna[22-False-False-1200.0] - assert 1050.0 == 1200.0
FAILED tests/aceptacion/test_aceptacion.py::test_aceptacion_r1_tarifa_nocturna[23-True-False-1380.0] - assert 1207.5 == 1380.0

- **¿Cuántas pruebas fallaron y cuáles?** Fallaron 2 casos parametrizados de `test_aceptacion_r1_tarifa_nocturna` correspondientes a la hora 22 sin recargo de fin de semana y a la hora 23 en fin de semana.
- **¿Acerté en mi predicción de la tabla FIT?** Sí, acerté en ambas predicciones marcadas con ❌ en la tabla FIT.
- **¿El defecto estaba en la prueba o en el código?** El defecto estaba en el código anterior, ya que aún aplicaba la regla previa del Sprint 1 y no reflejaba la nueva tarifa nocturna solicitada por el cliente.
- **¿Qué pasaría si "arreglara" la prueba sin hablar con el PO?** Se ocultaría el cambio real del negocio, el software seguiría cobrando un precio incorrecto y se generaría una discrepancia grave entre lo acordado con el cliente y el comportamiento del sistema.

## 11.2 R3 con TDD

Función: `reglas.validar_reserva_r3()`

| Ciclo | Commit ROJO | Commit VERDE | Commit REFACTOR (si hubo) |
|---|---|---|---|
| 1 | ROJO: pruebas iniciales de limite de horas R3 | VERDE: validacion de horas completas y maximo 2 horas en R3 | REFACTOR: validacion de tipos enteros y valores negativos en R3 |
| 2 | ROJO: pruebas de horas acumuladas previas en R3 | VERDE: suma de horas solicitadas y horas previas en R3 | — |

Decisiones de PO sobre dudas de R3: Como PO definí que las reservas se miden por horas completas mediante números enteros positivos, que un equipo puede reservar como máximo 2 horas en total dentro del mismo corte o jornada y que valores no enteros o negativos deben rechazarse con `ValueError`.

## 11.3 R3 de escenario a prueba

- `.feature`: `features/limite_r3.feature`
- Prueba de aceptación: `tests/aceptacion/test_aceptacion.py`

## 11.4 Un requisito no funcional más

- **Restricción:** #17 (RNF-2: Desempeño y estabilidad del cálculo de tarifas y límites en hora pico)
- **Por qué esta y no otra:** Porque la hora pico de las 18:00 a las 23:00 es el momento de mayor presión operativa para las canchas y el cálculo debe responder sin latencia perceptible.
- **Prueba:** `tests/rnf/test_rnf.py`
- **Cómo quedó mi DoD:** Toda regla de negocio nueva o modificada debe contar con pruebas unitarias, pruebas de aceptación con `# Dado`, `# Cuando` y `# Entonces`, validación de entradas inválidas y ejecución de `pytest` en verde incluyendo la suite marcada con `rnf`.

## 11.5 Cobertura de R3

- **Caminos** (cada `return` y cada `raise`): 4 sentencias `raise ValueError` y 1 `return` booleano (5 salidas en total, con bifurcaciones de entrada y límite).
- **Caminos que recorren mis pruebas:** Se recorren las 4 validaciones de error (`horas_solicitadas <= 0`, `horas_ya_reservadas_hoy < 0` y tipos booleanos/no enteros) y los casos válidos y excedidos del retorno.
- **Cobertura:** 100% de las ramas y sentencias de `validar_reserva_r3` cubiertas por las pruebas.
- **Resultado final de `pytest`:** 36 passed