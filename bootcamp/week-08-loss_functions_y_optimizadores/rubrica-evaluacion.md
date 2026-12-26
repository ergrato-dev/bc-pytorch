# 📊 Rúbrica de Evaluación - Semana 08

> Loss Functions y Optimizadores

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Comparador de Optimizadores |

**Mínimo para aprobar**: 70% en cada evidencia.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 1. 🧠 Conocimiento (30%)

| Nivel | Rango | Criterios |
|---|:---:|---|
| **Excelente** | 90-100% | Elige pérdida, optimizador y tasa con argumentos, y explica la regla de actualización de cada optimizador |
| **Bueno** | 80-89% | Usa las pérdidas con formas y tipos correctos, y compara optimizadores con la misma inicialización |
| **Suficiente** | 70-79% | Entrena con `torch.optim` y distingue regresión de clasificación |
| **Insuficiente** | <70% | No sabe qué recibe la pérdida o confunde `backward` con `step` |

### Preguntas de sustentación

1. ¿Por qué `CrossEntropyLoss` recibe logits y no probabilidades?
2. ¿Qué pérdida eliges si tus datos tienen valores atípicos? ¿Por qué?
3. ¿Qué hacen, en orden, `zero_grad`, `backward` y `step`?
4. ¿Qué agrega el momentum a SGD?
5. ¿Cómo sabes que la tasa de aprendizaje es demasiado alta?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Pérdidas de Regresión

- [ ] MSE a mano
- [ ] Efecto de un valor atípico
- [ ] Pérdida por ejemplo
- [ ] La trampa de las formas

### Práctica 2: Pérdidas de Clasificación

- [ ] Entropía cruzada a mano
- [ ] Softmax dos veces
- [ ] Pérdida de adivinar
- [ ] Clasificación binaria

### Práctica 3: Optimizadores por Dentro

- [ ] SGD es tu ciclo a mano
- [ ] Olvidar `zero_grad`
- [ ] Momentum a mano
- [ ] Escalas distintas

### Práctica 4: Tasa de Aprendizaje y Schedulers

- [ ] Barrido de tasas
- [ ] Escalones con `StepLR`
- [ ] Calentamiento y coseno
- [ ] Recorte de gradiente

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Dos objetivos bien preparados | 10 |
| R2: Entrenamiento con torch.optim | 15 |
| R3: Pérdidas de regresión | 15 |
| R4: Comparación de optimizadores | 20 |
| R5: Recomendación | 10 |
| O1: Scheduler | 10 |
| O2: Clases desbalanceadas | 10 |
| O3: Optimizador propio | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El entrenamiento corre y las pérdidas reciben formas y tipos correctos |
| **Comparación justa** | 30% | Misma inicialización, mismos datos y tasa buscada para cada optimizador |
| **Análisis** | 15% | Las conclusiones salen de los números |
| **Documentación** | 15% | README, tablas, gráficos con ejes y conclusiones |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 08 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
