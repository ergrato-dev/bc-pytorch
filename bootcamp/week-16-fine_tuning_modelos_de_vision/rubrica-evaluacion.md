# 📊 Rúbrica de Evaluación - Semana 16

> Fine-tuning de Modelos de Visión

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Fine-tuning para tu Dominio |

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
| **Excelente** | 90-100% | Justifica cuánto descongelar con evidencia, controla el olvido y entrega un modelo calibrado |
| **Bueno** | 80-89% | Ajusta por etapas con tasas distintas y compara con la sonda lineal |
| **Suficiente** | 70-79% | Descongela capas y entrena con una tasa baja |
| **Insuficiente** | <70% | Destruye los pesos con una tasa alta o no compara con una línea base |

### Preguntas de sustentación

1. ¿Por qué las primeras capas reciben una tasa menor?
2. ¿Qué pasa si descongelas después de crear el optimizador?
3. ¿Para qué sirve el calentamiento? Muéstralo en tu curva de pérdida.
4. ¿Qué significa que tu modelo tenga un ECE de 0.1?
5. ¿Tu fine-tuning superó a la sonda? ¿Cómo sabes que no fue suerte?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Descongelar Etapas

- [ ] Descongelar desde atrás
- [ ] Sonda contra última etapa
- [ ] Qué cambió de verdad
- [ ] Dos fases

### Práctica 2: Tasas y Programa

- [ ] Un grupo por etapa
- [ ] Calentamiento y coseno
- [ ] Entrenar con el programa
- [ ] Demasiado rápido

### Práctica 3: Aumento y Mezcla

- [ ] Dos transformaciones
- [ ] Mixup a mano
- [ ] La pérdida con etiquetas mezcladas
- [ ] Recortar el gradiente

### Práctica 4: Calibrar y Entregar

- [ ] Error de calibración
- [ ] Un modelo demasiado seguro
- [ ] Ajustar la temperatura
- [ ] Paquete completo

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Línea base | 10 |
| R2: Ajuste por etapas | 25 |
| R3: Aumento | 10 |
| R4: Evaluación | 15 |
| R5: Paquete | 10 |
| O1: Mixup o CutMix | 10 |
| O2: Otra arquitectura | 10 |
| O3: Umbral de rechazo | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El ajuste es estable y el paquete se carga y predice igual |
| **Diseño experimental** | 30% | Línea base justa, mismas semillas y decisiones con validación |
| **Análisis** | 15% | Conclusión honesta, también si la sonda gana |
| **Documentación** | 15% | README con instrucciones de carga, tabla y curvas |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 16 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
