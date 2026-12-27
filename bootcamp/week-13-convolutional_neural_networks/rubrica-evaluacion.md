# 📊 Rúbrica de Evaluación - Semana 13

> Convolutional Neural Networks (CNNs)

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Clasificador de Imágenes |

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
| **Excelente** | 90-100% | Diseña una CNN según el tamaño del objeto, justifica cada capa y explica sus errores con ejemplos |
| **Bueno** | 80-89% | Calcula tamaños y campo receptivo, y entrena una CNN que supera a la red lineal |
| **Suficiente** | 70-79% | Construye una CNN que entrena y explica qué hace un kernel |
| **Insuficiente** | <70% | Confunde canales con dimensiones espaciales o no logra conectar las capas |

### Preguntas de sustentación

1. ¿Cuántos parámetros tiene tu primera convolución? Calcúlalo a mano.
2. ¿Qué tamaño tiene la salida de tu segundo bloque y por qué?
3. ¿Cuánto ve tu red de la imagen original? ¿Alcanza para tu objeto?
4. ¿Por qué tu CNN necesita menos parámetros que la red lineal?
5. Muestra una imagen mal clasificada. ¿Por qué crees que falló?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Imágenes y Lotes

- [ ] De NumPy a PyTorch
- [ ] El daño de reshape
- [ ] Normalizar por canal
- [ ] Leer una carpeta

### Práctica 2: La Convolución a Mano

- [ ] Una sola posición
- [ ] Recorrer la imagen
- [ ] Varios canales y filtros
- [ ] Aprender un kernel

### Práctica 3: Tamaños y Campo Receptivo

- [ ] La fórmula del tamaño
- [ ] Max pooling a mano
- [ ] Medir el campo receptivo
- [ ] Aplanar o promediar

### Práctica 4: CNN contra Red Lineal

- [ ] Dígitos que se mueven
- [ ] Los dos modelos
- [ ] Memorizar un lote
- [ ] Comparar

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Conjunto de imágenes | 15 |
| R2: CNN propia | 20 |
| R3: Entrenamiento | 15 |
| R4: Comparación con una red lineal | 10 |
| R5: Análisis de errores | 10 |
| O1: Mapas de características | 10 |
| O2: Desplazamiento | 10 |
| O3: Resolución | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | La CNN funciona con distintos tamaños y entrena de forma estable |
| **Datos** | 30% | Particiones sin fugas, clases claras y origen documentado |
| **Análisis** | 15% | Los errores se agrupan y llevan a una propuesta concreta |
| **Documentación** | 15% | README, tabla de formas, curvas y cuadrículas |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 13 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
