# Convolución 1x1 y Cuello de Botella

> Mezclar canales sin mirar a los vecinos.

---

## Un kernel de un píxel

Parece inútil, pero recuerda que cada filtro mira **todos los canales**. Una convolución de 1x1 combina los canales de cada píxel, sin mirar a los vecinos. Es la misma capa lineal aplicada en cada posición:

```python
conv = nn.Conv2d(64, 16, 1)
lineal = nn.Linear(64, 16)
with torch.no_grad():
    lineal.weight.copy_(conv.weight[:, :, 0, 0])
    lineal.bias.copy_(conv.bias)

x = torch.rand(2, 64, 8, 8)
por_pixel = lineal(x.permute(0, 2, 3, 1)).permute(0, 3, 1, 2)
torch.allclose(conv(x), por_pixel, atol=1e-5)    # True
```

Se usa para **cambiar la cantidad de canales** a bajo costo.

## Cuello de botella

Una convolución de 3x3 con 256 canales es cara. La idea: reducir los canales, hacer la de 3x3 con pocos y volver a subir.

![Reducir, procesar y expandir](../0-assets/03-cuello-botella.svg)

```python
def parametros(modulo: nn.Module) -> int:
    return sum(p.numel() for p in modulo.parameters())

directa = nn.Sequential(
    nn.Conv2d(256, 256, 3, padding=1, bias=False),
    nn.Conv2d(256, 256, 3, padding=1, bias=False),
)
cuello = nn.Sequential(
    nn.Conv2d(256, 64, 1, bias=False),
    nn.Conv2d(64, 64, 3, padding=1, bias=False),
    nn.Conv2d(64, 256, 1, bias=False),
)
parametros(directa)    # 1179648
parametros(cuello)     # 69632
```

17 veces menos. (Para contar más fácil omitimos BatchNorm y ReLU, que en un bloque real van después de cada convolución.)

ResNet-18 y 34 usan el bloque de dos capas de 3x3. ResNet-50, 101 y 152 usan el cuello de botella: por eso ResNet-50 tiene muchas más capas que ResNet-34 y un costo parecido.

## Atención a los canales

Otra pieza que verás en MobileNetV3 y EfficientNet es **Squeeze-and-Excitation**: resume cada canal en un número, decide cuáles importan para esta imagen y los multiplica por un valor entre 0 y 1.

```python
class AtencionCanales(nn.Module):
    """Pondera cada canal según el contenido de la imagen."""

    def __init__(self, canales: int, reduccion: int = 4):
        super().__init__()
        self.pesos = nn.Sequential(
            nn.AdaptiveAvgPool2d(1),
            nn.Conv2d(canales, canales // reduccion, 1), nn.ReLU(),
            nn.Conv2d(canales // reduccion, canales, 1), nn.Sigmoid(),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x * self.pesos(x)

AtencionCanales(64)(x).shape    # torch.Size([2, 64, 8, 8])
```

## Cuándo no usarlo

Con 32 canales o menos el cuello deja muy poco espacio para la información. En redes pequeñas usa el bloque simple.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar qué hace un kernel de 1x1
- [ ] Calcular el ahorro de un cuello de botella
- [ ] Reconocer el bloque de ResNet-50
- [ ] Decir cuándo no conviene

---

[➡️ Siguiente: Convoluciones Separables](04-separables.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-14](../README.md)
