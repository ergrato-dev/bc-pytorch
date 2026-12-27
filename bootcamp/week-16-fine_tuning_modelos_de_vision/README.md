# 📅 Semana 16: Fine-tuning de Modelos de Visión

> Entrenar solo la cabeza es un buen comienzo. El fine-tuning ajusta también el cuerpo: puede dar un salto cuando tus imágenes son distintas a las originales, o arruinar el modelo si vas demasiado rápido.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Decidir** cuántas capas descongelar
2. **Asignar** tasas de aprendizaje distintas por etapa
3. **Programar** calentamiento y descenso de la tasa
4. **Aumentar** imágenes con herramientas de torchvision
5. **Medir** si la confianza del modelo es creíble
6. **Entregar** un modelo con todo lo necesario para usarlo

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Cuánto Descongelar](1-teoria/01-cuanto-descongelar.md)
- [02 - Tasas por Etapa](1-teoria/02-tasas-por-etapa.md)
- [03 - Calentamiento, Recorte y BatchNorm](1-teoria/03-calentamiento-normalizacion.md)
- [04 - Aumento de Imágenes](1-teoria/04-aumento-imagenes.md)
- [05 - Evaluar, Calibrar y Entregar](1-teoria/05-evaluar-entregar.md)
- [Notebook interactivo](1-teoria/notebooks/16_fine_tuning.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Descongelar Etapas](2-practicas/practica-01-descongelar-etapas/README.md)
- [Práctica 2: Tasas y Programa](2-practicas/practica-02-tasas-y-programa/README.md)
- [Práctica 3: Aumento y Mezcla](2-practicas/practica-03-aumento-mezcla/README.md)
- [Práctica 4: Calibrar y Entregar](2-practicas/practica-04-calibrar-entregar/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Fine-tuning para tu Dominio](3-proyecto/README.md)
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

- [Week 15: Transfer Learning](../week-15-transfer_learning/README.md)
- Tu modelo y tus resultados de la semana 15: serán la línea base
- Grupos de parámetros ([Week 12](../week-12-regularizacion_y_normalizacion/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-16-fine_tuning_modelos_de_vision
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: los ejemplos usan imágenes de 64x64 y cada entrenamiento tarda segundos. Con fotos de 224x224 cada época puede tardar un minuto o más. La primera vez se descargan 45 MB de pesos; con Docker se reutilizan los de la semana 15.

---

## ⚠️ Errores Comunes

```python
# ❌ La misma tasa alta para todo: borra lo que la red ya sabía
torch.optim.AdamW(red.parameters(), lr=1e-2)
# ✅ Tasa baja en el cuerpo y mayor en la cabeza
torch.optim.AdamW([
    {"params": cuerpo, "lr": 1e-4},
    {"params": red.fc.parameters(), "lr": 1e-3},
])

# ❌ Descongelar después de crear el optimizador: esas capas no se actualizan
optimizador = torch.optim.AdamW([p for p in red.parameters() if p.requires_grad])
descongelar(red, 2)
# ✅ Descongela primero y crea el optimizador después

# ❌ Aumentar validación: la medida cambia en cada corrida
val = ImageFolder("val", transform=aumento)
# ✅
val = ImageFolder("val", transform=pesos.transforms())

# ❌ Decir "mejoró" sin la línea base
# ✅ Compara siempre con la sonda lineal, con las mismas semillas
```

---

## ❓ Preguntas Frecuentes

### ¿El fine-tuning siempre gana?

No. Si tus fotos se parecen a las de ImageNet y tienes pocas, la sonda lineal puede empatar o ganar. Con las hormigas y abejas de la semana 15 suele pasar eso.

### La pérdida se disparó en la primera época. ¿Qué hago?

Baja la tasa del cuerpo 10 veces, agrega calentamiento y revisa que normalizas las imágenes.

### ¿Puedo entrenar sin GPU?

Sí: descongela solo la última etapa, usa imágenes de 128x128 y pocas épocas. Todos los ejercicios corren en CPU.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 15](../week-15-transfer_learning/README.md) | [Bootcamp](../README.md) | [Week 17](../week-17-rnn_lstm_y_gru/README.md) |

---

_Week 16 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
