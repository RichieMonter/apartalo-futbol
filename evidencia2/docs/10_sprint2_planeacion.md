# 10. Planeación del Sprint 2 (11 – 23 nov 2026)
> Evidencia 2 · Ejercicio 2 · Temas 4, 7, 13 y 14
> 🎩 SM facilita · 🎩 PO presenta · 🎩 desarrollador se compromete

## 10.1 Cierre del Sprint 1 en números

| Dato | Valor |
|---|---|
| Puntos comprometidos en el Sprint 1 | 59 |
| Puntos entregados (mi velocidad real) | 24 |

**Historias que no terminé y pasan al Sprint 2:**

| Historia | Puntos | Por qué no terminó |
|---|---|---|
| #5 (HU-05: Restricción de no reembolso con menos de 6 horas de anticipación) | 5 | Quedó pendiente de integrar su cobertura completa y cerrar el ciclo en el tablero del Sprint 1. |
| #6 (HU-06: Límite de reserva por horas completas y máximo 2 horas seguidas) | 3 | Se planeó como regla R3 para desarrollarse en el Sprint 2. |
| #11 (HU-10: Módulo de consulta de disponibilidad nocturna y costos de luz) | 3 | Se priorizó primero la lógica central de tarifas, cancelación y límites antes de módulos complementarios. |
| #17 (RNF-2: Desempeño y robustez bajo concurrencia en hora pico) | 3 | Se reservó la validación formal de requisito no funcional con marca rnf para el Sprint 2. |

## 10.2 Carga máxima actualizada

- Las dos últimas velocidades de referencia de mi variante: 28 y 32 puntos.
- Mi velocidad real del Sprint 1: 24 puntos.
- **Operación:** ( 28 + 32 + 24 ) ÷ 3 = 28.0 ; 28.0 ÷ 2 = 14.0 puntos.
- **Carga máxima en la Evidencia 1:** 15 puntos · **Ahora:** 14 puntos.
- ¿Qué cambia? La carga máxima por historia baja ligeramente de 15 a 14 puntos al incorporar mi velocidad real de 24 puntos del Sprint 1, lo que exige mantener historias más compactas y realistas.

## 10.3 Objetivo y compromiso

**Objetivo del sprint:** Integrar la tarifa nocturna actualizada desde las 22:00 (R1), implementar y probar la regla de límite de horas R3 y el requisito no funcional RNF-2, y cerrar la versión 1.0 sin romper las reglas vigentes.

| Historia | Tipo (cambio, R3, RNF, pendiente del Sprint 1, otra) | Puntos | Horas de sus tareas |
|---|---|---|---|
| #19 (HU-13) | cambio | 5 | 5 h |
| #6 (HU-06) | R3 | 3 | 5 h |
| #17 (RNF-2) | RNF | 3 | 3 h |
| #5 (HU-05) | pendiente del Sprint 1 | 5 | 3 h |
| **Total** | | **16** | **16 h** |

> Las tareas con sus horas van como lista dentro de cada issue: `- [ ] Pruebas de aceptación del cambio (3 h)`.

## 10.4 Capacidad (como la pestaña *Capacity* de TFS)

| Actividad | Horas por día | Días hábiles | Días libres | Capacidad (h) | Trabajo asignado (h) | ¿Verde o rojo? |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Desarrollo | 2 | 9 | 1 | 16 | 7 | Verde |
| Pruebas | 2 | 9 | 1 | 16 | 6 | Verde |
| Documentación | 2 | 9 | 1 | 16 | 3 | Verde |
| **Total** | 6 | 9 | 1 | 48 | 16 | Verde |

Mis días libres y por qué: Tomé 1 día libre en el periodo por carga de entregas académicas y turnos laborales fuera del proyecto.

Si quedó algo en rojo, qué negocié como PO: Todas las actividades quedaron en verde dentro de la capacidad disponible del sprint.

## 10.5 La retrospectiva del Sprint 1, aplicada

| Acción de la retrospectiva del Sprint 1 | Qué hice en este sprint | Dónde se ve (enlace) |
|---|---|---|
| 1. Dividir historias grandes y registrar avances diarios en el tablero | Seleccioné historias de 3 a 5 puntos y actualicé el burndown de forma periódica | https://github.com/RichieMonter/apartalo-futbol/commits/main/burndown_sprint2.xlsx |
| 2. Ejecutar pytest con marcadores antes de cada cierre de bloque | Corrí las suites unitaria, de aceptación y rnf en cada ciclo de cambio | https://github.com/RichieMonter/apartalo-futbol/blob/main/docs/11_tdd_sprint2.md |

## 10.6 Pronóstico (Figura 7 del Tema 14)

Velocidad con la que pronostico: 24 puntos por sprint (velocidad real del Sprint 1).

| Sprint | Historias (en orden de prioridad) | Puntos |
|---|---|:-:|
| Sprint 3 | #11 (3), #3 (8), #4 (5), #16 (3), #18 (3) | 22 |
| Sprint 4 | #8 (5), #12 (5), #7 (3), #9 (3), #13 (3) | 19 |
| Sprint 5 | #14 (Épica A), #15 (Épica B) — pendientes de dimensionar | 0 |

**Sprints que faltan para vaciar el backlog:** 2 sprints adicionales para las historias dimensionadas del backlog restante (y un sprint adicional si se dimensionan las épicas).
