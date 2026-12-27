# 📅 Semana 17: Secuencias con RNN, LSTM y GRU

> En una frase o en una serie de ventas el orden importa. Una red recurrente lee paso a paso y guarda un resumen de lo que ya vio.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Preparar** secuencias en lotes `[N, T, C]` sin mirar el futuro
2. **Escribir** una celda recurrente a mano
3. **Explicar** por qué el gradiente se desvanece con el tiempo
4. **Usar** LSTM y GRU, y saber qué controla su memoria
5. **Manejar** secuencias de distinta longitud
6. **Comparar** un pronóstico contra líneas base simples

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Secuencias y Ventanas](1-teoria/01-secuencias.md)
- [02 - La Celda Recurrente](1-teoria/02-rnn.md)
- [03 - El Gradiente en el Tiempo](1-teoria/03-gradiente-tiempo.md)
- [04 - LSTM y GRU](1-teoria/04-lstm-gru.md)
- [05 - Longitud Variable y Evaluación](1-teoria/05-longitud-variable.md)
- [Notebook interactivo](1-teoria/notebooks/17_redes_recurrentes.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Ventanas Temporales](2-practicas/practica-01-ventanas-temporales/README.md)
- [Práctica 2: La Celda a Mano](2-practicas/practica-02-celda-a-mano/README.md)
- [Práctica 3: LSTM, GRU y Memoria](2-practicas/practica-03-lstm-gru/README.md)
- [Práctica 4: Longitud Variable](2-practicas/practica-04-longitud-variable/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Pronóstico de Series](3-proyecto/README.md)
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

- [Week 16: Fine-tuning de Modelos de Visión](../week-16-fine_tuning_modelos_de_vision/README.md)
- Entrenador con parada temprana ([Week 10](../week-10-training_loops_y_evaluacion/README.md))
- Recorte del gradiente ([Week 16](../week-16-fine_tuning_modelos_de_vision/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-17-rnn_lstm_y_gru
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: las redes son pequeñas y no necesitas GPU. No hay descargas de datos ni de pesos.

---

## ⚠️ Errores Comunes

```python
# ❌ Olvidar batch_first: PyTorch lee [T, N, C] y mezcla ejemplos con pasos, sin avisar
nn.LSTM(4, 32)(torch.rand(8, 50, 4))
# ✅
nn.LSTM(4, 32, batch_first=True)(torch.rand(8, 50, 4))

# ❌ División al azar en una serie: entrenas con el futuro
train_test_split(ventanas, shuffle=True)
# ✅ Por fecha: primero entrenamiento, después validación, después prueba
train, val = serie[:corte], serie[corte:]

# ❌ Último paso con relleno: toma el resumen después de leer ceros
salida[:, -1]
# ✅ Empaqueta y usa h_n
_, (h, _) = lstm(pack_padded_sequence(x, largos, batch_first=True, enforce_sorted=False))
resumen = h[-1]

# ❌ Arrastrar el estado entre lotes sin cortar el grafo: error en el segundo backward
salida, estado = lstm(x, estado)
# ✅
estado = tuple(s.detach() for s in estado)
```

---

## ❓ Preguntas Frecuentes

### ¿LSTM o GRU?

Prueba GRU primero: tiene menos parámetros y suele dar un resultado parecido. La diferencia entre ambas casi siempre es menor que la de tener mejores datos.

### ¿No están superadas por los Transformers?

En texto, sí. Siguen siendo útiles con series cortas, pocos datos o cuando los datos llegan uno a uno y la memoria es poca. Además explican el problema que la atención resuelve (semana 18).

### Mi red no le gana a "repetir el valor de hace 7 días". ¿Qué hago?

Revisa el escalado y las ventanas. Si todo está bien, quizá la serie no tiene más que aprender. Es un resultado válido.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 16](../week-16-fine_tuning_modelos_de_vision/README.md) | [Bootcamp](../README.md) | [Week 18](../week-18-mecanismo_de_atencion/README.md) |

---

_Week 17 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
