# 📅 Semana 04: NumPy, Broadcasting y Visualización

> NumPy guarda los números en arrays y opera sobre todos a la vez. Lo que aprendas de formas, ejes y broadcasting se usa igual en los tensores de PyTorch.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Crear** arrays y leer su `shape`, `ndim` y `dtype`
2. **Seleccionar** datos con slices, máscaras e índices, y distinguir vista de copia
3. **Reemplazar** bucles por operaciones vectorizadas y reducciones por eje
4. **Predecir** el resultado del broadcasting a partir de las formas
5. **Aplicar** el producto matricial `@`
6. **Comunicar** resultados con gráficos de matplotlib bien rotulados

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Arrays: Forma y Tipo](1-teoria/01-arrays.md)
- [02 - Selección, Vistas y Copias](1-teoria/02-seleccion-vistas-copias.md)
- [03 - Vectorización, Ejes y Producto Matricial](1-teoria/03-vectorizacion-ejes.md)
- [04 - Broadcasting](1-teoria/04-broadcasting.md)
- [05 - Visualización con Matplotlib](1-teoria/05-visualizacion.md)
- [Notebook interactivo](1-teoria/notebooks/04_numpy_visualizacion.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Arrays y Selección](2-practicas/practica-01-arrays-seleccion/README.md)
- [Práctica 2: Vectorización y Ejes](2-practicas/practica-02-vectorizacion-ejes/README.md)
- [Práctica 3: Broadcasting](2-practicas/practica-03-broadcasting/README.md)
- [Práctica 4: Visualización](2-practicas/practica-04-visualizacion/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Análisis Vectorizado de un Dataset](3-proyecto/README.md)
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

- [Week 03: Funciones, Módulos y Clases](../week-03-funciones_modulos_y_clases/README.md)
- Funciones, módulos y clases
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-04-numpy_y_visualizacion
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

---

## ⚠️ Errores Comunes

```python
# ❌ and / or con arrays: ValueError
a[a > 2 and a < 7]
# ✅
a[(a > 2) & (a < 7)]

# ❌ (n,) contra (n, 1): da (n, n) sin avisar
error = (real - predicho).mean()
# ✅ Iguala las formas primero
error = (real - predicho.squeeze(1)).mean()

# ❌ reshape no transpone
tabla.reshape(3, 2)
# ✅
tabla.T
```

---

## ❓ Preguntas Frecuentes

### ¿Debo memorizar todas las funciones de NumPy?

No. Aprende formas, ejes y broadcasting. El resto se consulta.

### ¿Por qué no usamos pandas?

Pandas es útil para tablas con nombres y tipos mixtos, y está instalado si lo quieres probar. Aquí el foco es NumPy, porque sus reglas de forma son las de PyTorch.

### ¿Está prohibido usar `for`?

No. Evita recorrer los datos elemento por elemento. Recorrer unas pocas categorías o gráficos es normal.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 03](../week-03-funciones_modulos_y_clases/README.md) | [Bootcamp](../README.md) | [Week 05](../week-05-tensores_pytorch/README.md) |

---

_Week 04 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
