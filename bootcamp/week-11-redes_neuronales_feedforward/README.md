# 📅 Semana 11: Redes Neuronales Feedforward

> Una red feedforward pasa los datos en una sola dirección, de la entrada a la salida. Es la base de todo lo que sigue. Esta semana la diseñas con criterio y la aplicas a tablas e imágenes pequeñas.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Elegir** ancho, profundidad y capa de salida según la tarea
2. **Medir** cómo viaja el gradiente en una red profunda
3. **Agregar** conexiones residuales
4. **Clasificar** imágenes pequeñas con un MLP y explicar sus límites
5. **Representar** categorías con embeddings
6. **Analizar** los errores y comparar con modelos simples

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Diseñar un MLP](1-teoria/01-arquitectura.md)
- [02 - Profundidad y Gradientes](1-teoria/02-profundidad-gradientes.md)
- [03 - Imágenes con un MLP](1-teoria/03-imagenes-planas.md)
- [04 - Embeddings para Categorías](1-teoria/04-embeddings-tablas.md)
- [05 - Dispositivo y Análisis de Errores](1-teoria/05-dispositivo-errores.md)
- [Notebook interactivo](1-teoria/notebooks/11_redes_feedforward.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Construir y Comparar Arquitecturas](2-practicas/practica-01-arquitecturas/README.md)
- [Práctica 2: Seguir el Gradiente](2-practicas/practica-02-gradientes/README.md)
- [Práctica 3: Embeddings para una Tabla](2-practicas/practica-03-embeddings/README.md)
- [Práctica 4: Dígitos y Análisis de Errores](2-practicas/practica-04-digitos-errores/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Clasificador Tabular del Dominio](3-proyecto/README.md)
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

- [Week 10: Training Loops y Evaluación](../week-10-training_loops_y_evaluacion/README.md)
- Entrenador con validación y parada temprana ([Week 10](../week-10-training_loops_y_evaluacion/README.md))
- Pipeline de datos con categorías ([Week 09](../week-09-datasets_y_dataloaders/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-11-redes_neuronales_feedforward
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ Imagen sin aplanar: "mat1 and mat2 shapes cannot be multiplied (256x8 and 64x32)"
nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 10))(imagenes)
# ✅
nn.Sequential(nn.Flatten(), nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 10))(imagenes)

# ❌ Embedding sin lugar para la categoría 0 (desconocida): IndexError
nn.Embedding(len(vocabulario), 4)
# ✅
nn.Embedding(len(vocabulario) + 1, 4)

# ❌ Categorías como float: el embedding necesita índices enteros
embedding(categorias.float())

# ❌ Modelo y datos en dispositivos distintos: RuntimeError
modelo.to("cuda")(x)
# ✅
modelo.to(device)(x.to(device))
```

---

## ❓ Preguntas Frecuentes

### ¿Más ancho o más profundo?

Para tablas, 2 o 3 capas ocultas suelen bastar. Prueba primero con el ancho. La profundidad brilla con imágenes, texto y audio.

### ¿Un MLP es la mejor opción para una tabla?

No siempre. Con pocas filas, los árboles potenciados suelen ganar o empatar con menos ajuste. Compara antes de decidir.

### ¿Necesito GPU?

No para esta semana. Con modelos tan pequeños, la CPU puede ser incluso más rápida.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 10](../week-10-training_loops_y_evaluacion/README.md) | [Bootcamp](../README.md) | [Week 12](../week-12-regularizacion_y_normalizacion/README.md) |

---

_Week 11 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
