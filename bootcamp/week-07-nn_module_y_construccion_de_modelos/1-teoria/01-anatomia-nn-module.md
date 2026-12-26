# Anatomía de `nn.Module`

> Qué escribe cada modelo y qué hereda.

---

## De la regresión a un módulo

La semana pasada tenías `w` y `b` sueltos. Un módulo los guarda junto con el cálculo que los usa:

```python
import torch
import torch.nn as nn

class RegresionLineal(nn.Module):
    """Predicción lineal: X @ w + b."""

    def __init__(self, num_entradas: int):
        super().__init__()
        self.w = nn.Parameter(torch.zeros(num_entradas))
        self.b = nn.Parameter(torch.zeros(1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x @ self.w + self.b

modelo = RegresionLineal(3)
modelo(torch.randn(8, 3)).shape    # torch.Size([8])
```

![Anatomía de un módulo](../0-assets/01-anatomia-modulo.svg)

- `__init__` crea las piezas. **Siempre** empieza con `super().__init__()`.
- `forward` define el cálculo.
- `nn.Parameter` es un tensor con `requires_grad=True` que el módulo **registra**.

## Llama al modelo, no a `forward`

Escribe `modelo(x)`. `nn.Module` define `__call__`, que ejecuta `forward` y además los *hooks*, funciones que otras herramientas conectan al modelo. `modelo.forward(x)` se los salta.

## Qué ganas al registrar

Cuando asignas un `nn.Parameter` o un módulo a `self`, PyTorch lo anota. Por eso funciona:

```python
list(modelo.parameters())     # todos los parámetros, también los de submódulos
modelo.to(device)             # mueve todo
modelo.state_dict()           # todo lo que hay que guardar
modelo.zero_grad()            # limpia todos los gradientes
```

Un tensor normal **no** se registra:

```python
self.w = torch.zeros(3, requires_grad=True)   # ❌ no aparece en parameters()
self.w = nn.Parameter(torch.zeros(3))         # ✅
```

Si es un dato fijo que debe acompañar al modelo, como la media para estandarizar, usa un **buffer**: `self.register_buffer("media", media)`. Se guarda y se mueve de dispositivo, pero no se entrena.

## Entrenar cualquier módulo

```python
perdida.backward()
with torch.no_grad():
    for p in modelo.parameters():
        p -= tasa * p.grad
modelo.zero_grad()
```

El mismo código sirve para 4 o para 4 millones de parámetros.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir un módulo con `__init__` y `forward`
- [ ] Explicar qué hace `nn.Parameter`
- [ ] Decir por qué se usa `modelo(x)`
- [ ] Elegir entre parámetro y buffer

---

[➡️ Siguiente: Capas y Activaciones](02-capas-activaciones.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-07](../README.md)
