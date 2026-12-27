# Aumento de Imágenes

> Variaciones creíbles, y mezclas que no lo parecen.

---

## Dos recetas

Al descongelar millones de parámetros, el aumento de datos importa más. Entrenamiento varía; validación queda fija:

```python
from PIL import Image
from torchvision.transforms import v2

pesos = models.ResNet18_Weights.IMAGENET1K_V1
normalizar = [
    v2.ToImage(),
    v2.ToDtype(torch.float32, scale=True),
    v2.Normalize(pesos.transforms().mean, pesos.transforms().std),
]
para_entrenar = v2.Compose([
    v2.RandomResizedCrop(224, scale=(0.6, 1.0)),
    v2.RandomHorizontalFlip(),
    v2.ColorJitter(brightness=0.2, contrast=0.2),
    *normalizar,
])
para_validar = pesos.transforms()

foto = Image.effect_noise((320, 240), 60).convert("RGB")
torch.equal(para_validar(foto), para_validar(foto))      # True
torch.equal(para_entrenar(foto), para_entrenar(foto))    # False
```

![Variaciones válidas y no válidas](../0-assets/04-aumento.svg)

## Elegir

| Transformación | Simula | Cuidado |
|---|---|---|
| `RandomResizedCrop` | Otra distancia o encuadre | Un recorte muy chico puede dejar fuera el objeto |
| `RandomHorizontalFlip` | El otro lado | Texto, señales, manos |
| `ColorJitter` | Otra luz | Clases que se distinguen por color |
| `RandomRotation(10)` | Cámara inclinada | Un 6 y un 9, si el ángulo es grande |
| `TrivialAugmentWide` | Una variación al azar de un catálogo | No puedes excluir las que no sirven |

Dibuja 16 variaciones de **una** foto. Si no reconoces la clase en alguna, la transformación es muy fuerte.

## Mixup

Mezcla dos imágenes **y sus etiquetas** en la misma proporción. La red deja de dar respuestas extremas:

```python
def mixup(x: torch.Tensor, y: torch.Tensor, clases: int, alfa: float = 0.2):
    """Combina cada ejemplo con otro del mismo lote."""
    mezcla = torch.distributions.Beta(alfa, alfa).sample().item()
    orden = torch.randperm(len(x))
    y = nn.functional.one_hot(y, clases).float()
    return mezcla * x + (1 - mezcla) * x[orden], mezcla * y + (1 - mezcla) * y[orden]

x, y = mixup(torch.rand(4, 3, 8, 8), torch.tensor([0, 1, 2, 1]), clases=3)
x.shape, y.shape    # (torch.Size([4, 3, 8, 8]), torch.Size([4, 3]))
torch.allclose(y.sum(dim=1), torch.ones(4))    # True
```

`CrossEntropyLoss` acepta esas etiquetas con decimales sin ningún cambio. Torchvision trae `v2.MixUp` y `v2.CutMix` ya listos.

## Cuándo sobra

Si la pérdida de entrenamiento sigue alta, el modelo **subajusta**: más aumento lo empeora. Primero logra que aprenda, después agrega variaciones. Y mide cada una con una ablación.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir transformaciones distintas para entrenar y validar
- [ ] Elegir transformaciones válidas para tu dominio
- [ ] Explicar Mixup
- [ ] Saber cuándo sobra el aumento

---

[➡️ Siguiente: Evaluar, Calibrar y Entregar](05-evaluar-entregar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-16](../README.md)
