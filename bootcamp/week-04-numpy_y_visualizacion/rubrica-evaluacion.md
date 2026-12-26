# 📊 Rúbrica de Evaluación - Semana 04

> NumPy, Broadcasting y Visualización

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Análisis Vectorizado de un Dataset |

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
| **Excelente** | 90-100% | Predice formas antes de ejecutar, explica vistas y broadcasting y detecta errores silenciosos |
| **Bueno** | 80-89% | Usa ejes, máscaras y broadcasting correctamente. Distingue `*` de `@` |
| **Suficiente** | 70-79% | Crea arrays, selecciona datos y aplica reducciones simples |
| **Insuficiente** | <70% | Confunde los ejes o resuelve todo con bucles |

### Preguntas de sustentación

1. ¿Qué forma resulta de `(5, 1) + (1, 4)`? ¿Y de `(5, 4) + (5,)`?
2. ¿Qué eje desaparece con `axis=0`?
3. ¿Cuándo un cambio en un slice modifica el original?
4. ¿Por qué estandarizar antes de medir distancias?
5. ¿Qué no puedes concluir de una correlación alta?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Arrays y Selección

- [ ] Crear una tabla y leer su forma
- [ ] Seleccionar filas y columnas
- [ ] Filtrar con máscaras
- [ ] Comprobar vista y copia

### Práctica 2: Vectorización y Ejes

- [ ] Valor por producto
- [ ] Reducir por filas y por columnas
- [ ] `argmax` para encontrar posiciones
- [ ] Promedio ponderado con `@`

### Práctica 3: Broadcasting

- [ ] Un valor por columna y uno por fila
- [ ] Estandarizar características
- [ ] Distancias entre todos los pares
- [ ] Detectar el broadcasting accidental

### Práctica 4: Visualización

- [ ] Histograma de una variable
- [ ] Dispersión y correlación
- [ ] Mapa de calor de correlaciones

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Dataset reproducible | 10 |
| R2: Resumen y filtros | 15 |
| R3: Estandarización | 15 |
| R4: Elementos más parecidos | 15 |
| R5: Figura con tres gráficos | 15 |
| O1: Puntaje ponderado con `@` | 10 |
| O2: Valores atípicos | 10 |
| O3: Comparación de tiempos | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | Resultados correctos y verificados con `assert` |
| **Vectorización** | 25% | Sin bucles sobre los datos; formas anotadas |
| **Visualización** | 20% | Gráfico adecuado, ejes con unidad y título con conclusión |
| **Documentación** | 15% | README e interpretación de resultados |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 04 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
