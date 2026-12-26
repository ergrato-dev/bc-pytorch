# Pérdidas para Regresión

> MSE, L1 y Huber: qué error castiga cada una.

---

## Qué es una pérdida

Una función que resume en **un número** qué tan lejos están las predicciones de los valores reales. Debe bajar cuando el modelo mejora y ser derivable, porque el entrenamiento usa su gradiente.

En PyTorch cada pérdida es un módulo. Primero se crea y luego se llama con `(predicción, objetivo)`:

```python
criterio = nn.MSELoss()
prediccion = torch.tensor([[2.0], [4.0], [6.0]])
real = torch.tensor([[1.0], [4.0], [9.0]])

criterio(prediccion, real)    # tensor(3.3333)
```

Los errores son 1, 0 y -3; sus cuadrados, 1, 0 y 9; el promedio, 3.33.

## Tres opciones

![Castigo de MSE, L1 y Huber según el error](../0-assets/01-perdidas-regresion.svg)

| Pérdida | Fórmula por ejemplo | Úsala cuando |
|---|---|---|
| `nn.MSELoss` | `error²` | Los errores grandes son mucho peores |
| `nn.L1Loss` | `abs(error)` | Hay valores atípicos que no quieres perseguir |
| `nn.HuberLoss` | cuadrática cerca de 0, lineal lejos | Quieres un punto medio |

Un solo dato atípico muestra la diferencia:

```python
error = torch.tensor([1.0, 1.0, 1.0, 20.0])
cero = torch.zeros(4)

nn.MSELoss()(error, cero)      # tensor(100.7500)
nn.L1Loss()(error, cero)       # tensor(5.7500)
nn.HuberLoss()(error, cero)    # tensor(5.2500)
```

Con MSE, ese dato aporta el 99% de la pérdida: el modelo se moverá casi solo para corregirlo.

## Reducción

Por defecto se promedia. `reduction="none"` devuelve la pérdida de cada ejemplo, útil para encontrar los peores:

```python
nn.MSELoss(reduction="none")(error, cero)    # tensor([  1.,   1.,   1., 400.])
```

## La trampa de las formas

```python
a, b = torch.randn(8, 1), torch.randn(8)
(a - b).shape    # torch.Size([8, 8])
```

Si la predicción es `(n, 1)` y el objetivo `(n,)`, el broadcasting compara todo con todo. `MSELoss` avisa con un *warning*, pero no se detiene. Usa `y.unsqueeze(1)` para igualar las formas.

## Pérdida y métrica no son lo mismo

La **pérdida** guía el entrenamiento. La **métrica** es lo que le importa a la persona que usa el modelo: "nos equivocamos en 3 000 pesos en promedio". Puedes entrenar con MSE e informar el error absoluto medio en unidades originales.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar para qué sirve una pérdida
- [ ] Elegir entre MSE, L1 y Huber
- [ ] Evitar el broadcasting entre `(n, 1)` y `(n,)`
- [ ] Distinguir pérdida de métrica

---

[➡️ Siguiente: Pérdidas para Clasificación](02-perdidas-clasificacion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-08](../README.md)
