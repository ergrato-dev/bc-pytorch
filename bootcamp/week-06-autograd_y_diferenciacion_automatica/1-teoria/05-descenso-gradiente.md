# Descenso de Gradiente

> Entrenar un modelo paso a paso.

---

## Las cuatro piezas

1. **Modelo**: predice con parámetros. `prediccion = X @ w + b`.
2. **Pérdida**: mide el error en un número. Para regresión, el **error cuadrático medio** (MSE).
3. **Gradientes**: `perdida.backward()`.
4. **Actualización**: un paso contra el gradiente.

```python
import torch

torch.manual_seed(42)
X = torch.randn(100, 2)
y = X @ torch.tensor([3.0, -2.0]) + 5 + 0.1 * torch.randn(100)

w = torch.zeros(2, requires_grad=True)
b = torch.zeros(1, requires_grad=True)
tasa = 0.1

for paso in range(100):
    prediccion = X @ w + b                       # 1. predecir
    perdida = ((prediccion - y) ** 2).mean()     # 2. medir
    perdida.backward()                           # 3. derivar
    with torch.no_grad():                        # 4. actualizar
        w -= tasa * w.grad
        b -= tasa * b.grad
    w.grad = None                                # 5. limpiar
    b.grad = None

w, b     # cerca de [3, -2] y 5
```

![Ciclo de entrenamiento](../0-assets/05-ciclo-entrenamiento.svg)

Este ciclo es el mismo para una red con millones de parámetros. Solo cambian el modelo, la pérdida y la regla de actualización.

## La tasa de aprendizaje

| Tasa | Qué se ve en la curva de pérdida |
|---|---|
| Muy baja | Baja, pero muy lento |
| Adecuada | Baja rápido y se estabiliza |
| Muy alta | Oscila o crece hasta `inf` y `nan` |

No hay un valor universal. Prueba varios órdenes de magnitud: 1, 0.1, 0.01, 0.001.

## Por qué estandarizar

Si una característica va de 0 a 1 y otra de 0 a 1000, sus gradientes tienen escalas muy distintas: la tasa que sirve para una hace divergir la otra. Con características estandarizadas, una sola tasa funciona para todas.

## Cómo saber si aprendió

- La pérdida de entrenamiento baja y se estabiliza.
- La pérdida en datos de **prueba** es parecida.
- Supera una línea base: predecir siempre el promedio.

Para regresión lineal, además, existe una solución exacta con `torch.linalg.lstsq`. Si tu ciclo está bien, llega casi a los mismos valores.

## Mínimos

La regresión lineal con MSE tiene forma de tazón: un solo mínimo. Las redes neuronales tienen superficies irregulares, sin garantía de llegar al mejor punto, pero en la práctica el método encuentra buenas soluciones.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir el ciclo de cinco pasos de memoria
- [ ] Diagnosticar la tasa a partir de la curva
- [ ] Explicar por qué se estandariza
- [ ] Verificar el resultado contra una línea base

---

[➡️ Siguiente: Notebook interactivo](notebooks/06_autograd.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-06](../README.md)
