# 📅 Semana 21: Optimización de Hiperparámetros

> Llevas semanas escribiendo `lr=3e-3` sin justificarlo. Esta semana lo buscas con método y, sobre todo, aprendes a no engañarte con el resultado.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Distinguir** parámetros de hiperparámetros y decidir cuáles ajustar primero
2. **Medir** el ruido entre semillas antes de comparar
3. **Definir** un espacio de búsqueda con la escala correcta
4. **Buscar** con rejilla, al azar y con Optuna
5. **Cortar** temprano las corridas malas
6. **Confirmar** el ganador sin sobreajustar la validación

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Qué Ajustar y en Qué Orden](1-teoria/01-que-ajustar.md)
- [02 - El Espacio de Búsqueda](1-teoria/02-espacio-busqueda.md)
- [03 - Buscar con Optuna](1-teoria/03-optuna.md)
- [04 - Cortar Temprano y Cuidar el Presupuesto](1-teoria/04-cortar-presupuesto.md)
- [05 - Confirmar sin Engañarse](1-teoria/05-confirmar.md)
- [Notebook interactivo](1-teoria/notebooks/21_hiperparametros.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Ruido y Escala](2-practicas/practica-01-ruido-escala/README.md)
- [Práctica 2: Rejilla y Azar](2-practicas/practica-02-rejilla-azar/README.md)
- [Práctica 3: Un Estudio con Optuna](2-practicas/practica-03-primer-estudio/README.md)
- [Práctica 4: Confirmar al Ganador](2-practicas/practica-04-confirmar-ganador/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Búsqueda de Hiperparámetros](3-proyecto/README.md)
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

- [Week 20: Fine-tuning de Transformers con Hugging Face](../week-20-fine_tuning_con_hugging_face/README.md)
- Validación, prueba y parada temprana ([Week 10](../week-10-training_loops_y_evaluacion/README.md))
- Dropout y weight decay ([Week 12](../week-12-regularizacion_y_normalizacion/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-21-optimizacion_hiperparametros
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: cada entrenamiento de los ejemplos tarda menos de un segundo, así puedes hacer cientos. No hay descargas de datos ni de pesos.

---

## ⚠️ Errores Comunes

```python
# ❌ Escala lineal para la tasa: el 90% de los intentos cae entre 0.1 y 1
trial.suggest_float("lr", 1e-5, 1.0)
# ✅
trial.suggest_float("lr", 1e-5, 1.0, log=True)

# ❌ Optimizar sobre la prueba: ya no queda nada para medir de verdad
return exactitud(red, i_test)
# ✅
return exactitud(red, i_val)

# ❌ Reportar el mejor valor de la búsqueda como resultado
print(estudio.best_value)
# ✅ Reentrenar con semillas nuevas y medir una vez en prueba
print(confirmar(estudio.best_params, semillas=range(10, 15)))

# ❌ Dirección equivocada: por defecto Optuna minimiza
optuna.create_study()
# ✅ Si la métrica es exactitud o F1
optuna.create_study(direction="maximize")
```

---

## ❓ Preguntas Frecuentes

### ¿Cuántos intentos necesito?

Con 3 a 5 hiperparámetros, entre 20 y 50 suelen bastar. Mira la curva del mejor valor: si lleva 15 intentos plana, para.

### ¿Optuna siempre le gana a la búsqueda al azar?

No. Con pocos intentos pueden empatar. Su ventaja crece cuando cada entrenamiento es caro y hay varios hiperparámetros que importan.

### ¿Y si mi modelo tarda una hora?

Busca con menos datos o menos épocas, corta temprano y ajusta solo la tasa de aprendizaje. Confirma al final con el entrenamiento completo.

### ¿Ajustar hiperparámetros arregla un modelo malo?

Pocas veces. Primero revisa datos, fugas y errores (semana 10). Una buena búsqueda da unos puntos más; mejores datos suelen dar más que eso.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 20](../week-20-fine_tuning_con_hugging_face/README.md) | [Bootcamp](../README.md) | [Week 22](../week-22-interpretabilidad_y_visualizacion/README.md) |

---

_Week 21 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 27/12/2026
