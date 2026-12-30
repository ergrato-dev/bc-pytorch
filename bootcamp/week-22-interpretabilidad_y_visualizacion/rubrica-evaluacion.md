# 📊 Rúbrica de Evaluación - Semana 22

> Interpretabilidad y Visualización

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Auditoría de un Modelo |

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
| **Excelente** | 90-100% | Elige el método según la pregunta, comprueba la explicación y dice qué no permite concluir |
| **Bueno** | 80-89% | Aplica dos métodos y los compara con el azar |
| **Suficiente** | 70-79% | Calcula una explicación correcta y sabe leerla |
| **Insuficiente** | <70% | Presenta mapas o pesos sin comprobarlos |

### Preguntas de sustentación

1. ¿Qué pregunta responde tu explicación, y cuál no?
2. ¿Por qué una columna importante puede salir con importancia baja?
3. ¿Qué referencia usaste y qué pasa si la cambias?
4. ¿Cómo sabes que tu explicación es mejor que el azar?
5. ¿Qué experimento demostraría que tu modelo usa un atajo?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Barajar Columnas

- [ ] El punto de partida
- [ ] Barajar una columna
- [ ] Todas, con repetición
- [ ] Columnas gemelas

### Práctica 2: Gradientes Integrados

- [ ] El gradiente de una predicción
- [ ] Donde el gradiente falla
- [ ] Integrar en el camino
- [ ] Captum y la referencia

### Práctica 3: Grad-CAM y el Atajo

- [ ] Demasiado bueno
- [ ] Un gancho para mirar adentro
- [ ] Grad-CAM
- [ ] Corregir los datos

### Práctica 4: Comprobar una Explicación

- [ ] Ocultar una palabra
- [ ] Todas las palabras
- [ ] Contra el azar
- [ ] Contra una red sin entrenar

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Modelo e hipótesis | 10 |
| R2: Dos explicaciones | 20 |
| R3: Comprobación | 20 |
| R4: Búsqueda de un atajo | 10 |
| R5: Informe | 10 |
| O1: Atajo plantado | 10 |
| O2: Contraste con captum | 10 |
| O3: Corregir y volver a medir | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El notebook corre completo y las explicaciones se repiten con la misma semilla |
| **Validez de la comprobación** | 30% | Muchos ejemplos, comparación con el azar y con una red sin entrenar |
| **Análisis** | 15% | Las conclusiones no van más allá de lo medido |
| **Documentación** | 15% | README, informe claro para alguien que no programa y gráficos con ejes |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 22 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 30/12/2026
