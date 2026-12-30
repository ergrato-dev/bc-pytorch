# 📅 Semana 24: Proyecto Final Integrador

> Última semana. Unes lo que ya sabes hacer en un proyecto tuyo, de la pregunta al servicio, y lo defiendes.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Convertir** una idea en una decisión, una métrica y un criterio de éxito
2. **Separar** los datos sin fugas y demostrarlo con código
3. **Comparar** experimentos con una línea base y varias semillas
4. **Evaluar** una sola vez, con un intervalo y por grupos
5. **Entregar** un proyecto que otra persona puede repetir
6. **Sustentar** cada decisión y decir qué no sabes

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Del Problema al Plan](1-teoria/01-plan.md)
- [02 - Datos sin Fugas](1-teoria/02-datos.md)
- [03 - Línea Base y Experimentos](1-teoria/03-experimentos.md)
- [04 - Evaluar y Decidir](1-teoria/04-evaluar.md)
- [05 - Entregar y Sustentar](1-teoria/05-entregar.md)
- [Notebook interactivo](1-teoria/notebooks/24_proyecto_final.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Del Problema al Plan](2-practicas/practica-01-del-problema-al-plan/README.md)
- [Práctica 2: Partir sin Fugas](2-practicas/practica-02-partir-sin-fugas/README.md)
- [Práctica 3: Experimentos Comparables](2-practicas/practica-03-experimentos-comparables/README.md)
- [Práctica 4: El Examen Final](2-practicas/practica-04-el-examen-final/README.md)

### Proyecto Final (3-proyecto/) 🚀

- [Proyecto: De la Pregunta al Servicio](3-proyecto/README.md)
- **Único entregable obligatorio**, sobre el dominio que te asignó el instructor

---

## ⏱️ Distribución del Tiempo (7 horas)

| Actividad | Tiempo |
|---|:---:|
| 📖 Teoría | 1h |
| 💻 Prácticas | 2h |
| 🚀 Proyecto | 4h |

---

## 📋 Requisitos Previos

- [Week 23: Despliegue con Docker](../week-23-despliegue_con_docker/README.md): tu servicio se reutiliza en el proyecto
- Un modelo y unos datos **tuyos** de las semanas 11 a 22
- **Docker 27+** para el servicio del proyecto ([guía](../../docs/setup/con-docker.md)). La teoría y las prácticas también funcionan con Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-24-proyecto_final_integrador
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU. Si tu modelo viene de las semanas 15, 16 o 20, trabaja en el entorno de esa semana, que ya tiene sus bibliotecas.

---

## ⚠️ Errores Comunes

```python
# ❌ Repartir filas cuando varias son de la misma persona
train, test = train_test_split(tabla)
# ✅ Repartir personas
clientes = rng.permutation(tabla["cliente"].unique())

# ❌ Elegir el modelo mirando la prueba
mejor = min(modelos, key=lambda m: error(m, test))
# ✅ Elegir en validación y abrir la prueba una vez
mejor = min(modelos, key=lambda m: error(m, val))

# ❌ Un umbral por costumbre
llamar = p >= 0.5
# ✅ Un umbral que sale de los costos
llamar = p >= COSTO_LLAMADA / COSTO_DEVOLUCION
```

---

## ❓ Preguntas Frecuentes

### ¿Puedo empezar un modelo nuevo?

Puedes, pero no se recomienda: son 4 horas. Reutiliza un modelo y unos datos tuyos, y dedica el tiempo a decidir, medir y explicar.

### Mi red no supera a la línea base. ¿Repruebo?

No. Se califica cómo lo mediste y qué concluyes. Entrega el mejor de los dos y dilo en la ficha.

### ¿Necesito una GPU?

No. Elige un modelo que se entrene en tu equipo en pocos minutos.

### ¿Tengo que hacer todo desde cero?

No. Reutiliza tu código de semanas anteriores y di de cuál viene. Tienes que poder explicarlo todo.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 23](../week-23-despliegue_con_docker/README.md) | [Bootcamp](../README.md) | 🎓 Fin del bootcamp |

---

_Week 24 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 30/12/2026
