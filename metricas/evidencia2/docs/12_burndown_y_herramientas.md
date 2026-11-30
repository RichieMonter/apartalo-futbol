# 12. El burndown y las herramientas
> Evidencia 2 · Ejercicio 4 · Temas 12, 13 y 14

## Parte A — El burndown del Sprint 2 · 🎩 SM

Archivo: `burndown_sprint2.xlsx` (commits diarios: al menos 5)

![Burndown del Sprint 2](img/burndown_sprint2.png)

- **Perfil de Layton al que se parece:** Se aproxima a un avance escalonado con tramos planos y caídas concentradas cuando se cierran bloques de tareas.
- **Justificación con días concretos:** En los primeros días del sprint las horas restantes bajan poco mientras se preparan escenarios y pruebas, y entre los días 5 y 8 se observa una reducción más pronunciada al completar el código de R1 y R3 y cerrar la documentación.
- **Decisión del PO sobre el alcance (si aplica):** Se mantuvo el alcance comprometido del Sprint 2 sin agregar historias extra a mitad del ciclo.
- **Impedimento y qué hizo el SM:** El ajuste de la regla nocturna a partir de las 22:00 obligó a revisar casos límite; como SM organicé el orden de las tareas para resolver primero la prueba de regresión y evitar bloqueos en las pruebas de aceptación.

## Parte B — Mi proyecto en otras herramientas

### Tabla de equivalencias

| Concepto | En mi GitHub Project | En TFS | En HP Agile Manager |
|---|---|---|---|
| Product backlog | Vista general de tabla con items sin Sprint asignado | Product Backlog / Work Items | Backlog |
| Historia de usuario | Issue con tipo o etiqueta de Historia de usuario | Product Backlog Item / User Story | Backlog Item / Defect |
| Tarea | Checklist de tareas dentro del issue | Task | Task |
| Sprint / iteración | Campo personalizado Sprint (Sprint 1, Sprint 2) | Iteration | Release / Sprint |
| Release (versión) | Tags y Releases del repositorio en GitHub | Releases / Builds | Releases |
| Capacidad del equipo | Hoja de cálculo o registro externo de horas disponibles | Pestaña Capacity de la iteración | Team Capacity |
| Tablero de tareas | Vista Board agrupada por columna Status | Taskboard | Kanban / Task Board |
| Burndown | Hoja `burndown_sprint2.xlsx` y gráfica | Burndown widget en Dashboards | Burndown Report |
| Velocidad esperada | Cálculo documentado en planeación y métricas | Velocity widget / métricas históricas | Velocity |
| Tablero de indicadores (*dashboard*) | Insights del Project y consultas SQL sobre TSV | Dashboards | Dashboard / Reports |

Lo que no existe en alguna herramienta y cómo lo resolví: En GitHub Project no existe de forma nativa una pestaña de capacidad por persona y actividad como en TFS, por lo que calculé la capacidad y el trabajo asignado en la tabla de planeación y llevé el seguimiento diario de horas restantes en `burndown_sprint2.xlsx`.

### Matriz de decisión para Apártalo

| Criterio | Peso | Excel | Jira Cloud | Azure DevOps Services | GitHub Projects |
|---|:-:|:-:|:-:|:-:|:-:|
| Propósito (funciones de Scrum) | 20 | 2 | 5 | 5 | 4 |
| Políticas y seguridad | 20 | 2 | 4 | 4 | 4 |
| Equipos distribuidos | 15 | 2 | 5 | 5 | 5 |
| Costo y licencias | 15 | 4 | 3 | 4 | 5 |
| Soporte e integración | 15 | 2 | 4 | 4 | 5 |
| Curva de aprendizaje | 15 | 4 | 3 | 3 | 5 |
| **Puntaje ponderado** | **100** | **2.75** | **4.00** | **4.15** | **4.60** |

Operación de la opción ganadora: `(20*4 + 20*4 + 15*5 + 15*5 + 15*5 + 15*5) / 100 = (80 + 80 + 75 + 75 + 75 + 75) / 100 = 460 / 100 = 4.60`.

**Frase para el director:** Elegir GitHub Projects nos permite mantener el código, los issues, los sprints y la colaboración remota en un solo lugar sin costos adicionales de licencias y sin exponer datos sensibles de pacientes en la herramienta de gestión.

**Riesgo:** Si algún integrante registra datos sensibles por error en descripciones o comentarios de issues públicos, se comprometería la política de privacidad del cliente, por lo que debe reforzarse la revisión de repositorios y tableros.