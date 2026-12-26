# Pérdidas para Clasificación

> Logits, softmax y entropía cruzada.

---

## De números a probabilidades

Para clasificar entre C clases, la última capa tiene **C salidas**. Esos números sin límite se llaman **logits**. Softmax los convierte en probabilidades que suman 1:

```python
logits = torch.tensor([[2.0, 1.0, 0.1]])
torch.softmax(logits, dim=1)    # tensor([[0.6590, 0.2424, 0.0986]])
```

![De los logits a la pérdida en un ejemplo de tres clases](../0-assets/02-logits-a-perdida.svg)

## Entropía cruzada

Mira solo la probabilidad que el modelo dio a la **clase correcta** y calcula `-ln(p)`. Si `p` es 1, la pérdida es 0. Si `p` se acerca a 0, crece sin límite: equivocarse con mucha seguridad sale caro.

```python
criterio = nn.CrossEntropyLoss()
criterio(logits, torch.tensor([0]))    # tensor(0.4170)
criterio(logits, torch.tensor([2]))    # tensor(2.3170)
```

> ⚠️ `nn.CrossEntropyLoss` ya incluye softmax. **Pásale los logits.** No pongas softmax al final del modelo.

| Argumento | Forma | Tipo |
|---|---|---|
| Logits | `(n, C)` | `float32` |
| Objetivo | `(n,)` | `int64`, con valores de 0 a C-1 |

Para predecir no hace falta softmax, porque no cambia el orden: `logits.argmax(dim=1)`.

## Dos clases o etiquetas independientes

Con una sola salida por pregunta de sí o no, usa `nn.BCEWithLogitsLoss`. Incluye la sigmoide, y el objetivo es `float` con la **misma forma** que la salida:

```python
logit = torch.tensor([[0.0], [3.0]])
objetivo = torch.tensor([[1.0], [1.0]])
nn.BCEWithLogitsLoss()(logit, objetivo)    # tensor(0.3709)
(torch.sigmoid(logit) > 0.5).squeeze(1)    # tensor([False,  True])
```

También sirve cuando un ejemplo puede tener varias etiquetas a la vez.

## Tu punto de referencia

Un modelo que reparte la probabilidad por igual tiene pérdida `ln(C)`:

```python
math.log(3)    # 1.0986...
```

Al empezar, la pérdida debe estar cerca de ese valor. Si es mucho mayor, revisa la inicialización o las etiquetas.

## Clases desbalanceadas

Si una clase casi no aparece, el modelo puede ignorarla. `weight` aumenta su peso:

```python
conteos = torch.tensor([90.0, 10.0])
pesos = conteos.sum() / (len(conteos) * conteos)
pesos    # tensor([0.5556, 5.0000])
criterio = nn.CrossEntropyLoss(weight=pesos)
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Definir logit
- [ ] Escribir formas y tipos para `CrossEntropyLoss`
- [ ] Elegir entre `CrossEntropyLoss` y `BCEWithLogitsLoss`
- [ ] Calcular la pérdida de adivinar al azar

---

[➡️ Siguiente: Optimizadores: SGD y Momentum](03-sgd-momentum.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-08](../README.md)
