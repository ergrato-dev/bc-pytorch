# 📊 Rúbrica de Evaluación - Semana 09

> Datasets y DataLoaders

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Pipeline de Datos del Dominio |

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
| **Excelente** | 90-100% | Diseña un pipeline sin fugas y justifica cada transformación, la división y el tamaño de lote |
| **Bueno** | 80-89% | Escribe un `Dataset` para una tabla mixta y usa estadísticas de entrenamiento |
| **Suficiente** | 70-79% | Usa `TensorDataset` y `DataLoader` para recorrer lotes |
| **Insuficiente** | <70% | No distingue `Dataset` de `DataLoader` o usa la prueba para entrenar |

### Preguntas de sustentación

1. ¿Qué dos métodos necesita un `Dataset` y qué devuelve cada uno?
2. Con 1 000 ejemplos y lotes de 32, ¿cuántos lotes hay por época y de qué tamaño es el último?
3. Da un ejemplo de fuga de datos en tu dominio.
4. ¿Por qué se mezcla entrenamiento y no prueba?
5. ¿Qué haces con una categoría que no apareció en entrenamiento?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Tu Primer Dataset

- [ ] Longitud y acceso
- [ ] `TensorDataset`
- [ ] Validar al construir
- [ ] Dataset con transformación

### Práctica 2: Lotes con DataLoader

- [ ] Contar lotes
- [ ] `shuffle` en cada época
- [ ] Orden repetible
- [ ] Entrenar por lotes

### Práctica 3: De un CSV a Tensores sin Fugas

- [ ] Crear y limpiar la tabla
- [ ] División estratificada
- [ ] Calcular con entrenamiento
- [ ] Dataset de la tabla

### Práctica 4: Archivos, Relleno y Workers

- [ ] Crear una carpeta de imágenes
- [ ] Abrir al pedir
- [ ] `collate_fn` con relleno
- [ ] Workers

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Datos y diccionario | 10 |
| R2: División sin fugas | 15 |
| R3: Ajuste solo con entrenamiento | 15 |
| R4: Dataset propio | 20 |
| R5: DataLoaders | 10 |
| O1: Efecto de una fuga | 10 |
| O2: Tamaño de lote | 10 |
| O3: Pipeline como módulo | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El pipeline va del CSV a lotes que un modelo puede usar |
| **Datos sin fugas** | 30% | División antes de calcular estadísticas, vocabularios y valores de relleno |
| **Análisis** | 15% | Decisiones de limpieza y división explicadas |
| **Documentación** | 15% | README, diccionario de columnas y conclusiones |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 09 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
