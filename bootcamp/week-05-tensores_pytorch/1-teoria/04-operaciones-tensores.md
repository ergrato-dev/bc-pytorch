# Operaciones con Tensores

> Reducir, multiplicar y seleccionar los mejores.

---

## Reducciones con `dim`

PyTorch llama `dim` a lo que NumPy llama `axis`.

```python
x = torch.tensor([[1.0, 5, 3],
                  [7, 2, 9]])
x.sum(dim=0)                  # tensor([ 8.,  7., 12.])
x.mean(dim=1, keepdim=True)   # forma (2, 1)
```

`max` con `dim` retorna valores **e** índices:

```python
valores, indices = x.max(dim=1)   # [5., 9.] y [1, 2]
x.argmax(dim=1)                   # tensor([1, 2])
```

En clasificación, `puntajes.argmax(dim=1)` da la clase predicha de cada ejemplo.

> `x.std()` en PyTorch divide entre `n - 1` y en NumPy entre `n`. Para igualarlos usa `x.std(correction=0)`.

## `topk`

```python
torch.tensor([3.0, 9, 1, 7]).topk(2)
# values=[9., 7.], indices=[1, 3]
distancias.topk(3, largest=False)   # los 3 más pequeños
```

## Producto matricial por lotes

```python
X = torch.randn(64, 3)        # 64 ejemplos, 3 características
W = torch.randn(3, 5)
b = torch.randn(5)
(X @ W + b).shape             # (64, 5)
```

Eso es una capa lineal. Con más ejes, `@` multiplica los dos últimos y trata el resto como lote: `(64, 10, 3) @ (64, 3, 5)` da `(64, 10, 5)`.

![Capa lineal](../0-assets/04-producto-lote.svg)

## Broadcasting

La regla es la de NumPy: comparar formas desde la derecha; iguales o 1.

```python
X = torch.randn(64, 3)
Z = (X - X.mean(dim=0)) / X.std(dim=0)      # (64, 3) con (3,)
```

## Distancias entre dos conjuntos

```python
A, B = torch.randn(10, 3), torch.randn(50, 3)
D = ((A[:, None] - B[None]) ** 2).sum(dim=2).sqrt()   # (10, 50)
torch.allclose(D, torch.cdist(A, B), atol=1e-5)       # True
```

## Comparar decimales

Usa `torch.allclose(a, b)`, no `==`: los decimales acumulan errores de redondeo.

## Operaciones in-place

Las que terminan en guion bajo modifican el tensor: `x.add_(1)`, `x.zero_()`. Ahorran memoria, pero pueden romper el cálculo de gradientes (semana 06). Evítalas por ahora.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Traducir `axis` a `dim`
- [ ] Obtener la clase con mayor puntaje
- [ ] Predecir la forma de `X @ W + b`
- [ ] Encontrar los k menores con `topk`

---

[➡️ Siguiente: NumPy, Memoria y Reproducibilidad](05-numpy-memoria.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-05](../README.md)
