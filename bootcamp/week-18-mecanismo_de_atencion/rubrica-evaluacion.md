# 📊 Rúbrica de Evaluación - Semana 18

> Mecanismo de Atención

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Clasificador de Textos con Atención |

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
| **Excelente** | 90-100% | Explica cada paso de la fórmula, justifica las máscaras y comprueba con cambios en la entrada qué usa el modelo |
| **Bueno** | 80-89% | Programa la atención con máscara y la compara con líneas base |
| **Suficiente** | 70-79% | Usa una capa de atención y explica consulta, clave y valor |
| **Insuficiente** | <70% | No distingue los pesos del resultado o aplica la máscara al revés |

### Preguntas de sustentación

1. ¿Qué son la consulta, la clave y el valor en tu modelo?
2. ¿Por qué se divide por la raíz de la dimensión?
3. ¿Cómo comprobaste que el relleno no influye?
4. ¿Qué pierde la atención si no le das la posición?
5. ¿Tu modelo supera a TF-IDF? Si no, ¿por qué crees que pasa?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Búsqueda Suave

- [ ] Una consulta
- [ ] Muchas consultas
- [ ] El efecto de la raíz
- [ ] Aprender qué buscar

### Práctica 2: Máscaras

- [ ] Antes de softmax
- [ ] Relleno
- [ ] No mirar el futuro
- [ ] Dos convenciones

### Práctica 3: Varias Cabezas y Posición

- [ ] Separar y juntar
- [ ] El módulo
- [ ] Sin orden
- [ ] Sumar la posición

### Práctica 4: Clasificar Comentarios

- [ ] Datos y vocabulario
- [ ] Líneas base
- [ ] GRU con atención
- [ ] Leer el mapa

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Corpus | 15 |
| R2: Preparación | 10 |
| R3: Modelo con atención | 20 |
| R4: Comparación | 15 |
| R5: Análisis | 10 |
| O1: Cabezas a mano | 10 |
| O2: Con y sin posición | 10 |
| O3: Cantidad de datos | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | La máscara es correcta y el modelo entrena de forma estable |
| **Calidad del corpus** | 30% | Origen claro, clases bien definidas, sin duplicados entre partes ni datos personales |
| **Análisis** | 15% | La hipótesis sobre los pesos se comprueba con un experimento |
| **Documentación** | 15% | README, tabla de comparación y mapas de pesos legibles |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 18 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
