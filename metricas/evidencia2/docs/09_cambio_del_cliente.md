# 9. El cliente cambió de opinión
> Evidencia 2 · Ejercicio 1 · Temas 5, 6 y 7 · 🎩 PO

**El aviso de mi cliente (cópialo tal cual):**

Chuy: "La luz de noche me sale carísima."
Regla nueva: Si la renta empieza a las 22:00 o después, la hora cuesta $1 200. Antes de las 18:00 sigue en $800, y de 18:00 a 21:59, en $1 050. El recargo de fin de semana y el árbitro no cambian.

**Regla que cambia:** R1

## 9.1 La historia del cambio

- Issue nuevo: #19 (HU-13: Tarifa nocturna escalonada desde las 22:00 en renta de cancha)
- Historia original: #2 (HU-01: Cálculo de renta base según horario y fin de semana)

Criterios de aceptación del issue #19:
1. Cuando la reserva inicia a las 22:00 o después, la tarifa base por hora es de $1,200.00 MXN antes de aplicar el recargo del 15% por fin de semana y los $250.00 MXN opcionales de árbitro.
2. Las rentas que inician antes de las 18:00 mantienen la tarifa base de $800.00 MXN por hora y las que inician de las 18:00 a las 21:59 mantienen la tarifa base de $1,050.00 MXN por hora.

## 9.2 Análisis de impacto

| Elemento (historia, `.feature`, prueba, función, documento) | ¿Cambia, se queda igual o hay que revisarlo? | Por qué |
|---|---|---|
| Historia original #2 (HU-01) | Se queda igual | Se conserva como registro histórico de la especificación inicial del Sprint 1. |
| Historia nueva #19 (HU-13) | Cambia | Incorpora el nuevo tramo tarifario nocturno de $1,200.00 a partir de las 22:00. |
| `features/total.feature` | Cambia | Se agregan casos de prueba para la franja de 22:00 en adelante y los límites horarios. |
| `tests/aceptacion/test_aceptacion.py` | Cambia | Se actualizan los valores esperados en el parametrizado de aceptación de R1. |
| `src/apartalo/reglas.py` (`calcular_total_renta`) | Cambia | Debe distinguir entre el tramo de 18:00 a 21:59 ($1,050.00) y desde las 22:00 ($1,200.00). |
| `docs/10_sprint2_planeacion.md` | Hay que revisarlo | Afecta la estimación de esfuerzo y el compromiso de historias del Sprint 2. |

## 9.3 Refinamiento

- **Prioridad (MoSCoW):** Must
- **Puntos:** 5
- **¿Cabe en mi carga máxima actualizada?** (ver `10_sprint2_planeacion.md`): Sí, cabe dentro de la carga máxima por historia y del presupuesto de puntos del Sprint 2.
- **Si la dividí:** No fue necesario dividirla; es una historia acotada de 5 puntos.

## 9.4 Escenarios actualizados

Archivo modificado: `features/total.feature`

Valores límite nuevos que agregué: Hora 21 (límite superior del tramo de $1,050.00) y hora 22 (inicio del nuevo tramo de $1,200.00), además de validar el recargo de fin de semana en horario nocturno.

## 9.5 Tabla FIT: antes y después

> Llena la última columna con tu **predicción** antes de tocar el código. En el Ejercicio 3 agrega la columna "Resultado real".

| hora_inicio | es_fin_de_semana | Esperado antes del aviso | Esperado ahora | ¿Mi código actual pasaría? (predicción) | Resultado real |
|---|---|---|---|---|---|
| 15 | False | 800.0 | 800.0 | ✅ | ✅ |
| 19 | False | 1050.0 | 1050.0 | ✅ | ✅ |
| 21 | False | 1050.0 | 1050.0 | ✅ | ✅ |
| 22 | False | 1050.0 | 1200.0 | ❌ | ❌ |
| 23 | True | 1207.5 | 1380.0 | ❌ | ❌ |

## 9.6 Reflexión: ¿por qué en cascada sería caro?

En un esquema en cascada, modificar una regla de precios a mitad del proyecto obligaría a reabrir especificaciones cerradas, reprocesar documentación formal y rehacer pruebas ya firmadas, elevando el costo de retrabajo de forma considerable. En ágil, el valor de responder al cambio sobre seguir un plan permite ajustar la regla de inmediato con un impacto acotado al código y las pruebas de la tarifa.