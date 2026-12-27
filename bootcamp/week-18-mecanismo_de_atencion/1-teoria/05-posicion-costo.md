# Posición, Costo e Interpretación

> Lo que la atención no sabe y lo que sus pesos no dicen.

---

## La atención no ve el orden

Es una mezcla ponderada, y una suma da lo mismo en cualquier orden. Si cambias el orden de entrada, la salida cambia de orden y nada más:

```python
torch.manual_seed(42)
capa = nn.MultiheadAttention(16, 2, batch_first=True)
x = torch.rand(1, 5, 16)
orden = torch.tensor([4, 2, 0, 1, 3])
normal = capa(x, x, x)[0]
mezclado = capa(x[:, orden], x[:, orden], x[:, orden])[0]
torch.allclose(normal[:, orden], mezclado, atol=1e-6)    # True
```

Para ella, "el perro mordió al hombre" y "el hombre mordió al perro" son lo mismo.

## Sumar la posición

La solución es que cada vector diga **dónde** está. Se suma un embedding de posición al de la palabra:

```python
class Entrada(nn.Module):
    """Embedding de palabra más embedding de posición."""

    def __init__(self, vocabulario: int, dim: int, largo_max: int):
        super().__init__()
        self.palabra = nn.Embedding(vocabulario, dim)
        self.posicion = nn.Embedding(largo_max, dim)
        for tabla in (self.palabra, self.posicion):
            nn.init.normal_(tabla.weight, std=0.1)

    def forward(self, ids: torch.Tensor) -> torch.Tensor:
        return self.palabra(ids) + self.posicion(torch.arange(ids.shape[1], device=ids.device))

Entrada(100, 32, largo_max=50)(torch.randint(0, 100, (4, 12))).shape    # torch.Size([4, 12, 32])
```

![A cada palabra se le suma un vector que indica su lugar](../0-assets/05-posicion.svg)

Hay otras formas (senos y cosenos fijos, posiciones rotatorias). La aprendida es la más simple, y tiene un límite: no sirve para textos más largos que `largo_max`.

## El costo

Cada paso mira a todos: la matriz de pesos tiene `T × T` elementos. El doble de largo cuesta cuatro veces más:

```python
[t * t for t in (100, 200, 400)]    # [10000, 40000, 160000]
```

A cambio, todos los pasos se calculan **a la vez**. La GRU tiene que esperar al paso anterior.

| | GRU | Autoatención |
|---|---|---|
| Distancia entre dos pasos | Hasta `T` | 1 |
| Cálculo en paralelo | No | Sí |
| Memoria | Crece con `T` | Crece con `T²` |
| Conoce el orden | Sí | Solo si se lo das |

## Leer los pesos con cuidado

Un mapa de pesos muestra **de dónde** tomó información una capa. No demuestra por qué el modelo decidió. Hay tres razones:

1. Lo que se mezcla son **estados**, que ya contienen información de otras palabras.
2. Dos modelos con el mismo acierto pueden repartir los pesos de forma opuesta.
3. Quitar la palabra más mirada a veces no cambia la respuesta.

Úsalo para formular una hipótesis. Para comprobarla, cambia la entrada y mira qué pasa.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Demostrar que la atención no conoce el orden
- [ ] Sumar un embedding de posición
- [ ] Comparar el costo de la atención con el de una GRU
- [ ] Explicar por qué los pesos no son una explicación

---

[➡️ Siguiente: Notebook interactivo](notebooks/18_atencion.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-18](../README.md)
