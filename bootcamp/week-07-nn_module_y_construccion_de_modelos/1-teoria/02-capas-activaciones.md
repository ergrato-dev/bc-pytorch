# Capas y Activaciones

> `nn.Linear`, ReLU y por qué se necesitan ambas.

---

## `nn.Linear`

```python
capa = nn.Linear(in_features=3, out_features=16)
capa(torch.randn(64, 3)).shape    # torch.Size([64, 16])
capa.weight.shape                 # torch.Size([16, 3])
capa.bias.shape                   # torch.Size([16])
```

Calcula `x @ weight.T + bias`. El peso se guarda como `(salida, entrada)`. Solo actúa sobre el último eje: el lote queda igual.

**Parámetros**: `entrada * salida + salida`. Aquí, `3 * 16 + 16 = 64`.

## Sin activación no hay profundidad

Dos capas lineales seguidas equivalen a una sola:

```
(x @ A + a) @ B + b = x @ (A @ B) + (a @ B + b)
```

Por más capas que apiles, seguirías con una recta. Una **activación** no lineal entre capas permite aprender curvas.

![Activaciones](../0-assets/02-activaciones.svg)

| Activación | Fórmula | Uso |
|---|---|---|
| ReLU | `max(0, x)` | Capas ocultas: simple y efectiva |
| GELU | Versión suave de ReLU | Transformers |
| Tanh | Entre -1 y 1 | Algunas redes recurrentes |
| Sigmoide | Entre 0 y 1 | Salida binaria |

```python
nn.ReLU()(x)               # como módulo
torch.relu(x)              # como función: mismo resultado
```

## Una red pequeña

```python
class RedPequena(nn.Module):
    def __init__(self, entradas: int, ocultas: int, salidas: int):
        super().__init__()
        self.oculta = nn.Linear(entradas, ocultas)
        self.salida = nn.Linear(ocultas, salidas)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = torch.relu(self.oculta(x))    # (n, entradas) -> (n, ocultas)
        return self.salida(x)             # (n, ocultas)  -> (n, salidas)
```

Se llama **perceptrón multicapa** (MLP).

## La capa de salida

| Tarea | Salidas | Activación final |
|---|---|---|
| Regresión | 1 | Ninguna |
| Clasificación en C clases | C | Ninguna: la pérdida aplica softmax (semana 08) |

Poner ReLU al final de una regresión impide predecir negativos y puede bloquear el aprendizaje.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Calcular los parámetros de una capa lineal
- [ ] Explicar por qué dos capas lineales equivalen a una
- [ ] Seguir las formas de un MLP
- [ ] Elegir la salida según la tarea

---

[➡️ Siguiente: Componer Módulos](03-sequential-composicion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-07](../README.md)
