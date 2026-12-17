# Sistema inteligente de diagnóstico de fallas en máquinas

Proyecto integrador de **Sistemas Inteligentes** (UEES, PEL_1 2027).

Durante 8 semanas, cada estudiante construye, de forma individual, un sistema que diagnostica por qué falla una máquina industrial a partir de sus sensores. Cada unidad agrega una pieza nueva:

| Avance | Semana | Pieza del sistema | Archivo |
| --- | --- | --- | --- |
| 1 | S2 | Agente base y formulación del problema | `src/agente.py`, `src/problema.py` |
| 2 | S4 | Búsqueda: BFS, DFS, costo uniforme y A* | `src/busqueda.py` |
| 3 | S6 | Base de conocimiento lógica e inferencia | `src/logica.py` |
| 4 | S8 | Árbol de decisión, red neuronal e integración | `src/modelo_ml.py`, `src/red_neuronal.py`, `src/main.py` |

## Datos

Usamos el conjunto de datos [AI4I 2020 Predictive Maintenance](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset) (UCI, licencia CC BY 4.0): 10.000 registros con temperatura del aire y del proceso, velocidad, torque, desgaste de la herramienta y tipo de falla. Se carga directamente desde UCI con `src/datos.py`; no hace falta descargar nada.

## Cómo trabajar

1. Crea tu copia con el botón verde **Use this template**. En *Owner* elige la organización del curso y como nombre usa `apellido-nombre-diagnostico` (por ejemplo `perez-ana-diagnostico`). Luego completa `ESTUDIANTE.md` con tus datos.
2. Abren los notebooks en Google Colab desde GitHub (en Colab: *Archivo → Abrir cuaderno → GitHub*).
3. Al terminar, guardan con *Archivo → Guardar una copia en GitHub* y escriben un mensaje claro, por ejemplo `Avance 1: agente base`.
4. Cada avance se entrega en **Blackboard** como informe PDF (ver `informes/README.md`).

## Organiza tu trabajo con Issues (Scrum ligero)

Cada avance es un **sprint de 2 semanas**. Las tareas de cada sprint son *issues* de tu repositorio.

1. **Genera tu backlog (una sola vez).** En tu repositorio entra a la pestaña **Actions**, elige **Crear backlog del proyecto** y pulsa **Run workflow**. En un minuto aparecen en la pestaña **Issues** las tareas de los 4 avances, cada una con su *milestone* (Avance 1 a 4) y su fecha de entrega.
2. **Lleva tus tarjetas en tu tablero.** Agrega los issues a tu tablero de GitHub Projects y muévelos entre las columnas **Todo → In Progress → Done** a medida que avanzas. En el campo **Sprint** marca el avance al que pertenece cada tarjeta.
3. **Cierra cada issue al terminarlo.** Si en el mensaje del commit escribes `Closes #3` (con el número del issue), GitHub lo cierra solo al subir el cambio.
4. **¿Necesitas una tarea extra?** En **Issues → New issue** elige la plantilla **Tarea**, llena *Qué hacer* y *Criterio de terminado*, y asígnale su milestone.
5. **Retrospectiva.** El último issue de cada avance es el informe: al cerrarlo, responde en un comentario qué salió bien, qué te costó y qué harás distinto.

## Estructura

```
.github/      backlog automático y plantilla de tareas
src/          código del sistema (una pieza por archivo)
notebooks/    cuadernos de Colab de cada semana
informes/     informes de avance en PDF
ESTUDIANTE.md     tus datos
requirements.txt
```
