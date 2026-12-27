# 📊 Rúbrica de Evaluación - Semana 17

> Secuencias con RNN, LSTM y GRU

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Pronóstico de Series |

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
| **Excelente** | 90-100% | Explica el gradiente en el tiempo y el papel de las compuertas, y juzga si la red justifica su costo |
| **Bueno** | 80-89% | Prepara ventanas sin fugas y compara GRU o LSTM con líneas base |
| **Suficiente** | 70-79% | Entrena una red recurrente y explica qué es el estado oculto |
| **Insuficiente** | <70% | Divide la serie al azar o no distingue pasos de ejemplos |

### Preguntas de sustentación

1. ¿Qué guarda el estado oculto y qué tamaño tiene en tu modelo?
2. ¿Por qué no se puede dividir una serie al azar?
3. ¿Qué le pasa al gradiente en 100 pasos de una RNN?
4. ¿Qué hace la compuerta de olvido? ¿Qué pasa si empieza en 0.5?
5. ¿Tu red supera a la regresión lineal? ¿Por cuánto y con qué desviación?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Ventanas Temporales

- [ ] La serie
- [ ] Escalar sin mirar adelante
- [ ] Ventanas y división
- [ ] Tres líneas base

### Práctica 2: La Celda a Mano

- [ ] Un paso
- [ ] Toda la secuencia
- [ ] El orden importa
- [ ] La señal que se pierde

### Práctica 3: LSTM, GRU y Memoria

- [ ] Una celda LSTM
- [ ] Contar parámetros
- [ ] Leer por tramos
- [ ] Recordar 100 pasos

### Práctica 4: Longitud Variable

- [ ] Rellenar
- [ ] Empaquetar
- [ ] Media con máscara
- [ ] Clasificar

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Serie | 10 |
| R2: Ventanas sin fugas | 20 |
| R3: Modelo recurrente | 15 |
| R4: Comparación | 15 |
| R5: Análisis | 10 |
| O1: Varios pasos | 10 |
| O2: Intervalo | 10 |
| O3: Memoria larga | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | Las ventanas son correctas y el modelo entrena de forma estable |
| **Validez temporal** | 30% | Sin fugas del futuro, variables disponibles al predecir y líneas base justas |
| **Análisis** | 15% | Los errores grandes tienen explicación y la decisión considera el costo |
| **Documentación** | 15% | README, tabla de comparación y gráficos en la unidad original |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 17 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
