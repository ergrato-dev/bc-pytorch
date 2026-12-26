# Transformar, Cargar y Repetir

> Transformaciones, archivos bajo demanda, workers y semillas.

---

## Transformaciones

Una función que recibe un ejemplo y devuelve otro. Se pasa al dataset para poder usar una en entrenamiento y otra en validación:

```python
class ConTransformacion(Dataset):
    """Aplica una función a las entradas de otro dataset."""

    def __init__(self, base: Dataset, transformar):
        self.base = base
        self.transformar = transformar

    def __len__(self) -> int:
        return len(self.base)

    def __getitem__(self, i: int):
        x, y = self.base[i]
        return self.transformar(x), y

base = TensorDataset(torch.ones(4, 2), torch.zeros(4))
con_ruido = ConTransformacion(base, lambda x: x + 0.1 * torch.randn_like(x))
torch.equal(con_ruido[0][0], con_ruido[0][0])    # False
```

Una transformación **aleatoria** da un ejemplo distinto cada vez. Eso es aumento de datos (semana 12), y va solo en entrenamiento.

## Archivos bajo demanda

Con miles de imágenes, guarda las **rutas** en `__init__` y abre cada archivo en `__getitem__`:

```python
def __getitem__(self, i):
    with Image.open(self.rutas[i]) as imagen:
        pixeles = np.array(imagen, dtype=np.float32) / 255
    return torch.from_numpy(pixeles), self.etiquetas[i]
```

## Ejemplos de distinto tamaño

El `DataLoader` apila los ejemplos, y para eso deben tener la misma forma. Si no la tienen, define cómo unirlos con `collate_fn`:

```python
from torch.nn.utils.rnn import pad_sequence

def rellenar(lote: list[torch.Tensor]) -> tuple[torch.Tensor, torch.Tensor]:
    """Completa con ceros y retorna también los largos reales."""
    return pad_sequence(lote, batch_first=True), torch.tensor([len(x) for x in lote])

compras = [torch.tensor([1, 2, 3]), torch.tensor([4])]
next(iter(DataLoader(compras, batch_size=2, collate_fn=rellenar)))
# (tensor([[1, 2, 3], [4, 0, 0]]), tensor([3, 1]))
```

## Preparar lotes en paralelo

![Con workers, los lotes se preparan mientras el modelo entrena](../0-assets/05-workers.svg)

`num_workers=2` usa dos procesos que preparan lotes mientras el modelo trabaja. Ayuda si `__getitem__` es lento: abrir imágenes, por ejemplo. Con tensores en memoria, el costo de los procesos supera la ganancia. Mide antes de decidir.

Con GPU, `pin_memory=True` acelera la copia. En CPU no aporta.

> En Docker, los workers comparten memoria por `/dev/shm`, que por defecto tiene 64 MB. Si ves `bus error`, usa `num_workers=0` o agrega `shm_size: 1gb` al servicio en `docker-compose.yml`.

## Repetir el mismo orden

```python
def orden(semilla: int) -> list[int]:
    g = torch.Generator().manual_seed(semilla)
    cargador = DataLoader(torch.arange(6), batch_size=6, shuffle=True, generator=g)
    return next(iter(cargador)).tolist()

orden(42) == orden(42)    # True
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Pasar una transformación a un dataset
- [ ] Cargar archivos solo al pedirlos
- [ ] Unir ejemplos de distinto tamaño
- [ ] Repetir el orden de los lotes

---

[➡️ Siguiente: Notebook interactivo](notebooks/09_datasets_dataloaders.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-09](../README.md)
