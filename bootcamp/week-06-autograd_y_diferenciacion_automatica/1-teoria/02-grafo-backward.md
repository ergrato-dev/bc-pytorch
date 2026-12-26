# El Grafo de Cómputo y `backward`

> Cómo registra PyTorch las operaciones y calcula gradientes.

---

## Pedir gradientes

```python
import torch

x = torch.tensor(3.0, requires_grad=True)
y = x ** 2 + 2 * x
y.backward()
x.grad          # tensor(8.): 2*3 + 2
```

1. `requires_grad=True` pide a PyTorch que registre lo que pasa con `x`.
2. Cada operación agrega un nodo al **grafo de cómputo**.
3. `y.backward()` recorre el grafo hacia atrás y guarda `dy/dx` en `x.grad`.

Solo los tensores con decimales pueden tener gradiente.

## El grafo

```python
w = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)
entrada, real = torch.tensor(3.0), torch.tensor(10.0)

prediccion = w * entrada + b       # 7
error = prediccion - real          # -3
perdida = error ** 2               # 9
perdida.backward()

w.grad   # tensor(-18.)
b.grad   # tensor(-6.)
```

![Grafo de cómputo](../0-assets/02-grafo-computo.svg)

- **Hojas**: los tensores que creaste tú (`w`, `b`). Ahí queda `.grad`.
- **Intermedios**: resultados de operaciones. Tienen `grad_fn` y no guardan `.grad`, salvo que llames a `retain_grad()`.

```python
perdida.grad_fn     # <PowBackward0 ...>
w.is_leaf           # True
```

## Interpretar el resultado

`w.grad` es -18: si `w` sube un poco, la pérdida **baja** cerca de 18 veces ese cambio. Tiene sentido: la predicción (7) está por debajo del valor real (10).

## El grafo es dinámico

Se construye en cada ejecución, así que puedes usar `if` y `for` de Python con normalidad. `backward()` libera el grafo al terminar: una segunda llamada sobre el mismo resultado da `RuntimeError`. Lo normal es calcular la predicción de nuevo en cada paso.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Identificar las hojas de un grafo
- [ ] Decir dónde queda guardado cada gradiente
- [ ] Interpretar el signo de `w.grad`
- [ ] Explicar por qué falla un segundo `backward()`

---

[➡️ Siguiente: Regla de la Cadena y Acumulación](03-cadena-acumulacion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-06](../README.md)
