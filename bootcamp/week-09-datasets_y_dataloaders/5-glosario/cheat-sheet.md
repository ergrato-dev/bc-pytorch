# 📋 Cheat Sheet - Semana 09: Datasets y DataLoaders

## Dataset

```python
class Datos(Dataset):
    def __init__(self, x: torch.Tensor, y: torch.Tensor):
        self.x, self.y = x, y

    def __len__(self) -> int:
        return len(self.y)

    def __getitem__(self, i: int):
        return self.x[i], self.y[i]      # un ejemplo, sin dimensión de lote

TensorDataset(X, y)                      # si ya tienes tensores
```

## DataLoader

```python
DataLoader(train, batch_size=32, shuffle=True)
DataLoader(val, batch_size=256)
DataLoader(train, 32, shuffle=True, drop_last=True, num_workers=2)
x, y = next(iter(cargador))              # mirar un lote
```

## Dividir

```python
random_split(datos, [0.7, 0.15, 0.15], generator=torch.Generator().manual_seed(42))
train_test_split(tabla, test_size=0.3, stratify=tabla["clase"], random_state=42)
```

## Orden sin fugas

1. Quitar duplicados
2. Dividir
3. Calcular medianas, medias y vocabularios con entrenamiento
4. Aplicarlos a las tres partes

## De pandas a tensores

```python
torch.tensor(tabla[numericas].to_numpy(), dtype=torch.float32)
torch.tensor([vocabulario.get(c, 0) for c in tabla["tipo"]])     # 0: desconocida
torch.tensor([clases.index(c) for c in tabla["clase"]])          # int64
```

Lotes por época: `ceil(ejemplos / tamaño)`.

---

[⬅️ Volver a Week-09](../README.md) | [📖 Glosario](glosario.md)
