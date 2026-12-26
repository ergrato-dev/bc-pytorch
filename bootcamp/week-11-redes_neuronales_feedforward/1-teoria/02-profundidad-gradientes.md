# Profundidad y Gradientes

> Por qué las redes profundas costaban tanto y qué lo resolvió.

---

## El gradiente viaja hacia atrás

La regla de la cadena **multiplica** una derivada por cada capa. La derivada máxima de la sigmoide es 0.25. Con 10 capas:

```python
0.25 ** 10    # 9.5367431640625e-07
```

A las primeras capas les llega casi nada y no aprenden. Es el **desvanecimiento del gradiente**. ReLU tiene derivada 1 cuando está activa, y por eso ayuda tanto.

![El gradiente que llega a cada capa con sigmoide y con ReLU](../0-assets/02-gradiente-profundidad.svg)

## Medirlo

```python
def red_profunda(activacion: type[nn.Module], capas: int = 10) -> nn.Sequential:
    """Red de ancho 32 con la activación indicada."""
    torch.manual_seed(42)
    partes: list[nn.Module] = []
    for _ in range(capas):
        partes += [nn.Linear(32, 32), activacion()]
    return nn.Sequential(*partes, nn.Linear(32, 1))

def relacion(modelo: nn.Sequential) -> float:
    """Gradiente de la primera capa dividido por el de la última."""
    modelo(torch.randn(64, 32)).pow(2).mean().backward()
    return (modelo[0].weight.grad.norm() / modelo[-1].weight.grad.norm()).item()

relacion(red_profunda(nn.Sigmoid)) < 1e-6    # True
relacion(red_profunda(nn.ReLU)) > 1e-5       # True
```

ReLU mejora mucho la situación, pero no la resuelve del todo.

## Inicialización

Si los pesos son muy pequeños, la señal se apaga; si son muy grandes, explota. La inicialización **He** (o Kaiming) elige el tamaño para que la señal conserve su escala con ReLU:

```python
def iniciar_he(m: nn.Module) -> None:
    """Inicialización He para capas lineales con ReLU."""
    if isinstance(m, nn.Linear):
        nn.init.kaiming_normal_(m.weight, nonlinearity="relu")
        nn.init.zeros_(m.bias)

relacion(red_profunda(nn.ReLU).apply(iniciar_he)) > 0.1    # True
```

## Conexiones residuales

La idea que permitió entrenar redes de cientos de capas: sumar la entrada a la salida.

```python
class BloqueResidual(nn.Module):
    """x + f(x): el gradiente tiene un camino directo."""

    def __init__(self, ancho: int):
        super().__init__()
        self.f = nn.Sequential(nn.Linear(ancho, ancho), nn.ReLU(), nn.Linear(ancho, ancho))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.f(x)

BloqueResidual(32)(torch.randn(8, 32)).shape    # torch.Size([8, 32])
```

La derivada de `x + f(x)` es `1 + f'(x)`: aunque `f'` sea casi cero, el gradiente pasa. La entrada y la salida del bloque deben tener la **misma forma**. Los verás en ResNet (semana 14) y en Transformers (semana 19).

## Neuronas muertas

Una neurona ReLU que recibe siempre valores negativos entrega 0 y su gradiente es 0: no se recupera. Suele pasar con tasas muy altas. `nn.LeakyReLU` y `nn.GELU` dejan pasar algo en la parte negativa.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar el desvanecimiento del gradiente
- [ ] Medir la norma del gradiente por capa
- [ ] Elegir la inicialización
- [ ] Escribir un bloque residual

---

[➡️ Siguiente: Imágenes con un MLP](03-imagenes-planas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-11](../README.md)
