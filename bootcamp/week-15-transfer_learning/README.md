# 📅 Semana 15: Transfer Learning

> Una red entrenada con más de un millón de fotos ya sabe reconocer bordes, texturas y formas. Con transfer learning aprovechas ese trabajo y solo entrenas la última parte con tus imágenes.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Explicar** qué se transfiere de un modelo a otro
2. **Cargar** un modelo con pesos entrenados y sus transformaciones
3. **Extraer** características y entrenar una sonda lineal
4. **Congelar** capas y reemplazar la cabeza
5. **Comparar** contra entrenar desde cero con pocos datos
6. **Revisar** licencias y sesgos antes de usar un modelo

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Qué se Transfiere](1-teoria/01-que-se-transfiere.md)
- [02 - Cargar un Modelo Entrenado](1-teoria/02-cargar-modelos.md)
- [03 - Extraer Características](1-teoria/03-extraer-caracteristicas.md)
- [04 - Cambiar la Cabeza](1-teoria/04-cambiar-cabeza.md)
- [05 - ¿Valió la Pena?](1-teoria/05-evaluar-transferencia.md)
- [Notebook interactivo](1-teoria/notebooks/15_transfer_learning.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Usar un Modelo Entrenado](2-practicas/practica-01-modelo-entrenado/README.md)
- [Práctica 2: Extraer Características](2-practicas/practica-02-extraer-caracteristicas/README.md)
- [Práctica 3: Cambiar la Cabeza](2-practicas/practica-03-cambiar-cabeza/README.md)
- [Práctica 4: Aprender con Pocos Datos](2-practicas/practica-04-pocos-datos/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Clasificador con Transfer Learning](3-proyecto/README.md)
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

- [Week 14: CNNs Avanzadas y Arquitecturas Modernas](../week-14-cnns_avanzadas_y_arquitecturas/README.md)
- Tu conjunto de imágenes de la semana 13
- Formas de una CNN y promedio global ([Week 13](../week-13-convolutional_neural_networks/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-15-transfer_learning
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: solo se entrena la última capa. La primera vez se descargan unos 92 MB entre pesos y fotos desde `download.pytorch.org`. Con Docker quedan guardados en el volumen `bootcamp-datos`, que también usa la semana 16.

---

## ⚠️ Errores Comunes

```python
# ❌ Transformaciones inventadas: el modelo espera otra escala y otra normalización
preparar = v2.Compose([v2.Resize(224), v2.ToImage()])
# ✅ Las que corresponden a esos pesos
preparar = models.ResNet18_Weights.IMAGENET1K_V1.transforms()

# ❌ Congelar después de cambiar la cabeza: también la congela
red.fc = nn.Linear(512, 3)
for p in red.parameters(): p.requires_grad = False
# ✅ Primero congelar, después reemplazar
for p in red.parameters(): p.requires_grad = False
red.fc = nn.Linear(512, 3)

# ❌ Congelada, pero en train(): BatchNorm sigue cambiando sus promedios
red.train()
# ✅ El cuerpo congelado se queda en eval()
red.eval()
red.fc.train()

# ❌ Cargar pesos sin fijar la versión: DEFAULT puede cambiar con torchvision
models.resnet18(weights="DEFAULT")
# ✅
models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)
```

---

## ❓ Preguntas Frecuentes

### ¿Sirve si mis imágenes no se parecen a ImageNet?

Muchas veces sí: bordes y texturas son útiles en casi todo. La ventaja baja con radiografías, espectrogramas o imágenes de satélite. Mídelo contra una línea base.

### ¿Cuántas imágenes necesito?

Con una sonda lineal, unas decenas por clase suelen dar un buen punto de partida. Dibuja la curva de datos para saber si te faltan.

### ¿Qué modelo elijo?

Empieza con uno pequeño: ResNet-18 o MobileNetV3-Small. Cambia solo si la validación mejora lo suficiente para justificar el costo.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 14](../week-14-cnns_avanzadas_y_arquitecturas/README.md) | [Bootcamp](../README.md) | [Week 16](../week-16-fine_tuning_modelos_de_vision/README.md) |

---

_Week 15 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
