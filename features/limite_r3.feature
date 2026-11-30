# language: es
Característica: Límite de reserva por horas completas y máximo 2 horas (R3)

  Esquema del escenario: Validar si la reserva cumple el límite de horas
    Dado que un equipo solicita <horas> horas y lleva <previas> horas reservadas
    Cuando se valida la regla de límite de reserva
    Entonces el resultado de disponibilidad es <permitido>

    Ejemplos:
      | horas | previas | permitido |
      | 1     | 0       | verdadero |
      | 2     | 0       | verdadero |
      | 3     | 0       | falso     |
      | 1     | 2       | falso     |
      