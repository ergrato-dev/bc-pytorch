# 📅 Semana 10: Training Loops y Evaluación

> Entrenar es fácil; saber si el modelo sirve es lo difícil. Esta semana armas un entrenador completo que mide, decide cuándo parar y guarda la mejor versión.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Escribir** funciones separadas para entrenar y evaluar una época
2. **Leer** curvas de pérdida y reconocer sobreajuste y subajuste
3. **Calcular** exactitud, precisión, recall y F1 a partir de la matriz de confusión
4. **Aplicar** parada temprana y conservar el mejor modelo
5. **Reanudar** un entrenamiento desde un checkpoint
6. **Diagnosticar** un modelo que no aprende

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - El Ciclo Completo](1-teoria/01-ciclo-epoca.md)
- [02 - Validar y Leer Curvas](1-teoria/02-validacion-curvas.md)
- [03 - Métricas de Clasificación](1-teoria/03-metricas.md)
- [04 - Parada Temprana y Checkpoints](1-teoria/04-parada-checkpoints.md)
- [05 - Diagnosticar y Reproducir](1-teoria/05-diagnostico.md)
- [Notebook interactivo](1-teoria/notebooks/10_entrenamiento_evaluacion.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Entrenar y Evaluar por Separado](2-practicas/practica-01-entrenar-evaluar/README.md)
- [Práctica 2: Métricas a Mano](2-practicas/practica-02-metricas/README.md)
- [Práctica 3: Parar y Reanudar](2-practicas/practica-03-parada-reanudar/README.md)
- [Práctica 4: Encontrar el Error](2-practicas/practica-04-diagnostico/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Entrenador Reutilizable](3-proyecto/README.md)
- **Único entregable obligatorio**, sobre el dominio que te asignó el instructor

---

## ⏱️ Distribución del Tiempo (7 horas)

| Actividad | Tiempo |
|---|:---:|
| 📖 Teoría | 2h |
| 💻 Prácticas | 2h |
| 🚀 Proyecto | 3h |

---

## 📋 Requisitos Previos

- [Week 09: Datasets y DataLoaders](../week-09-datasets_y_dataloaders/README.md)
- Pérdidas y optimizadores ([Week 08](../week-08-loss_functions_y_optimizadores/README.md))
- Guardar y cargar un modelo ([Week 07](../week-07-nn_module_y_construccion_de_modelos/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-10-training_loops_y_evaluacion
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ Sumar tensores con grafo: la memoria crece en cada lote
suma += perdida
# ✅
suma += perdida.item() * len(y)

# ❌ Evaluar sin volver a modo entrenamiento: Dropout y BatchNorm quedan apagados
modelo.eval()
# ✅ Llama a modelo.train() al inicio de cada época de entrenamiento

# ❌ Guardar una referencia: "mejor" cambia mientras sigues entrenando
mejor = modelo.state_dict()
# ✅ Una copia
mejor = copy.deepcopy(modelo.state_dict())

# ❌ Elegir la época mirando la prueba
if exactitud_prueba > mejor_exactitud: ...
# ✅ Elige con validación; mide la prueba una sola vez al final
```

---

## ❓ Preguntas Frecuentes

### ¿Cuántas épocas entreno?

Pon un máximo alto y usa parada temprana. El número correcto lo dicen los datos.

### Mi validación es mejor que mi entrenamiento. ¿Es un error?

No siempre. La pérdida de entrenamiento se promedia mientras el modelo aún mejora, y con Dropout es más difícil. Si la diferencia es grande, revisa la división.

### ¿Qué métrica informo?

La que refleje el costo de equivocarse en tu dominio. Con clases desbalanceadas, la exactitud sola engaña: agrega recall por clase o F1 macro.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 09](../week-09-datasets_y_dataloaders/README.md) | [Bootcamp](../README.md) | [Week 11](../week-11-redes_neuronales_feedforward/README.md) |

---

_Week 10 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
