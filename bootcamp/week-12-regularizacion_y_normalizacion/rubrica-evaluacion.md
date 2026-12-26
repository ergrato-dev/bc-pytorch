# 📊 Rúbrica de Evaluación - Semana 12

> Regularización y Normalización

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Estudio de Regularización |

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
| **Excelente** | 90-100% | Diseña un estudio de ablación, interpreta la variación entre semillas y explica el efecto de cada técnica |
| **Bueno** | 80-89% | Aplica weight decay, Dropout y normalización en el lugar correcto y mide la brecha |
| **Suficiente** | 70-79% | Reconoce el sobreajuste y usa al menos una técnica |
| **Insuficiente** | <70% | No diferencia sobreajuste de subajuste u olvida `eval()` |

### Preguntas de sustentación

1. ¿Cómo sabes que tu modelo sobreajusta? ¿Con qué número?
2. ¿Qué hace Dropout al entrenar y qué hace al evaluar?
3. ¿Sobre qué dimensión promedia BatchNorm y sobre cuál LayerNorm?
4. ¿Por qué no se aplica weight decay a los sesgos ni a las capas de normalización?
5. ¿Qué técnica aportó más en tu proyecto y cómo lo demostraste?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Provocar y Medir el Sobreajuste

- [ ] Datos y modelo
- [ ] Medir la brecha
- [ ] Efecto de la cantidad de datos
- [ ] Parar a tiempo

### Práctica 2: Weight Decay y Dropout a Mano

- [ ] Un paso de weight decay
- [ ] Grupos de parámetros
- [ ] Escribir Dropout
- [ ] Promediar varias pasadas

### Práctica 3: Normalización por Dentro

- [ ] BatchNorm a mano
- [ ] El promedio móvil
- [ ] Predecir un solo ejemplo
- [ ] LayerNorm a mano

### Práctica 4: Aumento de Datos y Ablación

- [ ] Transformación válida
- [ ] Suavizado de etiquetas
- [ ] Función de experimento
- [ ] Tabla de ablación

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Un modelo que sobreajusta | 10 |
| R2: Modelo con opciones | 20 |
| R3: Aumento de datos | 10 |
| R4: Ablación | 20 |
| R5: Recomendación | 10 |
| O1: Datos o regularización | 10 |
| O2: Suavizado con etiquetas malas | 10 |
| O3: BatchNorm y tamaño de lote | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | Las técnicas están bien implementadas y respetan `train()` y `eval()` |
| **Diseño experimental** | 30% | Una variable a la vez, mismas semillas y decisiones con validación |
| **Análisis** | 15% | Conclusiones que consideran la variación entre semillas |
| **Documentación** | 15% | README, tabla de ablación y gráficos |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 12 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
