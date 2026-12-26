# De una Tabla a Tensores

> Números, categorías y valores faltantes.

---

## Una red solo recibe números

```python
tabla = pd.DataFrame({
    "precio": [10.0, 12.5, None, 30.0],
    "tipo": ["ropa", "hogar", "ropa", "juguete"],
    "demanda": ["alta", "media", "alta", "baja"],
})
```

Hay tres problemas: un valor que falta, una categoría de entrada y un objetivo en texto.

![Cada tipo de columna sigue su propio camino](../0-assets/03-tabla-a-tensores.svg)

## Valores faltantes

Un solo `nan` contamina la pérdida y, después, todos los pesos. Decide qué hacer con cada columna: eliminar la fila o rellenar. La mediana es un relleno razonable:

```python
mediana = tabla["precio"].median()
mediana    # 12.5
precio = tabla["precio"].fillna(mediana)
```

Si que falte el dato **significa algo**, agrega una columna 0/1 que lo indique.

## Categorías de entrada

Un **vocabulario** asigna un índice a cada categoría. Reserva el 0 para las desconocidas: en producción siempre llega una nueva.

```python
vocabulario = {c: i for i, c in enumerate(sorted(tabla["tipo"].unique()), start=1)}
vocabulario    # {'hogar': 1, 'juguete': 2, 'ropa': 3}

codigos = [vocabulario.get(c, 0) for c in ["ropa", "mascotas"]]
codigos        # [3, 0]
```

No le des esos índices a una capa lineal: creería que ropa es "tres veces" hogar. Conviértelos a **one-hot**, una columna por categoría:

```python
torch.nn.functional.one_hot(torch.tensor(codigos), num_classes=4)
# tensor([[0, 0, 0, 1],
#         [1, 0, 0, 0]])
```

En la semana 11 verás una opción mejor si hay muchas categorías: los embeddings.

## El objetivo

Para clasificar, índices desde 0 y en `int64`. Si las clases tienen un orden, escríbelo tú, no dejes que lo decida el alfabeto:

```python
clases = ["baja", "media", "alta"]
y = torch.tensor([clases.index(d) for d in tabla["demanda"]])
y    # tensor([2, 1, 2, 0])
```

## Todo junto

```python
class Productos(Dataset):
    """Productos de una tabla. El vocabulario y la mediana vienen de entrenamiento."""

    def __init__(self, tabla: pd.DataFrame, vocabulario: dict[str, int], mediana: float):
        precio = tabla["precio"].fillna(mediana).to_numpy()
        tipo = torch.tensor([vocabulario.get(c, 0) for c in tabla["tipo"]])
        unos = torch.nn.functional.one_hot(tipo, num_classes=len(vocabulario) + 1).float()
        self.x = torch.cat([torch.tensor(precio, dtype=torch.float32).unsqueeze(1), unos], dim=1)
        self.y = torch.tensor([clases.index(d) for d in tabla["demanda"]])

    def __len__(self) -> int:
        return len(self.y)

    def __getitem__(self, i: int) -> tuple[torch.Tensor, torch.Tensor]:
        return self.x[i], self.y[i]

datos = Productos(tabla, vocabulario, mediana)
datos[0]    # (tensor([10.,  0.,  0.,  0.,  1.]), tensor(2))
```

`vocabulario` y `mediana` llegan **desde fuera** para poder usar los mismos valores en validación, prueba y producción.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Rellenar faltantes con un valor de entrenamiento
- [ ] Codificar categorías con un vocabulario
- [ ] Manejar categorías desconocidas
- [ ] Entregar cada columna con su tipo

---

[➡️ Siguiente: Dividir sin Fugas](04-divisiones-fugas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-09](../README.md)
