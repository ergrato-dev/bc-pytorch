# 📅 Semana 05: Introducción a PyTorch y Tensores

> Primer contacto con PyTorch. Un tensor es un array de NumPy que además puede vivir en una GPU y calcular gradientes. Esta semana dominas su forma, su tipo y sus operaciones.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Explicar** qué aporta PyTorch sobre NumPy
2. **Crear** tensores y controlar su `shape`, `dtype` y `device`
3. **Reorganizar** tensores con `reshape`, `permute`, `squeeze` y `unsqueeze`
4. **Operar** con broadcasting, reducciones y `@` sobre lotes
5. **Convertir** entre NumPy y PyTorch sabiendo cuándo comparten memoria
6. **Construir** un clasificador por vecinos solo con tensores

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - PyTorch y Tensores](1-teoria/01-introduccion-pytorch-tensores.md)
- [02 - Tipo y Dispositivo](1-teoria/02-dtype-device.md)
- [03 - Indexación y Cambios de Forma](1-teoria/03-indexacion-formas.md)
- [04 - Operaciones con Tensores](1-teoria/04-operaciones-tensores.md)
- [05 - NumPy, Memoria y Reproducibilidad](1-teoria/05-numpy-memoria.md)
- [Notebook interactivo](1-teoria/notebooks/05_tensores.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Crear Tensores](2-practicas/practica-01-crear-tensores/README.md)
- [Práctica 2: Cambios de Forma](2-practicas/practica-02-formas/README.md)
- [Práctica 3: Operaciones y Producto Matricial](2-practicas/practica-03-operaciones/README.md)
- [Práctica 4: NumPy, Distancias y Vecinos](2-practicas/practica-04-numpy-distancias/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Clasificador por Vecinos con Tensores](3-proyecto/README.md)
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

- [Week 04: NumPy, Broadcasting y Visualización](../week-04-numpy_y_visualizacion/README.md)
- Formas, ejes y broadcasting en NumPy: es la base de toda la semana
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-05-tensores_pytorch
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ .to() no modifica el tensor
x.to(device)
# ✅
x = x.to(device)

# ❌ NumPy da float64 y los pesos son float32
torch.from_numpy(datos) @ W
# ✅
torch.tensor(datos, dtype=torch.float32) @ W

# ❌ reshape para mover canales: mezcla píxeles
imagen.reshape(3, alto, ancho)
# ✅
imagen.permute(2, 0, 1)

# ❌ squeeze sin eje puede eliminar el lote
salida.squeeze()
# ✅
salida.squeeze(1)
```

---

## ❓ Preguntas Frecuentes

### ¿Necesito una GPU?

No. Las semanas 05 a 10 se hacen bien en CPU.

### ¿Por qué `torch.cuda.is_available()` da `False` aunque tengo GPU?

El entorno de esta semana instala PyTorch solo para CPU, que descarga mucho menos. Es lo esperado.

### ¿Dejo de usar NumPy?

No. Conviven: NumPy y Matplotlib para preparar y graficar, PyTorch para el modelo.

### ¿k-NN es deep learning?

No: no aprende pesos. Sirve para practicar tensores y será una buena línea base para tus redes.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 04](../week-04-numpy_y_visualizacion/README.md) | [Bootcamp](../README.md) | [Week 06](../week-06-autograd_y_diferenciacion_automatica/README.md) |

---

_Week 05 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
