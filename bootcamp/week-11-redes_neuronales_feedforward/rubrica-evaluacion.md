# 📊 Rúbrica de Evaluación - Semana 11

> Redes Neuronales Feedforward

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Clasificador Tabular del Dominio |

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
| **Excelente** | 90-100% | Justifica la arquitectura con experimentos, explica el desvanecimiento del gradiente y analiza errores con hipótesis |
| **Bueno** | 80-89% | Combina embeddings y números, compara arquitecturas y usa una línea base |
| **Suficiente** | 70-79% | Entrena un MLP con la salida correcta para la tarea |
| **Insuficiente** | <70% | No sabe elegir la capa de salida o no puede explicar las formas |

### Preguntas de sustentación

1. ¿Qué capa de salida y qué pérdida usas para 5 clases? ¿Y para predecir un precio?
2. ¿Por qué una red profunda con sigmoides aprende muy lento?
3. ¿Qué ventaja tiene un embedding frente a one-hot?
4. Si barajas los píxeles de todas las imágenes con el mismo orden, ¿empeora un MLP? ¿Por qué?
5. ¿Contra qué comparaste tu red y qué concluyes?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Construir y Comparar Arquitecturas

- [ ] Fábrica de modelos
- [ ] Mismos parámetros, distinta forma
- [ ] Salida y pérdida por tarea
- [ ] ReLU al final

### Práctica 2: Seguir el Gradiente

- [ ] Norma por capa
- [ ] Inicialización He
- [ ] Bloque residual
- [ ] Neuronas muertas

### Práctica 3: Embeddings para una Tabla

- [ ] Una tabla que se aprende
- [ ] Solo aprende lo que aparece
- [ ] Modelo tabular
- [ ] El valor de la categoría

### Práctica 4: Dígitos y Análisis de Errores

- [ ] Preparar imágenes
- [ ] MLP y línea base
- [ ] Errores más seguros
- [ ] Desempeño por grupo

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Líneas base | 10 |
| R2: Modelo con embeddings | 20 |
| R3: Comparación de arquitecturas | 20 |
| R4: Análisis de errores | 10 |
| R5: Modelo final | 10 |
| O1: Red residual | 10 |
| O2: Ver los embeddings | 10 |
| O3: Contra los árboles | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El modelo combina números y categorías, entrena, se guarda y predice |
| **Diseño experimental** | 30% | Líneas base, arquitecturas comparadas con validación y varias semillas |
| **Análisis** | 15% | Errores revisados uno por uno, con hipótesis |
| **Documentación** | 15% | README, tablas y conclusiones |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 11 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
