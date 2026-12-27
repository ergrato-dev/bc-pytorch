# 📊 Rúbrica de Evaluación - Semana 14

> CNNs Avanzadas y Arquitecturas Modernas

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Comparador de Arquitecturas |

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
| **Excelente** | 90-100% | Explica la degradación y el papel del atajo, y justifica una elección con calidad, costo y variación |
| **Bueno** | 80-89% | Implementa bloques residuales y separables, y mide su costo correctamente |
| **Suficiente** | 70-79% | Implementa un bloque residual y cuenta parámetros |
| **Insuficiente** | <70% | No logra sumar el atajo o compara redes en condiciones distintas |

### Preguntas de sustentación

1. ¿Por qué una red más profunda puede tener más error de entrenamiento?
2. ¿Qué pasa con el gradiente en `F(x) + x`?
3. ¿Cuándo necesita el atajo una convolución de 1x1?
4. ¿Cuántos parámetros ahorra una convolución separable y qué se pierde?
5. ¿Por qué tu red con menos operaciones es, o no es, la más rápida?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Contar el Costo

- [ ] Dos de 3x3 o una de 5x5
- [ ] Operaciones a mano
- [ ] Contar con hooks
- [ ] Efecto de la resolución

### Práctica 2: El Bloque Residual

- [ ] Un atajo simple
- [ ] Cuando cambian las formas
- [ ] Armar una ResNet
- [ ] Medir el gradiente

### Práctica 3: Convoluciones Separables

- [ ] Un kernel por canal
- [ ] Separable completa
- [ ] Residual invertido
- [ ] Atención a los canales

### Práctica 4: Comparar Redes

- [ ] Tres redes
- [ ] Medir latencia
- [ ] Entrenar en igualdad
- [ ] Tabla y decisión

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Bloque residual | 20 |
| R2: Tres arquitecturas | 15 |
| R3: Medición de costo | 15 |
| R4: Comparación | 10 |
| R5: Recomendación | 10 |
| O1: Degradación | 10 |
| O2: Atención a los canales | 10 |
| O3: Red de torchvision | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | Los bloques conservan o cambian las formas como se espera y las redes entrenan |
| **Medición** | 30% | Mismas condiciones, latencia bien medida y varias semillas |
| **Análisis** | 15% | La recomendación responde a un límite concreto |
| **Documentación** | 15% | README, tabla de costo y gráfico |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 14 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
