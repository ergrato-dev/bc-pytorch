# 📅 Semana 09: Datasets y DataLoaders

> Un modelo aprende de lo que recibe. Esta semana conviertes archivos en lotes de tensores listos para entrenar, sin fugas de información y con resultados que se repiten.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Escribir** un `Dataset` propio
2. **Recorrer** datos por lotes con `DataLoader`
3. **Convertir** una tabla con números y categorías en tensores
4. **Separar** los datos en entrenamiento, validación y prueba sin fugas
5. **Transformar** ejemplos y cargar archivos solo cuando se necesitan
6. **Repetir** el mismo orden de lotes con una semilla

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - La Clase Dataset](1-teoria/01-dataset.md)
- [02 - DataLoader y Lotes](1-teoria/02-dataloader.md)
- [03 - De una Tabla a Tensores](1-teoria/03-tablas-csv.md)
- [04 - Dividir sin Fugas](1-teoria/04-divisiones-fugas.md)
- [05 - Transformar, Cargar y Repetir](1-teoria/05-transformaciones-rendimiento.md)
- [Notebook interactivo](1-teoria/notebooks/09_datasets_dataloaders.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Tu Primer Dataset](2-practicas/practica-01-dataset-propio/README.md)
- [Práctica 2: Lotes con DataLoader](2-practicas/practica-02-dataloader-lotes/README.md)
- [Práctica 3: De un CSV a Tensores sin Fugas](2-practicas/practica-03-tabla-sin-fugas/README.md)
- [Práctica 4: Archivos, Relleno y Workers](2-practicas/practica-04-archivos-collate/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Pipeline de Datos del Dominio](3-proyecto/README.md)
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

- [Week 08: Loss Functions y Optimizadores](../week-08-loss_functions_y_optimizadores/README.md)
- Clases y métodos especiales ([Week 03](../week-03-funciones_modulos_y_clases/README.md))
- Pandas básico y estandarización ([Week 04](../week-04-numpy_y_visualizacion/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-09-datasets_y_dataloaders
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ Estadísticas con todos los datos: la prueba influye en el entrenamiento
media = X.mean(dim=0)
# ✅ Solo con entrenamiento
media = X[train].mean(dim=0)

# ❌ Columnas float64 de pandas: "mat1 and mat2 must have the same dtype"
X = torch.tensor(tabla[columnas].values)
# ✅
X = torch.tensor(tabla[columnas].values, dtype=torch.float32)

# ❌ Sin shuffle, con el archivo ordenado por clase: cada lote trae una sola clase
DataLoader(datos_train, batch_size=32)
# ✅ Mezcla entrenamiento; no hace falta en validación ni prueba
DataLoader(datos_train, batch_size=32, shuffle=True)

# ❌ Leer el CSV en __getitem__: se abre el archivo una vez por ejemplo
def __getitem__(self, i):
    return pd.read_csv(self.ruta).iloc[i]
```

---

## ❓ Preguntas Frecuentes

### ¿Qué tamaño de lote uso?

32 o 64 es un buen comienzo. Si lo aumentas mucho, probablemente tengas que ajustar la tasa de aprendizaje.

### ¿Cuántos `num_workers` pongo?

Empieza con 0. Si el modelo espera por los datos, prueba 2 o 4 y mide. Con datos pequeños en memoria, más procesos suele ser más lento.

### ¿Para qué dos conjuntos, validación y prueba?

Con validación tomas decisiones: arquitectura, tasa, cuándo parar. La prueba se usa una vez, al final. Si eliges mirando la prueba, deja de ser una medida honesta.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 08](../week-08-loss_functions_y_optimizadores/README.md) | [Bootcamp](../README.md) | [Week 10](../week-10-training_loops_y_evaluacion/README.md) |

---

_Week 09 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
