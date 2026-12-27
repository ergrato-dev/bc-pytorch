# 📊 Rúbrica de Evaluación - Semana 19

> Transformers desde Cero

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Un Modelo de Lenguaje Pequeño |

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
| **Excelente** | 90-100% | Explica cada pieza del bloque, prueba la causalidad y separa con datos lo aprendido de lo copiado |
| **Bueno** | 80-89% | Entrena un Transformer propio que supera a los bigramas y controla la temperatura |
| **Suficiente** | 70-79% | Arma el modelo y explica qué predice cada posición |
| **Insuficiente** | <70% | El modelo mira el futuro o no puede explicar qué hace el bloque |

### Preguntas de sustentación

1. ¿Qué hace la atención y qué hace la red dentro de un bloque?
2. ¿Cómo probaste que tu modelo no mira el futuro?
3. ¿Por qué la pérdida inicial debe parecerse a `ln(V)`?
4. ¿Qué significa la perplejidad que obtuviste?
5. ¿Qué parte de lo que genera es copia? ¿Cómo lo mediste?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Un Tokenizador de Pares

- [ ] Caracteres
- [ ] Unir un par
- [ ] Aprender las uniones
- [ ] Una palabra nueva

### Práctica 2: El Bloque

- [ ] Atención causal
- [ ] La red por posición
- [ ] El bloque completo
- [ ] ¿Para qué sirven los atajos?

### Práctica 3: Entrenar el Modelo

- [ ] Lotes corridos
- [ ] El modelo
- [ ] Línea base
- [ ] Entrenar

### Práctica 4: Generar y Medir

- [ ] Temperatura
- [ ] Top-k
- [ ] El ciclo
- [ ] Válidos, nuevos y distintos

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Corpus y tokenizador | 15 |
| R2: Transformer propio | 25 |
| R3: Entrenamiento | 10 |
| R4: Generación | 10 |
| R5: Análisis | 10 |
| O1: Subpalabras | 10 |
| O2: Número de bloques | 10 |
| O3: Mapa de atención | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El modelo es causal, entrena de forma estable y supera a los bigramas |
| **Evaluación de lo generado** | 30% | Reglas verificables, copia medida y las mismas condiciones para cada temperatura |
| **Análisis** | 15% | Lo aprendido y lo no aprendido tienen evidencia |
| **Documentación** | 15% | README, curvas, tabla de resultados y muestras sin seleccionar a mano |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 19 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
