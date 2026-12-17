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

## Estructura

```
src/          código del sistema (una pieza por archivo)
notebooks/    cuadernos de Colab de cada semana
informes/     informes de avance en PDF
ESTUDIANTE.md     tus datos
requirements.txt
```
