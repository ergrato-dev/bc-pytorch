# 🚀 Proyecto Semana 10: Entrenador Reutilizable

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Construir un entrenador que sirva para cualquier clasificador, usarlo con los datos de tu dominio y evaluar el resultado de forma honesta.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y el pipeline de la semana 09. Antes de entrenar, escribe en el README **qué error cuesta más** en tu dominio y qué métrica lo refleja.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Entrenar y evaluar (15 pts)

- [ ] `entrenar_epoca` y `evaluar` separadas, con `train()` y `eval()`
- [ ] Pérdida ponderada por tamaño de lote
- [ ] Una prueba demuestra que `evaluar` no cambia los pesos

#### R2: Ajuste con parada temprana (20 pts)

```
historial = ajustar(modelo, train, val, epocas=200, paciencia=10)
```

- [ ] Se detiene sola y restaura los pesos de la mejor época
- [ ] El historial incluye pérdida de entrenamiento, pérdida de validación y tu métrica
- [ ] Curvas con la mejor época marcada

#### R3: Reanudar (10 pts)

- [ ] Checkpoint con modelo, optimizador y época
- [ ] Una prueba muestra que 3 + 3 épocas dan los mismos pesos que 6

#### R4: Métricas (15 pts)

- [ ] Matriz de confusión, precisión, recall y F1 por clase, calculadas por ti
- [ ] Comparación con scikit-learn
- [ ] Línea base de la clase más frecuente
- [ ] Prueba medida **una sola vez**, al final

#### R5: Diagnóstico y conclusiones (10 pts)

- [ ] Pérdida inicial comparada con `ln(clases)` y prueba de memorizar un lote
- [ ] Resultado de validación con 3 semillas: media y desviación
- [ ] ¿Hay sobreajuste? ¿Qué clases se confunden y por qué?

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: ajusta el umbral o los pesos de la pérdida para reducir el error más costoso, usando validación.
- **O2 (10 pts)**: entrena con 25%, 50%, 75% y 100% de los datos y explica si conviene conseguir más.
- **O3 (10 pts)**: mueve el código a `entrenador.py` con pruebas en `assert`, impórtalo y úsalo con otro dataset, como `load_digits`.

## 🚀 Plan de Trabajo (3 horas)

1. Funciones de entrenamiento y evaluación (35 min)
2. Parada temprana y curvas (45 min)
3. Checkpoint y prueba de reanudación (30 min)
4. Métricas (40 min)
5. Diagnóstico, conclusiones y README (30 min)

## 💡 Tips

- Prueba el entrenador con datos muy fáciles antes de usar los tuyos.
- El entrenador no debe conocer tu dominio: recibe modelo y cargadores.
- Si tus lotes traen numéricas y categorías, por ahora únelas en un tensor con one-hot.
- Deja la celda de prueba para el final y no vuelvas atrás después de ejecutarla.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-10/
├── README.md         # Dominio, cómo ejecutar y conclusiones
└── entrenador.ipynb  # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 10](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 10 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
