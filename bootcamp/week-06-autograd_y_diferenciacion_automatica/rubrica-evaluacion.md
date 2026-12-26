# 📊 Rúbrica de Evaluación - Semana 06

> Autograd y Diferenciación Automática

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Regresión Lineal desde Cero |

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
| **Excelente** | 90-100% | Retropropaga a mano un grafo pequeño, interpreta los gradientes y diagnostica problemas de entrenamiento |
| **Bueno** | 80-89% | Usa `backward`, `no_grad` y la limpieza de gradientes correctamente, y explica por qué |
| **Suficiente** | 70-79% | Calcula gradientes con autograd y sigue el ciclo de entrenamiento |
| **Insuficiente** | <70% | No puede decir qué representa `.grad` |

### Preguntas de sustentación

1. Si `w.grad` es -18, ¿conviene subir o bajar `w`? ¿Por qué?
2. ¿Qué pasa si no limpias los gradientes?
3. ¿Por qué la actualización va dentro de `no_grad`?
4. ¿Por qué `backward()` se llama sobre un escalar?
5. La pérdida es `nan` en el paso 20. ¿Qué revisas primero?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Primeros Gradientes

- [ ] Derivada de una función simple
- [ ] Comprobación con diferencias finitas
- [ ] Gradiente con dos parámetros
- [ ] Gradiente de un vector

### Práctica 2: Grafo y Regla de la Cadena

- [ ] Retropropagar a mano
- [ ] Conservar gradientes intermedios
- [ ] Sumar caminos
- [ ] Observar y evitar la acumulación

### Práctica 3: Controlar los Gradientes

- [ ] Provocar y corregir el error de actualización
- [ ] Evaluar sin construir grafo
- [ ] Graficar y guardar valores
- [ ] Congelar un parámetro

### Práctica 4: Descenso de Gradiente

- [ ] Generar datos con una relación conocida
- [ ] Escribir el ciclo de cinco pasos
- [ ] Comparar tasas de aprendizaje
- [ ] Contrastar con la solución exacta

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Problema y datos | 10 |
| R2: Modelo y pérdida | 15 |
| R3: Ciclo de entrenamiento | 20 |
| R4: Gradiente comprobado | 10 |
| R5: Evaluación e interpretación | 15 |
| O1: Comparación de tasas | 10 |
| O2: Minilotes | 10 |
| O3: Término no lineal | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El modelo aprende y los gradientes están comprobados |
| **Comprensión** | 30% | Explica cada paso del ciclo y cada coeficiente |
| **Código limpio** | 15% | Funciones con type hints y docstrings |
| **Documentación** | 15% | Curvas rotuladas, README y conclusiones |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 06 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
