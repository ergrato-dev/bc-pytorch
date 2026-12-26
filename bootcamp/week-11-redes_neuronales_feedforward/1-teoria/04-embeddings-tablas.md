# Embeddings para Categorías

> Vectores que se aprenden, en lugar de columnas 0/1.

---

## El problema de one-hot

Con 5 categorías, one-hot funciona bien. Con 2 000 ciudades crea 2 000 columnas casi vacías, y todas las ciudades quedan **igual de distintas** entre sí.

Un **embedding** asigna a cada categoría un vector corto de números que **se aprenden** al entrenar. Categorías que se comportan parecido terminan con vectores parecidos.

## Cómo funciona

`nn.Embedding(cantidad, dimension)` es una tabla: recibe índices y devuelve filas.

```python
torch.manual_seed(42)
embedding = nn.Embedding(4, 3)
indices = torch.tensor([2, 0, 2])
embedding(indices).shape    # torch.Size([3, 3])
torch.equal(embedding(indices)[0], embedding.weight[2])    # True
```

Equivale a una capa lineal sin sesgo sobre one-hot, pero sin crear las columnas:

```python
unos = nn.functional.one_hot(indices, num_classes=4).float()
torch.allclose(unos @ embedding.weight, embedding(indices))    # True
```

Los índices deben ser enteros (`int64`) y menores que la cantidad.

## Unir números y categorías

![Números y embeddings se unen antes de la primera capa](../0-assets/04-embeddings.svg)

```python
class ModeloTabular(nn.Module):
    """MLP con un embedding por columna categórica."""

    def __init__(self, numericas: int, categorias: list[int], dimension: int, ocultas: int, clases: int):
        super().__init__()
        self.embeddings = nn.ModuleList(
            nn.Embedding(cantidad, dimension, padding_idx=0) for cantidad in categorias
        )
        entradas = numericas + dimension * len(categorias)
        self.red = nn.Sequential(nn.Linear(entradas, ocultas), nn.ReLU(), nn.Linear(ocultas, clases))

    def forward(self, x_num: torch.Tensor, x_cat: torch.Tensor) -> torch.Tensor:
        vectores = [e(x_cat[:, j]) for j, e in enumerate(self.embeddings)]
        return self.red(torch.cat([x_num, *vectores], dim=1))

modelo = ModeloTabular(numericas=3, categorias=[6, 5], dimension=4, ocultas=32, clases=3)
modelo(torch.randn(8, 3), torch.randint(0, 5, (8, 2))).shape    # torch.Size([8, 3])
```

- Cada columna tiene **su** embedding: "Cali" y "ropa" no comparten tabla.
- `padding_idx=0` deja la fila 0 en ceros y sin entrenar. Es la fila de las categorías desconocidas: aportan "nada" en lugar de números al azar.

## ¿Qué dimensión?

Empieza con un valor entre 2 y la mitad de la cantidad de categorías, sin pasar de 50. Es un hiperparámetro más: decide con validación.

## Más adelante

Una palabra también es una categoría entre miles. Los modelos de lenguaje empiezan con esta misma capa (semana 19).

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar qué guarda `nn.Embedding`
- [ ] Relacionarlo con one-hot
- [ ] Combinar números y categorías en un modelo
- [ ] Elegir una dimensión inicial

---

[➡️ Siguiente: Dispositivo y Análisis de Errores](05-dispositivo-errores.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-11](../README.md)
