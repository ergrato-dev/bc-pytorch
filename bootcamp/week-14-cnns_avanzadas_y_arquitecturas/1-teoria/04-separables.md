# Convoluciones Separables

> Separar "dónde" de "qué" para gastar menos.

---

## Dos trabajos en uno

Una convolución normal hace dos cosas a la vez: busca patrones en el espacio y mezcla canales. La versión **separable en profundidad** las divide:

1. **En profundidad** (*depthwise*): un kernel de 3x3 por canal, cada uno mira solo el suyo.
2. **Puntual** (*pointwise*): una convolución de 1x1 mezcla los canales.

![Un kernel por canal y después una mezcla de 1x1](../0-assets/04-separable.svg)

```python
def parametros(modulo: nn.Module) -> int:
    return sum(p.numel() for p in modulo.parameters())

normal = nn.Conv2d(64, 128, 3, padding=1, bias=False)
separable = nn.Sequential(
    nn.Conv2d(64, 64, 3, padding=1, groups=64, bias=False),    # en profundidad
    nn.Conv2d(64, 128, 1, bias=False),                         # puntual
)
parametros(normal)       # 73728
parametros(separable)    # 8768
```

Con kernels de 3x3 y muchos canales el ahorro se acerca a 9 veces.

## El argumento groups

`groups` divide los canales en grupos que no se mezclan:

| `groups` | Qué hace |
|---|---|
| 1 | Convolución normal |
| 4 | Cuatro convoluciones independientes |
| igual a los canales | En profundidad |

```python
nn.Conv2d(64, 64, 3).weight.shape               # torch.Size([64, 64, 3, 3])
nn.Conv2d(64, 64, 3, groups=64).weight.shape    # torch.Size([64, 1, 3, 3])
```

## Residual invertido

Es el bloque de MobileNetV2 y V3. Al revés que el cuello de botella, **primero expande**: la parte en profundidad es tan barata que conviene darle muchos canales.

```python
class ResidualInvertido(nn.Module):
    """Expandir, filtrar por canal y volver a comprimir."""

    def __init__(self, canales: int, expansion: int = 4):
        super().__init__()
        ancho = canales * expansion
        self.cuerpo = nn.Sequential(
            nn.Conv2d(canales, ancho, 1, bias=False), nn.BatchNorm2d(ancho), nn.ReLU6(),
            nn.Conv2d(ancho, ancho, 3, padding=1, groups=ancho, bias=False), nn.BatchNorm2d(ancho), nn.ReLU6(),
            nn.Conv2d(ancho, canales, 1, bias=False), nn.BatchNorm2d(canales),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.cuerpo(x)

ResidualInvertido(32)(torch.rand(2, 32, 16, 16)).shape    # torch.Size([2, 32, 16, 16])
```

No lleva activación al final: con pocos canales, una ReLU borraría información.

ConvNeXt usa piezas parecidas: kernel en profundidad de 7x7, expansión de 4 y LayerNorm.

## El precio

La separable tiene menos capacidad que la normal del mismo ancho. Y su ahorro en operaciones no siempre se convierte en velocidad: la siguiente lección lo mide.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar los dos pasos de una convolución separable
- [ ] Usar `groups`
- [ ] Calcular el ahorro
- [ ] Reconocer un bloque residual invertido

---

[➡️ Siguiente: Comparar Arquitecturas](05-comparar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-14](../README.md)
