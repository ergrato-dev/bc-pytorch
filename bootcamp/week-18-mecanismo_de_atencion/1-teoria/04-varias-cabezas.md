# Varias Cabezas

> Varias búsquedas a la vez, con el mismo presupuesto.

---

## Una sola mezcla no alcanza

En "la tela pésima, el envío excelente", una palabra puede necesitar dos cosas a la vez: de qué producto se habla y si es bueno o malo. Un solo juego de pesos da **una** mezcla. Con varias **cabezas**, cada una hace su propia búsqueda.

No cuesta más: la dimensión se **reparte**. Con `D = 32` y 4 cabezas, cada una trabaja con 8.

![La dimensión se reparte entre las cabezas](../0-assets/04-cabezas.svg)

## Separar y juntar

```python
N, T, D, H = 2, 6, 32, 4
x = torch.rand(N, T, D)
separado = x.view(N, T, H, D // H).transpose(1, 2)
separado.shape    # torch.Size([2, 4, 6, 8])
junto = separado.transpose(1, 2).reshape(N, T, D)
torch.equal(junto, x)    # True
```

El `transpose` pone las cabezas al lado del lote. Así la atención las trata como ejemplos independientes y no hay que escribir un ciclo.

## El módulo completo

```python
class MultiCabeza(nn.Module):
    """Autoatención con varias cabezas. [N, T, D] -> [N, T, D]."""

    def __init__(self, dim: int, cabezas: int):
        super().__init__()
        assert dim % cabezas == 0, "La dimensión debe ser múltiplo del número de cabezas"
        self.cabezas = cabezas
        self.qkv = nn.Linear(dim, 3 * dim)
        self.salida = nn.Linear(dim, dim)

    def forward(self, x: torch.Tensor, visible: torch.Tensor | None = None) -> torch.Tensor:
        N, T, D = x.shape
        q, k, v = (
            t.view(N, T, self.cabezas, -1).transpose(1, 2) for t in self.qkv(x).chunk(3, dim=-1)
        )
        z = F.scaled_dot_product_attention(q, k, v, attn_mask=visible)
        return self.salida(z.transpose(1, 2).reshape(N, T, D))

MultiCabeza(32, 4)(x).shape    # torch.Size([2, 6, 32])
```

La capa `salida` mezcla lo que encontró cada cabeza. Con varias cabezas los puntajes son `[N, H, T, T]`, así que la máscara de relleno se escribe `visible[:, None, None, :]`.

## Más cabezas no son más parámetros

```python
def parametros(m: nn.Module) -> int:
    return sum(p.numel() for p in m.parameters())

parametros(MultiCabeza(32, 1)) == parametros(MultiCabeza(32, 8))    # True
parametros(MultiCabeza(32, 4)) == parametros(nn.MultiheadAttention(32, 4))    # True
```

## La capa de PyTorch

```python
capa = nn.MultiheadAttention(32, 4, batch_first=True)
salida, pesos = capa(x, x, x)
salida.shape, pesos.shape    # (torch.Size([2, 6, 32]), torch.Size([2, 6, 6]))
```

- Recibe `q`, `k`, `v`: en autoatención es tres veces lo mismo.
- Los pesos vienen **promediados** entre cabezas. Pide `average_attn_weights=False` para verlos por separado.
- Con `need_weights=False` es más rápida.

¿Cuántas cabezas? Entre 4 y 12 es lo habitual. Pocas veces es lo que más influye.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar qué gana la atención con varias cabezas
- [ ] Separar y juntar las cabezas sin mezclar pasos
- [ ] Decir por qué el número de parámetros no cambia
- [ ] Usar nn.MultiheadAttention con lotes

---

[➡️ Siguiente: Posición, Costo e Interpretación](05-posicion-costo.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-18](../README.md)
