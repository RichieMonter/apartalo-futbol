# 13. Apártalo crece
> Evidencia 2 · Ejercicio 5 · Tema 10 · 🎩 SM de toda la empresa

## 13.1 La estructura

¿Figura 1, Figura 2 o una combinación? Por qué: Elegiría una combinación de un equipo base para el núcleo común (reservas, pagos y cancelaciones) y equipos dedicados por variante o grupo de variantes afines, coordinados bajo un Product Manager que alinea el rumbo del producto mientras cada equipo atiende las necesidades particulares de sus clientes.

![Estructura de Apártalo](img/estructura_apartalo.png)

| Equipo | Integrantes (devs, testers, otros) | Backlog | PO | Qué construye |
|---|---|---|---|---|
| Equipo Núcleo Apártalo | 6 devs, 2 testers, 1 DBA | Backlog del Núcleo | PO Núcleo (bajo Product Manager) | Motor común de reservas, pagos y cancelaciones compartido por las 8 apps |
| Equipo Canchas y Deportes | 6 devs, 2 testers, 1 diseñador | Backlog Canchas (Variante 8 y afines) | PO Canchas | Reglas de canchas de fútbol 7, horarios nocturnos, árbitro y funciones de La Cancha |
| Equipo Servicios y Salud | 5 devs, 1 tester, 1 DBA | Backlog Servicios y Salud | PO Servicios y Salud | Reglas y flujos específicos de clínicas, citas y servicios |
| Equipo Comercio y Membresías | 5 devs, 1 tester, 1 diseñador | Backlog Comercio y Membresías | PO Comercio y Membresías | Planes, paquetes, recorridos y reglas comerciales de las demás variantes |

¿Hay *Product Manager*? ¿Quién? Sí, una de las dos personas de producto asume el rol de Product Manager para coordinar la visión global de las ocho aplicaciones y el núcleo compartido, mientras la otra apoya como Product Owner en los backlogs operativos.

## 13.2 Los tamaños, justificados

- Regla de Deloitte 1 (más de 10 se divide): Cada célula se mantiene entre 7 y 9 integrantes, por debajo del límite de 10 personas para evitar la sobrecarga de comunicación y coordinación.
- Regla de Deloitte 2 (un par de testers por cada 4 o 5 desarrolladores): Con 22 desarrolladores y 6 testers se mantiene una proporción cercana a 1 tester por cada 3 a 4 desarrolladores, asignando 2 testers al núcleo y 2 a las células principales.
- Otra cifra del Tema 10: Mantener equipos multifuncionales pequeños y estables (alrededor de 5 a 9 personas) favorece la entrega incremental y la autonomía técnica sin perder alineación.
- Qué hago con los 2 DBA y los 2 diseñadores: Se integran de forma compartida o rotativa entre las células según la demanda del sprint, con un DBA enfocado en el núcleo y esquemas de datos y el otro apoyando migraciones y consultas, y los 2 diseñadores trabajando en sistemas de componentes reutilizables y flujos de interfaz para las variantes.

## 13.3 Scrum de scrums

- **Quién va:** Un representante técnico o de desarrollo de cada equipo y los Product Owners junto con el Product Manager.
- **Cada cuánto:** Dos o tres veces por semana en sesiones breves (por ejemplo, lunes, miércoles y viernes).
- **Qué se coordina:** Dependencias entre el núcleo y las variantes, cambios en contratos o reglas compartidas, bloqueos técnicos y fechas de liberación.
- **Ejemplo con el cambio de mi cliente:** Si el cambio de tarifa nocturna desde las 22:00 de Chuy requiere ajustar una regla de horario o cobro en el módulo compartido de reservas o pagos, en el Scrum de Scrums se revisa si el cambio es exclusivo de la variante o impacta a otras aplicaciones antes de modificar el núcleo.

## 13.4 La colaboración, con mis datos

| Medición | Operación | Resultado |
|---|---|---|
| Velocidad del periodo, Sprint 1 | 24 ÷ 59 | 0.41 (40.68%) |
| Velocidad del periodo, Sprint 2 | 16 ÷ 16 | 1.00 (100.0%) |
| Velocidad del periodo completo | (24 + 16) ÷ (59 + 16) = 40 ÷ 75 | 0.53 (53.33%) |
| PO–cliente (0 a 10) | — | 8 |
| Equipo–cliente (1 a 10) | — | 8 |

Justificación de las calificaciones de mi cliente: El cliente valora que su cambio de tarifa nocturna se haya atendido rápido sin romper lo que ya funcionaba, aunque en el Sprint 1 quedó trabajo pendiente por cerrar que limitó la entrega completa de lo planeado inicialmente.

**La relación más débil y qué cambiaría primero:** La relación entre el compromiso inicial y la entrega efectiva en el primer sprint mostró margen de mejora; lo primero que cambiaría es ajustar el compromiso del sprint a la capacidad real del equipo y validar criterios de aceptación más temprano con el cliente.

## 13.5 Las estrategias

| Característica | ¿La protege mi diseño? | Cómo |
|---|---|---|
| Claridad de roles y responsabilidades | Sí | Cada célula tiene objetivos definidos y el núcleo separa las reglas compartidas de las reglas propias de cada variante. |
| Entrega frecuente de valor | Sí | Los equipos trabajan en iteraciones cortas con pruebas automatizadas que permiten liberar incrementos verificados. |
| Comunicación ágil entre equipos | Sí | Se establece el Scrum de Scrums periódico para resolver dependencias técnicas y cambios en el núcleo a tiempo. |
| Especialización profunda sin cuellos de botella | No del todo | Cómo reduzco el riesgo: Al contar solo con 2 DBA y 2 diseñadores para varios equipos, calendarizo su participación por prioridad de sprint y estandarizo plantillas y scripts compartidos. |