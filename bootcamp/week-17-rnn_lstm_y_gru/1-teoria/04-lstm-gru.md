# LSTM y GRU

> Compuertas que deciden qué guardar.

---

## Dos memorias

La **LSTM** agrega un segundo estado, la **celda** `c`, que se actualiza **sumando** en vez de reescribirse:

```
c_t = olvido · c_(t-1) + entrada · candidato
h_t = salida · tanh(c_t)
```

Cada **compuerta** es un vector entre 0 y 1, calculado con `x_t` y `h_(t-1)`:

| Compuerta | Pregunta que responde |
|---|---|
| Olvido | ¿Cuánto conservo de lo anterior? |
| Entrada | ¿Cuánto guardo de lo nuevo? |
| Salida | ¿Cuánto muestro ahora? |

![La celda atraviesa los pasos y las compuertas la modifican](../0-assets/04-lstm.svg)

Es la idea del atajo de ResNet, aplicada al tiempo. Si la compuerta de olvido vale 1 y la de entrada 0, la celda pasa intacta, y su gradiente también.

```python
lstm = nn.LSTM(2, 16, batch_first=True)
salida, (h_n, c_n) = lstm(torch.rand(8, 28, 2))
salida.shape, h_n.shape, c_n.shape
# (torch.Size([8, 28, 16]), torch.Size([1, 8, 16]), torch.Size([1, 8, 16]))
```

Fíjate en el paréntesis: la LSTM retorna **dos** estados.

## GRU

La **GRU** simplifica: un solo estado y dos compuertas (actualización y reinicio).

```python
def parametros(tipo) -> int:
    return sum(p.numel() for p in tipo(2, 16, batch_first=True).parameters())

parametros(nn.RNN), parametros(nn.GRU), parametros(nn.LSTM)    # (320, 960, 1280)
```

GRU tiene 3 veces los parámetros de la RNN simple y LSTM 4. En la práctica rinden parecido.

## La memoria no es automática

Se dice que la LSTM "recuerda a largo plazo". Solo si su compuerta de olvido está **abierta**. Al crearla, PyTorch deja esa compuerta cerca de 0.5, y 0.5 multiplicado por sí mismo 50 veces es casi cero:

```python
def abrir_olvido(lstm: nn.LSTM, valor: float = 4.0) -> None:
    """Empieza recordando: sesgo positivo en la compuerta de olvido."""
    with torch.no_grad():
        for nombre, p in lstm.named_parameters():
            if "bias" in nombre:
                n = len(p) // 4    # orden: entrada, olvido, candidato, salida
                p[n : 2 * n] = valor / 2    # hay dos sesgos que se suman


def influencia_del_inicio(abierta: bool, pasos: int = 50) -> float:
    torch.manual_seed(42)
    lstm = nn.LSTM(1, 32, batch_first=True)
    if abierta:
        abrir_olvido(lstm)
    x = torch.randn(16, pasos, 1, requires_grad=True)
    lstm(x)[0][:, -1].sum().backward()
    return x.grad[:, 0].norm().item()

influencia_del_inicio(abierta=False) < 1e-9    # True
influencia_del_inicio(abierta=True) > 0.01     # True
```

Con el sesgo en 4 la compuerta empieza cerca de 0.98. Es un ajuste de una línea que importa cuando la respuesta depende de pasos lejanos. Con ventanas cortas, como 28 días, casi no se nota.

## Opciones de la capa

- `num_layers=2`: apila capas; la segunda lee los estados de la primera.
- `dropout=0.2`: Dropout **entre** capas; con una sola no hace nada.
- `bidirectional=True`: lee también de atrás hacia adelante. Sirve para clasificar un texto completo, **nunca** para pronosticar: miraría el futuro.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Nombrar las tres compuertas de una LSTM
- [ ] Explicar por qué la celda conserva el gradiente
- [ ] Decir qué cambia en una GRU
- [ ] Saber qué hace el sesgo de olvido

---

[➡️ Siguiente: Longitud Variable y Evaluación](05-longitud-variable.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-17](../README.md)
