# La Celda Recurrente

> Leer un paso, actualizar el resumen, repetir.

---

## La idea

Una red recurrente guarda un **estado oculto** `h`: un vector que resume lo leído hasta ahora. En cada paso lo combina con la entrada nueva:

```
h_t = tanh(W · x_t + U · h_(t-1) + b)
```

![La misma celda se usa en todos los pasos](../0-assets/02-rnn.svg)

`W`, `U` y `b` son **los mismos en todos los pasos**. Igual que un kernel se comparte en el espacio, aquí los pesos se comparten en el tiempo. Por eso la red acepta secuencias de cualquier largo.

## En PyTorch

```python
rnn = nn.RNN(input_size=2, hidden_size=16, batch_first=True)
x = torch.rand(8, 28, 2)
salida, h_n = rnn(x)
salida.shape    # torch.Size([8, 28, 16])
h_n.shape       # torch.Size([1, 8, 16])
```

- `salida`: el estado en **cada** paso.
- `h_n`: el estado **final** de cada capa. La primera dimensión es la capa.

En una red de una capa coinciden en el último paso:

```python
torch.equal(salida[:, -1], h_n[0])    # True
```

`batch_first=True` indica que el lote va primero. Sin él, PyTorch espera `[T, N, C]` y no da ningún error si te equivocas.

## A mano

```python
def rnn_a_mano(x: torch.Tensor, rnn: nn.RNN) -> torch.Tensor:
    """Repite la ecuación paso a paso."""
    h = torch.zeros(len(x), rnn.hidden_size)
    estados = []
    for t in range(x.shape[1]):
        h = torch.tanh(
            x[:, t] @ rnn.weight_ih_l0.T + rnn.bias_ih_l0 + h @ rnn.weight_hh_l0.T + rnn.bias_hh_l0
        )
        estados.append(h)
    return torch.stack(estados, dim=1)

torch.allclose(rnn_a_mano(x, rnn), salida, atol=1e-6)    # True
```

El ciclo es inevitable: el paso 5 necesita el estado del paso 4. Por eso las redes recurrentes no aprovechan bien una GPU, y ese es uno de los motivos por los que surgieron los Transformers.

## Parámetros

```python
sum(p.numel() for p in rnn.parameters())    # 320
16 * 2 + 16 * 16 + 16 + 16                  # 320
```

No depende de `T`: da lo mismo leer 28 pasos que 2800.

## Un modelo completo

```python
class Recurrente(nn.Module):
    """Capa recurrente y una lineal sobre el último paso."""

    def __init__(self, tipo: str, entradas: int, oculto: int, salidas: int):
        super().__init__()
        self.capa = {"RNN": nn.RNN, "GRU": nn.GRU, "LSTM": nn.LSTM}[tipo](entradas, oculto, batch_first=True)
        self.salida = nn.Linear(oculto, salidas)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        pasos, _ = self.capa(x)
        return self.salida(pasos[:, -1])

modelo = Recurrente("RNN", entradas=2, oculto=32, salidas=1)
modelo(x).shape    # torch.Size([8, 1])
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir la ecuación de una RNN
- [ ] Reproducir `nn.RNN` con un ciclo
- [ ] Distinguir `salida` de `h_n`
- [ ] Contar sus parámetros

---

[➡️ Siguiente: El Gradiente en el Tiempo](03-gradiente-tiempo.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-17](../README.md)
