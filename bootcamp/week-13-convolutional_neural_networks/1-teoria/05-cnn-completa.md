# Una CNN Completa

> Bloques, entrenamiento y qué mirar cuando falla.

---

## El patrón

El tamaño baja y los canales suben: menos detalle de **dónde**, más detalle de **qué**.

![Baja el tamaño y suben los canales](../0-assets/05-cnn-completa.svg)

```python
def bloque(entrada: int, salida: int) -> nn.Sequential:
    """Convolución, normalización, activación y reducción a la mitad."""
    return nn.Sequential(
        nn.Conv2d(entrada, salida, 3, padding=1, bias=False),
        nn.BatchNorm2d(salida),
        nn.ReLU(),
        nn.MaxPool2d(2),
    )


def crear_cnn(clases: int, canales: tuple[int, ...] = (16, 32, 64)) -> nn.Sequential:
    """CNN pequeña para imágenes RGB."""
    entradas = (3, *canales[:-1])
    bloques = [bloque(e, s) for e, s in zip(entradas, canales)]
    return nn.Sequential(*bloques, nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(canales[-1], clases))


cnn = crear_cnn(3)
cnn(torch.rand(8, 3, 32, 32)).shape    # torch.Size([8, 3])
sum(p.numel() for p in cnn.parameters())    # 23891
```

`bias=False` porque BatchNorm ya tiene su desplazamiento. `BatchNorm2d` guarda una media por canal.

## Ver las formas

```python
x = torch.rand(1, 3, 32, 32)
for capa in cnn:
    x = capa(x)
    print(type(capa).__name__, tuple(x.shape))
```

| Capa | Forma |
|---|---|
| Bloque 1 | `(1, 16, 16, 16)` |
| Bloque 2 | `(1, 32, 8, 8)` |
| Bloque 3 | `(1, 64, 4, 4)` |
| Promedio global | `(1, 64, 1, 1)` |
| Flatten | `(1, 64)` |
| Lineal | `(1, 3)` |

## Entrenar

Nada cambia: el entrenador de la semana 10 sirve igual. La salida son logits y la pérdida es `CrossEntropyLoss`. El aumento de datos de la semana 12 tiene ahora herramientas propias:

```python
from torchvision.transforms import v2

aumentar = v2.Compose([
    v2.RandomHorizontalFlip(),
    v2.RandomCrop(32, padding=4),
    v2.ColorJitter(brightness=0.2),
])
aumentar(torch.rand(3, 32, 32)).shape    # torch.Size([3, 32, 32])
```

## Comparar con justicia

Entrena también una red lineal con las mismas particiones, épocas y semillas. Si la CNN no la supera, sospecha: datos demasiado fáciles, clases que se distinguen solo por el color de fondo, o un error.

## Cuando no aprende

1. Dibuja un lote **después** de las transformaciones, con su etiqueta.
2. Comprueba que memoriza un lote de 8 imágenes.
3. Revisa que el campo receptivo cubra el objeto.
4. Mira las imágenes en las que falla. Suelen tener algo en común.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir una CNN de tres bloques
- [ ] Seguir las formas capa por capa
- [ ] Comparar con una línea base justa
- [ ] Listar qué revisar cuando no aprende

---

[➡️ Siguiente: Notebook interactivo](notebooks/13_redes_convolucionales.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-13](../README.md)
