# 📅 Semana 22: Interpretabilidad y Visualización

> Tu modelo acierta. ¿Por la razón correcta? Esta semana le preguntas en qué se apoya y, sobre todo, compruebas si la respuesta es cierta.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Distinguir** explicaciones globales, locales e internas
2. **Medir** la importancia de cada columna barajándola
3. **Repartir** un puntaje entre las variables con gradientes integrados
4. **Ver** en qué zona de una imagen se apoya una CNN con Grad-CAM
5. **Descubrir** un atajo y comprobarlo con un experimento
6. **Comparar** una explicación con el azar y con una red sin entrenar

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Qué Pregunta Responde una Explicación](1-teoria/01-que-explicar.md)
- [02 - Importancia por Permutación](1-teoria/02-permutacion.md)
- [03 - Gradientes Integrados](1-teoria/03-gradientes-integrados.md)
- [04 - Grad-CAM y los Atajos](1-teoria/04-grad-cam.md)
- [05 - Comprobar una Explicación](1-teoria/05-comprobar.md)
- [Notebook interactivo](1-teoria/notebooks/22_interpretabilidad.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Barajar Columnas](2-practicas/practica-01-barajar-columnas/README.md)
- [Práctica 2: Gradientes Integrados](2-practicas/practica-02-gradientes-integrados/README.md)
- [Práctica 3: Grad-CAM y el Atajo](2-practicas/practica-03-grad-cam-atajo/README.md)
- [Práctica 4: Comprobar una Explicación](2-practicas/practica-04-comprobar-explicacion/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Auditoría de un Modelo](3-proyecto/README.md)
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

- [Week 21: Optimización de Hiperparámetros](../week-21-optimizacion_hiperparametros/README.md)
- Gradientes con `autograd` ([Week 06](../week-06-autograd_y_diferenciacion_automatica/README.md))
- Mapas de características de una CNN ([Week 13](../week-13-convolutional_neural_networks/README.md))
- Pesos de atención ([Week 18](../week-18-mecanismo_de_atencion/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-22-interpretabilidad_y_visualizacion
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: cada red de los ejemplos se entrena en segundos. No hay descargas de datos ni de pesos.

---

## ⚠️ Errores Comunes

```python
# ❌ Hook sin retirar: sigue guardando en cada llamada
red.conv.register_forward_hook(guardar)
# ✅
gancho = red.conv.register_forward_hook(guardar)
red(x)
gancho.remove()

# ❌ Barajar cada columna por separado cuando dicen lo mismo
importancia(red, X_val, y_val, [0]), importancia(red, X_val, y_val, [5])
# ✅
importancia(red, X_val, y_val, [0, 5])

# ❌ Explicar una red en modo entrenamiento: el dropout cambia la respuesta en cada pasada
grad_cam(red, x, clases)
# ✅
red.eval()
grad_cam(red, x, clases)

# ❌ Gradiente respecto a una entrada que no lo pide
torch.autograd.grad(red(x)[0, 1], x)
# ✅
x = x.clone().requires_grad_()
torch.autograd.grad(red(x)[0, 1], x)
```

---

## ❓ Preguntas Frecuentes

### ¿Qué método uso?

Tabla: permutación, y gradientes integrados para un caso. Imágenes con CNN: Grad-CAM. Texto: ocultar palabras. Empieza por el más simple que responda tu pregunta.

### Dos métodos me dan explicaciones distintas. ¿Cuál está mal?

Quizá ninguno: responden preguntas distintas. Compáralos con la prueba de borrado y contra el azar.

### ¿Si la explicación tiene sentido, es correcta?

No. Que coincida con lo que esperabas es justo cuando menos la revisas. Hazle las mismas pruebas.

### ¿Con esto demuestro que mi modelo es justo?

No. Puedes encontrar un problema, pero no encontrarlo no prueba que no exista. Mide también la métrica por grupos.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 21](../week-21-optimizacion_hiperparametros/README.md) | [Bootcamp](../README.md) | [Week 23](../week-23-despliegue_con_docker/README.md) |

---

_Week 22 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 30/12/2026
