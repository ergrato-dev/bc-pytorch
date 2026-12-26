# PyTorch y Tensores

> Qué es PyTorch y cómo crear tensores.

---

## Qué es PyTorch

PyTorch es una biblioteca de cómputo numérico y aprendizaje profundo. Agrega tres cosas a lo que ya sabes de NumPy:

1. **Aceleradores**: el mismo código corre en CPU o GPU.
2. **Autograd**: calcula derivadas automáticamente (semana 06).
3. **Bloques para redes**: capas, funciones de pérdida y optimizadores (semanas 07 y 08).

## Tensor

Un **tensor** es un arreglo de números del mismo tipo con cualquier cantidad de ejes.

| Ejes | Ejemplo | Forma |
|:---:|---|---|
| 0 | Un precio | `()` |
| 1 | Las características de un producto | `(3,)` |
| 2 | Una tabla: ejemplos por características | `(64, 3)` |
| 3 | Un lote de secuencias | `(64, 20, 3)` |
| 4 | Un lote de imágenes a color | `(64, 3, 224, 224)` |

![Ejes de un tensor](../0-assets/01-ejes-tensor.svg)

En PyTorch las imágenes van como `(lote, canales, alto, ancho)`. El primer eje casi siempre es el **lote** (batch): cuántos ejemplos se procesan juntos.

## Crear tensores

```python
import torch

torch.tensor([[1.0, 2.0], [3.0, 4.0]])   # desde datos
torch.zeros(2, 3)                        # ceros
torch.ones(2, 3)                         # unos
torch.full((2, 2), 7.0)                  # un valor
torch.arange(0, 10, 2)                   # tensor([0, 2, 4, 6, 8])
torch.linspace(0, 1, 5)                  # incluye el final
torch.eye(3)                             # identidad
torch.zeros_like(otro)                   # misma forma, tipo y dispositivo que otro
```

Usa `torch.tensor(...)` para datos. `torch.Tensor(3)`, con mayúscula, crea un tensor **sin inicializar** de 3 elementos: es una confusión frecuente.

## Azar reproducible

```python
torch.manual_seed(42)
torch.rand(2, 3)          # uniforme en [0, 1)
torch.randn(2, 3)         # normal, media 0 y desviación 1
torch.randint(0, 10, (5,))
torch.randperm(5)         # permutación de 0 a 4
```

Para no depender del estado global, usa un generador: `g = torch.Generator().manual_seed(42)` y `torch.randn(3, generator=g)`.

## Leer un tensor

```python
x = torch.randn(64, 3)
x.shape        # torch.Size([64, 3])
x.ndim         # 2
x.numel()      # 192 elementos
x[0, 0].item() # un número de Python
```

`.item()` solo funciona con tensores de un elemento.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Nombrar tres cosas que PyTorch agrega a NumPy
- [ ] Interpretar la forma de un lote de imágenes
- [ ] Crear tensores con datos, constantes y azar
- [ ] Extraer un número con `.item()`

---

[➡️ Siguiente: Tipo y Dispositivo](02-dtype-device.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-05](../README.md)
