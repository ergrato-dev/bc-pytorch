# Componer Módulos

> `Sequential`, `ModuleList` y bloques reutilizables.

---

## `nn.Sequential`

La `Secuencia` que escribiste en la semana 03, para módulos:

```python
modelo = nn.Sequential(
    nn.Linear(3, 32),
    nn.ReLU(),
    nn.Linear(32, 32),
    nn.ReLU(),
    nn.Linear(32, 1),
)
modelo(torch.randn(8, 3)).shape   # (8, 1)
modelo[0]                         # la primera capa
```

Úsalo cuando los datos pasan en línea recta. Si hay ramas, sumas o condiciones, escribe una clase.

## Módulos dentro de módulos

```python
class Bloque(nn.Module):
    """Capa lineal con activación."""

    def __init__(self, entradas: int, salidas: int):
        super().__init__()
        self.lineal = nn.Linear(entradas, salidas)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return torch.relu(self.lineal(x))

class Red(nn.Module):
    def __init__(self, entradas: int, ocultas: list[int], salidas: int):
        super().__init__()
        tamanos = [entradas, *ocultas]
        self.bloques = nn.Sequential(
            *[Bloque(a, b) for a, b in zip(tamanos[:-1], tamanos[1:])]
        )
        self.salida = nn.Linear(tamanos[-1], salidas)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.salida(self.bloques(x))

Red(3, [32, 16], 1)
```

![Composición de módulos](../0-assets/03-composicion-modulos.svg)

Los tamaños se encadenan: la salida de un bloque es la entrada del siguiente.

## Por qué no una lista

```python
self.capas = [nn.Linear(3, 3), nn.Linear(3, 3)]                  # ❌
self.capas = nn.ModuleList([nn.Linear(3, 3), nn.Linear(3, 3)])   # ✅
```

Una lista de Python no registra lo que contiene: `parameters()` sale vacío y la red no aprende, sin ningún error. `nn.ModuleList` sí registra, y se recorre con `for` en `forward`. Para diccionarios existe `nn.ModuleDict`.

| Contenedor | Registra | Ejecuta en orden |
|---|:---:|:---:|
| Lista de Python | No | No |
| `nn.ModuleList` | Sí | No, tú escribes el recorrido |
| `nn.Sequential` | Sí | Sí |

## Una rama: conexión residual

```python
def forward(self, x):
    return x + self.capa(x)    # entrada y salida con la misma forma
```

`Sequential` no puede expresar esta suma. Es la idea central de ResNet (semana 14) y de los Transformers.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Construir una red con `Sequential`
- [ ] Crear una red con cantidad variable de capas
- [ ] Explicar el error de guardar capas en una lista
- [ ] Decidir cuándo escribir una clase

---

[➡️ Siguiente: Parámetros e Inicialización](04-parametros-inicializacion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-07](../README.md)
