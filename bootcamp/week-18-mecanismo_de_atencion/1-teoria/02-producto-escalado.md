# Producto Escalado

> La fórmula completa y por qué se divide por una raíz.

---

## La fórmula

Con muchas consultas a la vez, todo cabe en un producto de matrices:

```
Atención(Q, K, V) = softmax(Q · Kᵀ / √d) · V
```

```python
def atencion(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    """Atención de producto escalado. Retorna el resultado y los pesos."""
    puntajes = q @ k.transpose(-2, -1) / q.shape[-1] ** 0.5
    pesos = puntajes.softmax(dim=-1)
    return pesos @ v, pesos
```

| Tensor | Forma | Significado |
|---|---|---|
| `q` | `[N, Tq, D]` | Una consulta por fila |
| `k`, `v` | `[N, Tk, D]` | Una clave y un valor por elemento |
| `pesos` | `[N, Tq, Tk]` | Cuánto mira cada consulta a cada elemento |

![Formas de cada paso de la atención](../0-assets/02-formas.svg)

```python
q, k, v = torch.rand(2, 5, 8), torch.rand(2, 7, 8), torch.rand(2, 7, 8)
salida, pesos = atencion(q, k, v)
salida.shape, pesos.shape    # (torch.Size([2, 5, 8]), torch.Size([2, 5, 7]))
torch.allclose(pesos.sum(dim=-1), torch.ones(2, 5))    # True
```

Softmax va sobre la **última** dimensión: cada consulta reparte su atención entre los elementos.

## ¿Por qué dividir por √d?

El producto punto suma `d` términos, así que crece con la dimensión. Con números al azar, su desviación es `√d`:

```python
torch.manual_seed(42)
a, b = torch.randn(10_000, 256), torch.randn(10_000, 256)
puntaje = (a * b).sum(dim=1)
round(puntaje.std().item())            # 16
round((puntaje / 256 ** 0.5).std().item())    # 1
```

Con puntajes grandes, softmax pone todo el peso en un elemento y su gradiente es casi cero. La red deja de aprender dónde mirar. Dividir mantiene los puntajes en una escala cómoda.

## La versión de PyTorch

```python
torch.allclose(salida, F.scaled_dot_product_attention(q, k, v), atol=1e-6)    # True
```

Hace lo mismo, más rápido y con menos memoria. No retorna los pesos: si quieres verlos, usa tu función.

## Autoatención

Si `q`, `k` y `v` salen de la **misma** secuencia, cada paso consulta a los demás. Se llama autoatención. Cada papel tiene su propia capa lineal:

```python
class Autoatencion(nn.Module):
    """Cada paso mezcla información de todos los pasos. [N, T, D] -> [N, T, D]."""

    def __init__(self, dim: int):
        super().__init__()
        self.q, self.k, self.v = (nn.Linear(dim, dim, bias=False) for _ in range(3))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return atencion(self.q(x), self.k(x), self.v(x))[0]

Autoatencion(16)(torch.rand(4, 10, 16)).shape    # torch.Size([4, 10, 16])
```

Si `q` sale de una secuencia y `k`, `v` de otra, es **atención cruzada**: así un traductor mira la frase original mientras escribe la nueva.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir la fórmula y decir la forma de cada tensor
- [ ] Explicar por qué se divide por la raíz de la dimensión
- [ ] Usar la función de PyTorch
- [ ] Distinguir autoatención de atención cruzada

---

[➡️ Siguiente: Máscaras](03-mascaras.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-18](../README.md)
