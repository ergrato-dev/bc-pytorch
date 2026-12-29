# 📊 Rúbrica de Evaluación - Semana 21

> Optimización de Hiperparámetros

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Búsqueda de Hiperparámetros |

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
| **Excelente** | 90-100% | Mide el ruido, justifica el espacio, confirma con semillas nuevas y sabe decir cuándo la mejora no es real |
| **Bueno** | 80-89% | Busca con Optuna, corta intentos y confirma al ganador |
| **Suficiente** | 70-79% | Define un espacio con escalas correctas y busca sin tocar la prueba |
| **Insuficiente** | <70% | Compara con una sola corrida o usa la prueba para elegir |

### Preguntas de sustentación

1. ¿Cuánto varía tu modelo solo por la semilla?
2. ¿Por qué la tasa de aprendizaje se busca en escala logarítmica?
3. ¿Qué ventaja tiene el azar sobre la rejilla?
4. ¿Por qué el mejor intento parecía mejor de lo que es?
5. ¿Qué configuraciones buenas pudo haber eliminado el corte temprano?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Ruido y Escala

- [ ] El ruido
- [ ] Escala lineal o logarítmica
- [ ] La curva de la tasa
- [ ] ¿Es una diferencia real?

### Práctica 2: Rejilla y Azar

- [ ] Una rejilla
- [ ] Al azar
- [ ] El costo de la rejilla
- [ ] La suerte del ganador

### Práctica 3: Un Estudio con Optuna

- [ ] Encontrar un mínimo
- [ ] Buscar en una red
- [ ] Mirar todos los intentos
- [ ] Cortar temprano

### Práctica 4: Confirmar al Ganador

- [ ] Buscar
- [ ] Semillas nuevas
- [ ] Elegir
- [ ] Prueba, una sola vez

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Punto de partida | 15 |
| R2: Espacio y presupuesto | 10 |
| R3: Búsqueda | 20 |
| R4: Confirmación | 15 |
| R5: Análisis | 10 |
| O1: Dos objetivos | 10 |
| O2: Azar contra TPE | 10 |
| O3: Estudio guardado | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | La búsqueda corre completa y se puede repetir con la misma semilla |
| **Validez de la comparación** | 30% | Mismas semillas para todos, prueba usada una vez y diferencias juzgadas contra el ruido |
| **Análisis** | 15% | La conclusión pesa la mejora contra el tiempo gastado |
| **Documentación** | 15% | README, tabla de intentos y gráficos con la escala correcta |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 21 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 27/12/2026
