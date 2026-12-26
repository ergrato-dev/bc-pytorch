# 🚀 Proyecto Semana 08: Comparador de Optimizadores

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Entrenar tu red de la semana 07 con pérdidas y optimizadores de PyTorch, y decidir con evidencia cuál conviene para tu dominio en regresión y en clasificación.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y los datos no lineales de la semana 07. Necesitas dos objetivos sobre las mismas entradas: la **cantidad** que ya predecías y una **clase** con al menos 3 valores, por ejemplo ganancia baja, media y alta. Explica en el README de dónde salen los cortes.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Dos objetivos bien preparados (10 pts)

- [ ] Regresión: objetivo `float32` con forma `(n, 1)`
- [ ] Clasificación: objetivo `int64` con forma `(n,)` y clases desde 0
- [ ] Separación 80/20 con semilla; estadísticas y cortes calculados con entrenamiento
- [ ] Cantidad de ejemplos por clase

#### R2: Entrenamiento con torch.optim (15 pts)

`entrenar(modelo, criterio, optimizador, X, y, pasos)` retorna el historial de pérdida y sirve para ambas tareas sin cambios.

- [ ] Orden correcto de `zero_grad`, `backward` y `step`
- [ ] El modelo de clasificación entrega logits, sin softmax
- [ ] La pérdida inicial de clasificación se compara con `ln(clases)`

#### R3: Pérdidas de regresión (15 pts)

- [ ] Agrega valores atípicos al 5% de los objetivos de **entrenamiento**
- [ ] Entrena con MSE, L1 y Huber
- [ ] Tabla con el error absoluto medio en prueba, en unidades originales
- [ ] Conclusión: ¿cuál elegirías para tus datos?

#### R4: Comparación de optimizadores (20 pts)

En la tarea de clasificación, con SGD, SGD con momentum y AdamW:

- [ ] Al menos 3 tasas para cada uno, en escala logarítmica
- [ ] Misma inicialización y misma cantidad de pasos en todos
- [ ] Tabla con pérdida de prueba y exactitud de la mejor tasa de cada uno
- [ ] Curvas de pérdida de los tres mejores en un gráfico con escala logarítmica

#### R5: Recomendación (10 pts)

- [ ] Pérdida, optimizador y tasa elegidos, con el número que lo justifica
- [ ] Un caso en que tu recomendación podría fallar

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: agrega un scheduler a tu mejor configuración y compara la pérdida final con y sin él. Grafica la tasa.
- **O2 (10 pts)**: reduce una clase al 5% y compara la exactitud **por clase** con y sin `weight`.
- **O3 (10 pts)**: escribe `SGDMomentum` heredando de `torch.optim.Optimizer` y prueba que da los mismos pesos que el de PyTorch.

## 🚀 Plan de Trabajo (3 horas)

1. Objetivos y separación (25 min)
2. Función de entrenamiento (30 min)
3. Pérdidas con valores atípicos (40 min)
4. Barrido de optimizadores (50 min)
5. Recomendación y README (35 min)

## 💡 Tips

- Una función `crear_modelo()` que fija la semilla garantiza la misma inicialización.
- Si una tasa da `nan`, anótalo en la tabla: también es un resultado.
- Los valores atípicos van solo en entrenamiento. La prueba debe reflejar los datos reales.
- Diferencias muy pequeñas entre optimizadores pueden ser azar. Repite con otra semilla antes de concluir.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-08/
├── README.md                       # Dominio, cómo ejecutar y conclusiones
└── comparador_optimizadores.ipynb  # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 08](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 08 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
