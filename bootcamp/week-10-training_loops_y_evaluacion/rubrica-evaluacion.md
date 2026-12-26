# 📊 Rúbrica de Evaluación - Semana 10

> Training Loops y Evaluación

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Entrenador Reutilizable |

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
| **Excelente** | 90-100% | Construye un entrenador reanudable, elige métricas según el costo del error y diagnostica fallos con método |
| **Bueno** | 80-89% | Entrena con validación y parada temprana, e interpreta la matriz de confusión |
| **Suficiente** | 70-79% | Separa entrenamiento de evaluación y calcula la exactitud |
| **Insuficiente** | <70% | Mide con los datos de entrenamiento o no reconoce el sobreajuste |

### Preguntas de sustentación

1. ¿Qué forma tienen las curvas cuando hay sobreajuste?
2. Un modelo acierta el 95%. ¿Cuándo es un mal resultado?
3. ¿Qué diferencia hay entre precisión y recall? Da un caso en que importe más cada una.
4. ¿Qué hay que guardar para reanudar un entrenamiento y por qué no bastan los pesos?
5. El modelo no aprende. ¿Qué revisas primero?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Entrenar y Evaluar por Separado

- [ ] Función de entrenamiento
- [ ] Función de evaluación
- [ ] Historial
- [ ] Seguridad equivocada

### Práctica 2: Métricas a Mano

- [ ] Línea base
- [ ] Matriz de confusión
- [ ] Precisión, recall y F1
- [ ] Mover el umbral

### Práctica 3: Parar y Reanudar

- [ ] Referencia o copia
- [ ] Parada temprana
- [ ] Guardar y reanudar
- [ ] Qué guarda el optimizador

### Práctica 4: Encontrar el Error

- [ ] Memorizar un lote
- [ ] Softmax de más
- [ ] Una capa sin gradiente
- [ ] ¿Mejora real o azar?

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Entrenar y evaluar | 15 |
| R2: Ajuste con parada temprana | 20 |
| R3: Reanudar | 10 |
| R4: Métricas | 15 |
| R5: Diagnóstico y conclusiones | 10 |
| O1: Umbral o pesos por clase | 10 |
| O2: Curva de aprendizaje | 10 |
| O3: Entrenador como módulo | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El entrenador corre, se detiene, guarda y reanuda |
| **Evaluación correcta** | 30% | Decisiones con validación, prueba usada una vez, métricas por clase |
| **Análisis** | 15% | Lectura de curvas y errores con conclusiones |
| **Documentación** | 15% | README, tablas, gráficos y conclusiones |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 10 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
