# 📅 Semana 12: Regularización y Normalización

> Una red con muchos parámetros puede memorizar los datos sin aprender nada útil. Regularizar es frenar esa memoria; normalizar es mantener estables los números dentro de la red.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Medir** el sobreajuste con la brecha entre entrenamiento y validación
2. **Aplicar** weight decay solo a los parámetros que lo necesitan
3. **Explicar** qué hace Dropout al entrenar y al evaluar
4. **Usar** BatchNorm y LayerNorm en el lugar correcto
5. **Aumentar** los datos con transformaciones que conservan la etiqueta
6. **Comparar** técnicas con un estudio de ablación

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Medir el Sobreajuste](1-teoria/01-sobreajuste.md)
- [02 - Weight Decay](1-teoria/02-weight-decay.md)
- [03 - Dropout](1-teoria/03-dropout.md)
- [04 - BatchNorm y LayerNorm](1-teoria/04-normalizacion.md)
- [05 - Aumento de Datos y Ablación](1-teoria/05-combinar-tecnicas.md)
- [Notebook interactivo](1-teoria/notebooks/12_regularizacion_normalizacion.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Provocar y Medir el Sobreajuste](2-practicas/practica-01-medir-brecha/README.md)
- [Práctica 2: Weight Decay y Dropout a Mano](2-practicas/practica-02-decay-dropout/README.md)
- [Práctica 3: Normalización por Dentro](2-practicas/practica-03-normalizacion/README.md)
- [Práctica 4: Aumento de Datos y Ablación](2-practicas/practica-04-aumento-ablacion/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Estudio de Regularización](3-proyecto/README.md)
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

- [Week 11: Redes Neuronales Feedforward](../week-11-redes_neuronales_feedforward/README.md)
- Curvas y parada temprana ([Week 10](../week-10-training_loops_y_evaluacion/README.md))
- `train()` y `eval()` ([Week 07](../week-07-nn_module_y_construccion_de_modelos/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-12-regularizacion_y_normalizacion
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ Evaluar sin eval(): Dropout sigue apagando neuronas y BatchNorm usa el lote
exactitud = medir(modelo, val)
# ✅
modelo.eval()
exactitud = medir(modelo, val)

# ❌ Dropout después de la última capa: borra respuestas
nn.Sequential(nn.Linear(64, 10), nn.Dropout(0.5))
# ✅ Entre capas ocultas
nn.Sequential(nn.Linear(32, 64), nn.ReLU(), nn.Dropout(0.3), nn.Linear(64, 10))

# ❌ BatchNorm con un lote de 1 en entrenamiento: ValueError
nn.BatchNorm1d(64)(torch.randn(1, 64))
# ✅ Descarta el último lote incompleto
DataLoader(train, batch_size=32, shuffle=True, drop_last=True)

# ❌ Aumentar también validación: la medida cambia en cada corrida
val = ConAumento(datos_val)
```

---

## ❓ Preguntas Frecuentes

### ¿Qué técnica pruebo primero?

Más datos, si puedes. Después parada temprana y weight decay, que casi no cuestan. Dropout y aumento de datos, si la brecha sigue.

### Mi pérdida de entrenamiento subió al regularizar. ¿Está mal?

No. Es lo esperado: el modelo ya no puede memorizar con facilidad. Lo que importa es la validación.

### ¿Uso BatchNorm o LayerNorm?

BatchNorm en redes convolucionales con lotes de 16 o más. LayerNorm en Transformers, secuencias y lotes pequeños.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 11](../week-11-redes_neuronales_feedforward/README.md) | [Bootcamp](../README.md) | [Week 13](../week-13-convolutional_neural_networks/README.md) |

---

_Week 12 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
