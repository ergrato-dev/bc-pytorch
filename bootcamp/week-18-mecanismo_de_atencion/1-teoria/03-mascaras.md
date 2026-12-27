# Máscaras

> Qué elementos puede mirar cada consulta.

---

## Prohibir antes de softmax

A veces un elemento no debe participar. Se le da puntaje `-inf`, y softmax lo convierte en un peso de cero exacto:

```python
puntajes = torch.tensor([2.0, 1.0, 3.0])
visible = torch.tensor([True, True, False])
puntajes.masked_fill(~visible, -torch.inf).softmax(dim=0)    # tensor([0.7311, 0.2689, 0.0000])
```

Los demás siguen sumando 1. Multiplicar por cero **después** de softmax no sirve: el peso perdido no se reparte.

## Máscara de relleno

Las frases de un lote tienen distinto largo. El relleno (id 0) no dice nada:

```python
ids = torch.tensor([[5, 8, 3, 0], [7, 2, 0, 0]])
visible = ids != 0
visible.tolist()    # [[True, True, True, False], [True, True, False, False]]
```

Para usarla con puntajes `[N, Tq, Tk]` se agrega una dimensión: `visible[:, None, :]`. Todas las consultas de una frase ignoran el mismo relleno.

## Máscara causal

Si el modelo predice la palabra siguiente, el paso 3 no puede mirar el 4. Se permite solo el triángulo inferior:

```python
causal = torch.ones(4, 4, dtype=torch.bool).tril()
causal.int().tolist()    # [[1, 0, 0, 0], [1, 1, 0, 0], [1, 1, 1, 0], [1, 1, 1, 1]]
```

![Máscara de relleno y máscara causal](../0-assets/03-mascaras.svg)

Es la misma regla de la semana 17: no usar el futuro. Aquí se cumple con una matriz.

## Las dos juntas

```python
def atencion(q, k, v, visible=None):
    """Atención de producto escalado; visible es True donde se puede mirar."""
    puntajes = q @ k.transpose(-2, -1) / q.shape[-1] ** 0.5
    if visible is not None:
        puntajes = puntajes.masked_fill(~visible, -torch.inf)
    pesos = puntajes.softmax(dim=-1)
    return pesos @ v, pesos

x = torch.rand(2, 4, 8)
ambas = causal & (ids != 0)[:, None, :]
salida, pesos = atencion(x, x, x, ambas)
pesos[0, 1, 2:].tolist()    # [0.0, 0.0]
```

## Cuidado con el sentido

PyTorch usa **dos convenciones opuestas**:

| Función | `True` significa |
|---|---|
| `F.scaled_dot_product_attention(attn_mask=...)` | Puede mirar |
| `nn.MultiheadAttention(key_padding_mask=..., attn_mask=...)` | **No** puede mirar |

Al revés no da error: el modelo aprende del relleno. Compruébalo cambiando un elemento prohibido y verificando que el resultado no cambia:

```python
y = x.clone()
y[:, 3] = 99.0
torch.allclose(atencion(x, x, x, causal)[0][:, :3], atencion(y, y, y, causal)[0][:, :3])    # True
```

Si una fila queda sin nada que mirar, softmax da `nan`:

```python
torch.full((3,), -torch.inf).softmax(dim=0)    # tensor([nan, nan, nan])
```

Pasa con textos vacíos. Fíltralos antes.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Aplicar una máscara antes de softmax
- [ ] Construir la máscara de relleno y la causal
- [ ] Decir qué significa True en cada función de PyTorch
- [ ] Probar que un elemento prohibido no influye

---

[➡️ Siguiente: Varias Cabezas](04-varias-cabezas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-18](../README.md)
