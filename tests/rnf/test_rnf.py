import time
import pytest
from apartalo.reglas import calcular_total_renta, validar_reserva_r3


@pytest.mark.rnf
def test_rnf_desempeno_hora_pico_canchas():
    inicio = time.perf_counter()
    for i in range(10000):
        hora = 19 + (i % 3)
        fin_semana = (i % 2 == 0)
        arbitro = (i % 3 == 0)
        calcular_total_renta(hora, fin_semana, arbitro, horas=1)
        validar_reserva_r3(1 + (i % 2), 0)
    duracion = time.perf_counter() - inicio
    assert duracion < 1.0
    