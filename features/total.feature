# language: es
Característica: Cálculo del total de la renta con tarifa nocturna actualizada (R1)

  Esquema del escenario: Calcular renta según horario, fin de semana y árbitro
    Dado que la renta inicia a las <hora> horas con fin de semana <fin_de_semana> y árbitro <arbitro>
    Cuando se calcula el total de la renta
    Entonces el total a pagar debe ser <esperado>

    Ejemplos:
      | hora | fin_semana | arbitro | esperado |
      | 15   | falso      | falso   | 800.0    |
      | 18   | falso      | falso   | 1050.0   |
      | 21   | falso      | falso   | 1050.0   |
      | 22   | falso      | falso   | 1200.0   |
      | 23   | verdadero  | falso   | 1380.0   |