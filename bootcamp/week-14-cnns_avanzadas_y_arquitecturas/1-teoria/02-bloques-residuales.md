# Bloques Residuales

> Aprender solo la diferencia.

---

## La idea

En vez de pedirle al bloque que produzca la salida completa, se le pide solo **lo que hay que cambiar**:

```
salida = F(x) + x
```

`F(x)` es el **residuo**. Si el bloque no hace falta, basta con que `F(x)` sea 0, y la entrada pasa intacta. Para una red eso es fácil.

![La entrada llega por dos caminos y se suma](../0-assets/02-residual.svg)

## El bloque

```python
class BloqueResidual(nn.Module):
    """Dos convoluciones de 3x3 y un atajo."""

    def __init__(self, entrada: int, salida: int, stride: int = 1):
        super().__init__()
        self.cuerpo = nn.Sequential(
            nn.Conv2d(entrada, salida, 3, stride=stride, padding=1, bias=False),
            nn.BatchNorm2d(salida),
            nn.ReLU(),
            nn.Conv2d(salida, salida, 3, padding=1, bias=False),
            nn.BatchNorm2d(salida),
        )
        self.atajo = nn.Identity()
        if stride != 1 or entrada != salida:
            self.atajo = nn.Sequential(
                nn.Conv2d(entrada, salida, 1, stride=stride, bias=False), nn.BatchNorm2d(salida)
            )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return torch.relu(self.cuerpo(x) + self.atajo(x))


x = torch.rand(2, 64, 32, 32)
BloqueResidual(64, 64)(x).shape               # torch.Size([2, 64, 32, 32])
BloqueResidual(64, 128, stride=2)(x).shape    # torch.Size([2, 128, 16, 16])
```

Dos detalles:

- Para sumar, las formas deben coincidir. Si el bloque cambia canales o tamaño, el atajo usa una convolución de 1x1 con el mismo stride.
- La última ReLU va **después** de la suma. Antes, el residuo solo podría ser positivo.

## Por qué ayuda al gradiente

La derivada de `F(x) + x` es `F'(x) + 1`. Ese **1** deja pasar el gradiente aunque `F'(x)` sea diminuto. Compáralo en 50 capas sencillas:

```python
def gradiente_en_la_entrada(residual: bool, capas: int = 50) -> float:
    torch.manual_seed(42)
    x = torch.randn(8, 32, requires_grad=True)
    h = x
    for _ in range(capas):
        salida = torch.tanh(nn.Linear(32, 32)(h))
        h = h + salida if residual else salida
    h.sum().backward()
    return x.grad.abs().mean().item()

gradiente_en_la_entrada(residual=False) < 1e-4    # True
gradiente_en_la_entrada(residual=True) > 1        # True
```

Sin atajos, las primeras capas casi no reciben señal. Con atajos sí. BatchNorm también ayuda, y las ResNet usan ambas cosas.

## Una ResNet

Una red residual es una entrada, varias **etapas** y una cabeza. En cada etapa el primer bloque reduce el tamaño a la mitad y duplica los canales:

```python
def crear_resnet(clases: int, canales=(16, 32, 64), bloques: int = 2) -> nn.Sequential:
    """ResNet pequeña para imágenes RGB."""
    capas = [nn.Conv2d(3, canales[0], 3, padding=1, bias=False), nn.BatchNorm2d(canales[0]), nn.ReLU()]
    entrada = canales[0]
    for i, salida in enumerate(canales):
        for j in range(bloques):
            stride = 2 if i > 0 and j == 0 else 1
            capas.append(BloqueResidual(entrada, salida, stride))
            entrada = salida
    return nn.Sequential(*capas, nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(entrada, clases))

crear_resnet(5)(torch.rand(4, 3, 64, 64)).shape    # torch.Size([4, 5])
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir un bloque residual
- [ ] Explicar cómo ayuda el atajo al gradiente
- [ ] Proyectar el atajo cuando cambian las formas
- [ ] Saber dónde va la activación final

---

[➡️ Siguiente: Convolución 1x1 y Cuello de Botella](03-convolucion-1x1.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-14](../README.md)
