import pytest
from apartalo.reglas import calcular_total_renta, calcular_cancelacion, validar_reserva_r3


@pytest.mark.aceptacion
@pytest.mark.parametrize(
    "hora, fin_semana, arbitro, esperado",
    [
        (15, False, False, 800.0),
        (18, False, False, 1050.0),
        (21, False, False, 1050.0),
        (22, False, False, 1200.0),
        (23, True, False, 1380.0),
    ],
)
def test_aceptacion_r1_tarifa_nocturna(hora, fin_semana, arbitro, esperado):
    # Dado una reserva con hora de inicio, indicador de fin de semana y opción de árbitro
    # Cuando se calcula el total de la renta
    total = calcular_total_renta(hora, fin_semana, arbitro)
    # Entonces el total coincide con la regla actualizada de Chuy
    assert total == esperado


@pytest.mark.aceptacion
@pytest.mark.parametrize(
    "total_pagado, horas_anticipacion, esperado",
    [
        (1000.0, 24.0, 1000.0),
        (1000.0, 23.9, 500.0),
        (1000.0, 6.0, 500.0),
        (1000.0, 5.9, 0.0),
    ],
)
def test_aceptacion_r2_cancelacion(total_pagado, horas_anticipacion, esperado):
    # Dado un monto pagado y las horas de anticipación de la cancelación
    # Cuando se calcula el reembolso
    reembolso = calcular_cancelacion(total_pagado, horas_anticipacion)
    # Entonces el reembolso respeta los umbrales de 24 y 6 horas
    assert reembolso == esperado


@pytest.mark.aceptacion
@pytest.mark.parametrize(
    "horas, previas, esperado",
    [
        (1, 0, True),
        (2, 0, True),
        (3, 0, False),
        (1, 2, False),
    ],
)
def test_aceptacion_r3_limite_horas(horas, previas, esperado):
    # Dado las horas solicitadas y las horas ya reservadas por el equipo
    # Cuando se evalúa el límite de reserva
    permitido = validar_reserva_r3(horas, previas)
    # Entonces se permite o rechaza según el tope de 2 horas
    assert permitido is esperado