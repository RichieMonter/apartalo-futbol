"""Reglas de negocio de Apártalo — Variante 8: Canchas de fútbol 7 La Cancha."""


def calcular_total_renta(
    hora_inicio: int,
    es_fin_de_semana: bool,
    arbitro: bool,
    horas: int = 1,
) -> float:
    """
    R1 actualizada (Sprint 2): Total de la renta para Canchas de fútbol 7.
    - $800 antes de las 18:00.
    - $1,050 de las 18:00 a las 21:59.
    - $1,200 a las 22:00 o después.
    - Fin de semana (sábado y domingo): +15% sobre la renta base.
    - Árbitro opcional: +$250 sin recargo de fin de semana.
    """
    if not (0 <= hora_inicio <= 23):
        raise ValueError("La hora de inicio debe estar entre 0 y 23.")
    if horas <= 0:
        raise ValueError("La cantidad de horas debe ser mayor a cero.")

    if hora_inicio < 18:
        tarifa_hora = 800.0
    elif hora_inicio < 22:
        tarifa_hora = 1050.0
    else:
        tarifa_hora = 1200.0

    renta_base = tarifa_hora * horas
    if es_fin_de_semana:
        renta_base *= 1.15

    total = renta_base + (250.0 if arbitro else 0.0)
    return round(total, 2)


def calcular_cancelacion(total_pagado: float, horas_anticipacion: float) -> float:
    """
    R2: Cancelación y reembolso para Canchas de fútbol 7.
    - >= 24 horas: 100% de reembolso.
    - >= 6 horas y < 24 horas: 50% de reembolso.
    - < 6 horas: 0% de reembolso.
    """
    if total_pagado < 0:
        raise ValueError("El total pagado no puede ser negativo.")
    if horas_anticipacion < 0:
        raise ValueError("Las horas de anticipación no pueden ser negativas.")

    if horas_anticipacion >= 24:
        porcentaje = 1.0
    elif horas_anticipacion >= 6:
        porcentaje = 0.5
    else:
        porcentaje = 0.0

    return round(total_pagado * porcentaje, 2)


def validar_reserva_r3(horas_solicitadas: int, horas_ya_reservadas_hoy: int = 0) -> bool:
    """
    R3: Se reserva por horas completas (enteros > 0), máximo 2 horas seguidas
    o acumuladas por equipo en el mismo bloque/día.
    """
    if isinstance(horas_solicitadas, bool) or not isinstance(horas_solicitadas, int):
        raise ValueError("Las horas solicitadas deben ser un número entero.")
    if isinstance(horas_ya_reservadas_hoy, bool) or not isinstance(horas_ya_reservadas_hoy, int):
        raise ValueError("Las horas ya reservadas deben ser un número entero.")
    if horas_solicitadas <= 0:
        raise ValueError("Las horas solicitadas deben ser mayores a cero.")
    if horas_ya_reservadas_hoy < 0:
        raise ValueError("Las horas ya reservadas no pueden ser negativas.")

    return (horas_solicitadas <= 2) and ((horas_solicitadas + horas_ya_reservadas_hoy) <= 2)
