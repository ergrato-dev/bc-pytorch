# 📅 Semana 08: Loss Functions y Optimizadores

> La pérdida dice qué tan mal va el modelo; el optimizador decide cómo corregirlo. Esta semana eliges ambos con criterio y dejas de actualizar parámetros a mano.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Elegir** la pérdida según la tarea y los datos
2. **Preparar** salidas y objetivos con la forma y el tipo que espera cada pérdida
3. **Usar** `torch.optim` en el ciclo de entrenamiento
4. **Explicar** qué agregan momentum, Adam y AdamW
5. **Ajustar** la tasa de aprendizaje y aplicar un scheduler
6. **Comparar** optimizadores de forma justa

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Pérdidas para Regresión](1-teoria/01-perdidas-regresion.md)
- [02 - Pérdidas para Clasificación](1-teoria/02-perdidas-clasificacion.md)
- [03 - Optimizadores: SGD y Momentum](1-teoria/03-sgd-momentum.md)
- [04 - Adam y AdamW](1-teoria/04-adam-adamw.md)
- [05 - Schedulers y Recorte de Gradiente](1-teoria/05-schedulers.md)
- [Notebook interactivo](1-teoria/notebooks/08_perdidas_optimizadores.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Pérdidas de Regresión](2-practicas/practica-01-perdidas-regresion/README.md)
- [Práctica 2: Pérdidas de Clasificación](2-practicas/practica-02-perdidas-clasificacion/README.md)
- [Práctica 3: Optimizadores por Dentro](2-practicas/practica-03-optimizadores/README.md)
- [Práctica 4: Tasa de Aprendizaje y Schedulers](2-practicas/practica-04-tasa-schedulers/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Comparador de Optimizadores](3-proyecto/README.md)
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

- [Week 07: nn.Module y Construcción de Modelos](../week-07-nn_module_y_construccion_de_modelos/README.md)
- Escribir un MLP con `nn.Module` y guardarlo
- El ciclo de entrenamiento hecho a mano ([Week 06](../week-06-autograd_y_diferenciacion_automatica/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-08-loss_functions_y_optimizadores
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ Softmax antes de CrossEntropyLoss: se aplica dos veces y aprende peor
perdida = nn.CrossEntropyLoss()(torch.softmax(modelo(X), dim=1), y)
# ✅ Pasa los logits
perdida = nn.CrossEntropyLoss()(modelo(X), y)

# ❌ Clases como float: RuntimeError
y = torch.tensor([0.0, 2.0, 1.0])
# ✅ Índices enteros
y = torch.tensor([0, 2, 1])

# ❌ Falta zero_grad: los gradientes se acumulan entre pasos
perdida.backward()
optimizador.step()
# ✅
optimizador.zero_grad()
perdida.backward()
optimizador.step()

# ❌ Optimizador creado con los parámetros de otro modelo: nada cambia
optimizador = torch.optim.Adam(modelo_viejo.parameters())
```

---

## ❓ Preguntas Frecuentes

### ¿Qué optimizador uso si no sé cuál?

AdamW con tasa `1e-3`. Es un buen punto de partida para casi todo. SGD con momentum puede igualarlo o superarlo, pero pide más ajuste.

### ¿Por qué mi pérdida de entropía cruzada no llega a cero?

Es normal: solo llega a cero si el modelo está totalmente seguro y acierta siempre. Compárala con `ln(clases)`, el valor de adivinar al azar.

### ¿Puedo comparar un MSE de 0.3 con una entropía cruzada de 0.3?

No. Cada pérdida tiene su escala. Compara modelos con la misma pérdida y los mismos datos.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 07](../week-07-nn_module_y_construccion_de_modelos/README.md) | [Bootcamp](../README.md) | [Week 09](../week-09-datasets_y_dataloaders/README.md) |

---

_Week 08 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
