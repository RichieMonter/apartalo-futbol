import pytest
from apartalo.reglas import calcular_total_renta, calcular_cancelacion, validar_reserva_r3


@pytest.mark.unitaria
def test_renta_antes_18():
    assert calcular_total_renta(15, False, False, horas=1) == 800.0


@pytest.mark.unitaria
def test_renta_vespertina_18_a_21():
    assert calcular_total_renta(18, False, False, horas=1) == 1050.0
    assert calcular_total_renta(21, False, False, horas=1) == 1050.0


@pytest.mark.unitaria
def test_renta_nocturna_desde_22():
    assert calcular_total_renta(22, False, False, horas=1) == 1200.0
    assert calcular_total_renta(23, True, True, horas=1) == 1630.0


@pytest.mark.unitaria
def test_renta_entradas_invalidas():
    with pytest.raises(ValueError):
        calcular_total_renta(24, False, False, horas=1)
    with pytest.raises(ValueError):
        calcular_total_renta(10, False, False, horas=0)


@pytest.mark.unitaria
def test_cancelacion_umbrales():
    assert calcular_cancelacion(1000.0, 24.0) == 1000.0
    assert calcular_cancelacion(1000.0, 6.0) == 500.0
    assert calcular_cancelacion(1000.0, 5.9) == 0.0


@pytest.mark.unitaria
def test_cancelacion_entradas_invalidas():
    with pytest.raises(ValueError):
        calcular_cancelacion(-100.0, 10.0)
    with pytest.raises(ValueError):
        calcular_cancelacion(1000.0, -1.0)


@pytest.mark.unitaria
def test_r3_limite_horas_validas():
    assert validar_reserva_r3(1, 0) is True
    assert validar_reserva_r3(2, 0) is True
    assert validar_reserva_r3(1, 1) is True


@pytest.mark.unitaria
def test_r3_limite_horas_excedido():
    assert validar_reserva_r3(3, 0) is False
    assert validar_reserva_r3(1, 2) is False


@pytest.mark.unitaria
def test_r3_entradas_invalidas():
    with pytest.raises(ValueError):
        validar_reserva_r3(0, 0)
    with pytest.raises(ValueError):
        validar_reserva_r3(1, -1)
    with pytest.raises(ValueError):
        validar_reserva_r3(True, 0)
    with pytest.raises(ValueError):
        validar_reserva_r3(1, False)
