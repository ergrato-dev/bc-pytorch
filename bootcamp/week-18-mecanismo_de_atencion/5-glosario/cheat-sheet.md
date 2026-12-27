# 📋 Cheat Sheet - Semana 18: Mecanismo de Atención

## Fórmula

```python
puntajes = q @ k.transpose(-2, -1) / q.shape[-1] ** 0.5
pesos = puntajes.masked_fill(~visible, -torch.inf).softmax(dim=-1)
salida = pesos @ v
```

## Formas

| Tensor | Forma |
|---|---|
| `q` | `[N, Tq, D]` |
| `k`, `v` | `[N, Tk, D]` |
| `pesos` | `[N, Tq, Tk]` |
| Con cabezas | `[N, H, T, D/H]` |

## Máscaras (True: se puede mirar)

```python
relleno = (ids != 0)[:, None, None, :]                    # con cabezas
causal = torch.ones(T, T, dtype=torch.bool).tril()
F.scaled_dot_product_attention(q, k, v, attn_mask=relleno & causal)
F.scaled_dot_product_attention(q, k, v, is_causal=True)
```

## Capa de PyTorch (True: NO se puede mirar)

```python
capa = nn.MultiheadAttention(D, H, batch_first=True)
salida, pesos = capa(x, x, x, key_padding_mask=ids == 0)
```

## Cabezas

```python
t = t.view(N, T, H, -1).transpose(1, 2)        # separar
z = z.transpose(1, 2).reshape(N, T, D)         # juntar
```

## Posición

```python
h = palabra(ids) + posicion(torch.arange(T))
```

## Resumen de una secuencia

```python
pesos = consulta(h)[..., 0].masked_fill(ids == 0, -torch.inf).softmax(dim=1)
resumen = (pesos[..., None] * h).sum(dim=1)
```

---

[⬅️ Volver a Week-18](../README.md) | [📖 Glosario](glosario.md)
