# La Clase Dataset

> Una forma única de pedir un ejemplo.

---

## El problema

Hasta ahora pasabas todos los datos de una vez: `modelo(X)`. Con un millón de fotos no caben en memoria, y cada proyecto guarda los datos a su manera. PyTorch separa el problema en dos piezas:

![Del archivo al lote: qué hace cada pieza](../0-assets/01-dataset-dataloader.svg)

- **`Dataset`** sabe cuántos ejemplos hay y cómo obtener **uno**.
- **`DataLoader`** los agrupa en lotes, los mezcla y los reparte.

## Un Dataset propio

Hereda de `Dataset` y define dos métodos:

```python
class Ventas(Dataset):
    """Precio y publicidad como entradas; ganancia como objetivo."""

    def __init__(self, entradas: torch.Tensor, ganancias: torch.Tensor):
        if len(entradas) != len(ganancias):
            raise ValueError("Entradas y ganancias deben tener la misma cantidad de filas")
        self.entradas = entradas
        self.ganancias = ganancias

    def __len__(self) -> int:
        return len(self.entradas)

    def __getitem__(self, i: int) -> tuple[torch.Tensor, torch.Tensor]:
        return self.entradas[i], self.ganancias[i]

datos = Ventas(torch.randn(100, 2), torch.randn(100, 1))
len(datos)           # 100
x, y = datos[0]
x.shape, y.shape     # (torch.Size([2]), torch.Size([1]))
```

Son los mismos métodos especiales de la semana 03. Por eso funcionan `len(datos)` y `datos[0]`.

> `__getitem__` devuelve **un ejemplo, sin dimensión de lote**. El `DataLoader` la agrega.

## Cuando ya tienes tensores

No escribas una clase. `TensorDataset` hace exactamente lo anterior:

```python
datos = TensorDataset(torch.randn(100, 2), torch.randn(100, 1))
len(datos[0])    # 2
```

Escribe tu propia clase si hay que leer archivos, convertir tipos o transformar cada ejemplo.

## Dónde va cada cosa

| `__init__` (una vez) | `__getitem__` (por cada ejemplo) |
|---|---|
| Leer el CSV o la lista de archivos | Abrir **una** imagen |
| Validar columnas y tamaños | Convertir a tensor |
| Guardar estadísticas y vocabularios | Aplicar la transformación |

`__getitem__` se ejecuta miles de veces: debe ser rápido.

## Prueba antes de entrenar

```python
x, y = datos[0]
assert x.dtype == torch.float32
assert not torch.isnan(x).any()
x, y = datos[len(datos) - 1]    # el último también debe funcionar
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir `__len__` y `__getitem__`
- [ ] Usar `TensorDataset` cuando basta
- [ ] Decidir qué va en `__init__` y qué en `__getitem__`
- [ ] Probar un dataset antes de entrenar

---

[➡️ Siguiente: DataLoader y Lotes](02-dataloader.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-09](../README.md)
