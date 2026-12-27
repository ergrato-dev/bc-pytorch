# 📅 Semana 18: Mecanismo de Atención

> En vez de resumir toda la secuencia en un vector, el modelo vuelve a mirarla y decide qué parte le sirve en cada momento.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Explicar** la atención como una búsqueda con consulta, claves y valores
2. **Programar** la atención de producto escalado y comprobarla contra PyTorch
3. **Aplicar** máscaras para ignorar el relleno y para no mirar el futuro
4. **Dividir** la atención en varias cabezas
5. **Agregar** posición, porque la atención no conoce el orden
6. **Leer** los pesos de atención sin confundirlos con una explicación

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - La Atención como Búsqueda](1-teoria/01-busqueda-suave.md)
- [02 - Producto Escalado](1-teoria/02-producto-escalado.md)
- [03 - Máscaras](1-teoria/03-mascaras.md)
- [04 - Varias Cabezas](1-teoria/04-varias-cabezas.md)
- [05 - Posición, Costo e Interpretación](1-teoria/05-posicion-costo.md)
- [Notebook interactivo](1-teoria/notebooks/18_atencion.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Búsqueda Suave](2-practicas/practica-01-busqueda-suave/README.md)
- [Práctica 2: Máscaras](2-practicas/practica-02-mascaras/README.md)
- [Práctica 3: Varias Cabezas y Posición](2-practicas/practica-03-varias-cabezas/README.md)
- [Práctica 4: Clasificar Comentarios](2-practicas/practica-04-clasificar-comentarios/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Clasificador de Textos con Atención](3-proyecto/README.md)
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

- [Week 17: Secuencias con RNN, LSTM y GRU](../week-17-rnn_lstm_y_gru/README.md)
- Producto de matrices por lotes y broadcasting ([Week 05](../week-05-tensores_pytorch/README.md))
- Embeddings ([Week 11](../week-11-redes_neuronales_feedforward/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-18-mecanismo_de_atencion
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: las redes son pequeñas y no necesitas GPU. No hay descargas de datos ni de pesos.

---

## ⚠️ Errores Comunes

```python
# ❌ Poner en cero los pesos después de softmax: ya no suman 1
pesos = puntajes.softmax(-1) * visible
# ✅ -inf antes de softmax
pesos = puntajes.masked_fill(~visible, -torch.inf).softmax(-1)

# ❌ Confundir el sentido de la máscara: en key_padding_mask, True significa IGNORAR
atencion(x, x, x, key_padding_mask=ids != 0)
# ✅ (en F.scaled_dot_product_attention es al revés: True significa PARTICIPA)
atencion(x, x, x, key_padding_mask=ids == 0)

# ❌ Separar cabezas con view directo a [N, H, T, D]: mezcla pasos con cabezas, sin avisar
q.view(N, H, T, D)
# ✅
q.view(N, T, H, D).transpose(1, 2)

# ❌ Olvidar batch_first: PyTorch lee [T, N, C]
nn.MultiheadAttention(32, 4)
# ✅
nn.MultiheadAttention(32, 4, batch_first=True)
```

---

## ❓ Preguntas Frecuentes

### ¿La atención reemplaza a la red recurrente?

Puede. Al principio se usó encima de una GRU o LSTM. Los Transformers (semana 19) quitan la parte recurrente y dejan solo atención.

### ¿Por qué mi GRU le gana a la autoatención?

Con pocos datos es normal. La GRU ya trae la idea de orden; la autoatención tiene que aprenderla. La ventaja se invierte con muchos datos o con modelos preentrenados (semana 20).

### ¿El mapa de atención me dice por qué decidió el modelo?

No por sí solo. Dos modelos con el mismo acierto pueden mirar palabras opuestas. Lo verás en el notebook, y en la semana 22 aprenderás a comprobarlo.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 17](../week-17-rnn_lstm_y_gru/README.md) | [Bootcamp](../README.md) | [Week 19](../week-19-transformers_desde_cero/README.md) |

---

_Week 18 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
