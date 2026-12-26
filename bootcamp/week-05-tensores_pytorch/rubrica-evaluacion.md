# 📊 Rúbrica de Evaluación - Semana 05

> Introducción a PyTorch y Tensores

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Clasificador por Vecinos con Tensores |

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
| **Excelente** | 90-100% | Predice forma, tipo y dispositivo de cualquier operación y explica cuándo se comparte memoria |
| **Bueno** | 80-89% | Usa `dim`, `permute`, `@` y broadcasting sin errores. Resuelve errores de tipo |
| **Suficiente** | 70-79% | Crea tensores, los indexa y aplica reducciones simples |
| **Insuficiente** | <70% | No distingue forma, tipo y dispositivo |

### Preguntas de sustentación

1. ¿Qué diferencia hay entre `x.reshape(3, 2)` y `x.permute(1, 0)` si `x` es `(2, 3)`?
2. ¿Por qué falla `float32 @ float64` y cómo se corrige?
3. ¿Qué forma tienen `torch.stack` y `torch.cat` de tres tensores `(2, 5)`?
4. ¿Qué conversión de NumPy comparte memoria?
5. ¿Por qué la media se calcula solo con entrenamiento?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Crear Tensores

- [ ] Tensores desde datos, con tipos de datos y etiquetas
- [ ] Azar reproducible con un generador
- [ ] Resolver un error de tipos
- [ ] Código independiente del dispositivo

### Práctica 2: Cambios de Forma

- [ ] Aplanar un lote de imágenes
- [ ] Mover ejes con `permute`
- [ ] Agregar y quitar ejes de tamaño 1
- [ ] Formar un lote con `stack`

### Práctica 3: Operaciones y Producto Matricial

- [ ] Estandarizar con `dim`
- [ ] Calcular puntajes con `@`
- [ ] Obtener clases y exactitud
- [ ] Aplicar softmax a mano

### Práctica 4: NumPy, Distancias y Vecinos

- [ ] Convertir sin compartir memoria por accidente
- [ ] Separar entrenamiento y prueba
- [ ] Matriz de distancias
- [ ] Vecinos con `topk`

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Datos como tensores | 10 |
| R2: Separación y estandarización | 15 |
| R3: Matriz de distancias | 15 |
| R4: Predicción por voto | 20 |
| R5: Evaluación | 10 |
| O1: Elegir `k` con validación | 10 |
| O2: Matriz de confusión | 10 |
| O3: CPU y GPU, o tiempos por tamaño | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | Resultados correctos y verificados con `assert` |
| **Uso de tensores** | 30% | Sin bucles sobre ejemplos; formas, tipos y dispositivo controlados |
| **Análisis** | 15% | Interpreta la exactitud y los errores |
| **Documentación** | 15% | README, docstrings y conclusiones |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 05 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
