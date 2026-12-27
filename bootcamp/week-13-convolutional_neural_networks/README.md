# 📅 Semana 13: Convolutional Neural Networks (CNNs)

> Una red lineal ve una imagen como una lista de números sueltos. Una red convolucional mira pedazos vecinos y busca el mismo patrón en todas partes.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Preparar** imágenes como tensores `[N, C, H, W]`
2. **Calcular** una convolución a mano y con `nn.Conv2d`
3. **Predecir** el tamaño de salida con padding y stride
4. **Explicar** el pooling y el campo receptivo
5. **Construir** y entrenar una CNN completa
6. **Comparar** una CNN con una red lineal usando los mismos datos

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Imágenes como Tensores](1-teoria/01-imagenes-tensores.md)
- [02 - La Convolución](1-teoria/02-convolucion.md)
- [03 - Padding, Stride y Tamaño](1-teoria/03-padding-stride.md)
- [04 - Pooling y Campo Receptivo](1-teoria/04-pooling-campo-receptivo.md)
- [05 - Una CNN Completa](1-teoria/05-cnn-completa.md)
- [Notebook interactivo](1-teoria/notebooks/13_redes_convolucionales.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Imágenes y Lotes](2-practicas/practica-01-imagenes-lotes/README.md)
- [Práctica 2: La Convolución a Mano](2-practicas/practica-02-convolucion-a-mano/README.md)
- [Práctica 3: Tamaños y Campo Receptivo](2-practicas/practica-03-tamanos-campo/README.md)
- [Práctica 4: CNN contra Red Lineal](2-practicas/practica-04-cnn-contra-lineal/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Clasificador de Imágenes](3-proyecto/README.md)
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

- [Week 12: Regularización y Normalización](../week-12-regularizacion_y_normalizacion/README.md)
- Entrenador con parada temprana ([Week 10](../week-10-training_loops_y_evaluacion/README.md))
- `Dataset` y `DataLoader` ([Week 09](../week-09-datasets_y_dataloaders/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-13-convolutional_neural_networks
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: las imágenes son pequeñas y no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ Canales al final: Conv2d espera [N, C, H, W]
nn.Conv2d(3, 16, 3)(torch.rand(8, 32, 32, 3))
# ✅
nn.Conv2d(3, 16, 3)(torch.rand(8, 32, 32, 3).permute(0, 3, 1, 2))

# ❌ reshape para mover canales: no da error, pero mezcla los píxeles
imagen.reshape(3, 32, 32)
# ✅
imagen.permute(2, 0, 1)

# ❌ Contar a mano la entrada de la capa lineal y equivocarse
nn.Sequential(nn.Conv2d(3, 16, 3), nn.Flatten(), nn.Linear(16 * 32 * 32, 10))
# ✅ Con promedio global solo importan los canales
nn.Sequential(nn.Conv2d(3, 16, 3), nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(16, 10))

# ❌ Imagen en uint8: la convolución espera float
modelo(torch.from_numpy(imagen))
# ✅
modelo(torch.from_numpy(imagen).float() / 255)
```

---

## ❓ Preguntas Frecuentes

### ¿Cuántos canales y capas pongo?

Empieza con 3 bloques y duplica los canales en cada uno: 16, 32, 64. Agrega más solo si el modelo no logra aprender el entrenamiento.

### ¿Por qué casi siempre kernels de 3x3?

Dos capas de 3x3 ven lo mismo que una de 5x5, con menos parámetros y una activación más en medio.

### ¿Mis imágenes deben medir lo mismo?

Dentro de un lote, sí. Redimensiona al cargar. Con promedio global, la red acepta otros tamaños en lotes distintos.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 12](../week-12-regularizacion_y_normalizacion/README.md) | [Bootcamp](../README.md) | [Week 14](../week-14-cnns_avanzadas_y_arquitecturas/README.md) |

---

_Week 13 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
