# El Gradiente en el Tiempo

> Por qué una RNN olvida el principio.

---

## Desenrollar

Para calcular gradientes, PyTorch trata la RNN como una red muy profunda: una capa por paso. Una secuencia de 100 pasos equivale a 100 capas **con los mismos pesos**. Se llama retropropagación en el tiempo.

En cada paso hacia atrás el gradiente se multiplica por un factor parecido. Repetir una multiplicación tiene dos finales posibles:

```python
round(0.8 ** 100, 12)    # 2.04e-10
round(1.2 ** 100)        # 82817975
```

- Factor menor que 1: el gradiente **desaparece**.
- Factor mayor que 1: el gradiente **explota**.

![Con factor menor que 1 la señal desaparece](../0-assets/03-gradiente.svg)

## Medirlo

¿Cuánto influye el **primer** paso en el resultado final?

```python
def influencia_del_inicio(pasos: int) -> float:
    """Norma del gradiente que llega al primer paso."""
    torch.manual_seed(42)
    rnn = nn.RNN(1, 32, batch_first=True)
    x = torch.randn(16, pasos, 1, requires_grad=True)
    rnn(x)[0][:, -1].sum().backward()
    return x.grad[:, 0].norm().item()

influencia_del_inicio(10) > 1e-3     # True
influencia_del_inicio(50) < 1e-9     # True
```

A 50 pasos la señal ya es prácticamente cero. Si la respuesta depende de algo que pasó al principio, la red no recibe información para aprenderlo. No es un problema de capacidad: es que **no se entera**.

## Remedios

| Problema | Síntoma | Remedio |
|---|---|---|
| Explota | La pérdida salta o da `nan` | Recortar el gradiente |
| Desaparece | Solo aprende lo reciente | LSTM o GRU, secuencias más cortas, atención |

El recorte ya lo conoces:

```python
modelo = nn.RNN(1, 32, batch_first=True)
modelo(torch.randn(4, 20, 1))[0].sum().backward()
norma = nn.utils.clip_grad_norm_(modelo.parameters(), max_norm=1.0)
```

Úsalo **siempre** con redes recurrentes. No arregla el gradiente que desaparece: no se puede agrandar una señal que ya no está.

## Series muy largas

Con miles de pasos no hace falta propagar hasta el inicio. Se procesa por tramos: el estado pasa de uno a otro, pero el gradiente se corta con `detach()`.

```python
estado = None
for tramo in torch.randn(4, 90, 1).split(30, dim=1):
    salida, estado = modelo(tramo, estado)
    salida.sum().backward()
    estado = estado.detach()
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar la retropropagación en el tiempo
- [ ] Medir cuánta señal llega al primer paso
- [ ] Distinguir gradiente que desaparece y que explota
- [ ] Elegir el remedio para cada uno

---

[➡️ Siguiente: LSTM y GRU](04-lstm-gru.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-17](../README.md)
