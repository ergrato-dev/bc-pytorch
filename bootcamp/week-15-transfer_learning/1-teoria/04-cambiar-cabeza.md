# Cambiar la Cabeza

> Un solo modelo listo para entrenar y desplegar.

---

## Congelar y reemplazar

Los vectores guardados son cómodos para experimentar. Para entregar necesitas **un** modelo que reciba imágenes y responda clases:

```python
def crear_modelo(clases: int) -> nn.Module:
    """ResNet-18 congelada con una cabeza nueva."""
    red = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)
    for p in red.parameters():
        p.requires_grad = False
    red.fc = nn.Linear(red.fc.in_features, clases)
    return red

red = crear_modelo(clases=3)
[nombre for nombre, p in red.named_parameters() if p.requires_grad]    # ['fc.weight', 'fc.bias']
```

El orden importa: primero congelar, después reemplazar. Las capas nuevas nacen con `requires_grad=True`.

![Solo la cabeza recibe gradiente](../0-assets/04-cabeza.svg)

## Cada familia tiene su nombre

| Modelo | Cabeza |
|---|---|
| ResNet | `red.fc` |
| MobileNet, EfficientNet | `red.classifier[-1]` |
| ConvNeXt | `red.classifier[-1]` |
| Vision Transformer | `red.heads.head` |

Imprime el modelo para comprobarlo. Reemplaza solo la última capa lineal:

```python
movil = models.mobilenet_v3_small(weights=None)
movil.classifier[-1]    # Linear(in_features=1024, out_features=1000, bias=True)
movil.classifier[-1] = nn.Linear(movil.classifier[-1].in_features, 3)
movil(torch.rand(2, 3, 224, 224)).shape    # torch.Size([2, 3])
```

## El optimizador

Pasa solo lo que se entrena. Es más claro y evita sorpresas:

```python
entrenables = [p for p in red.parameters() if p.requires_grad]
optimizador = torch.optim.AdamW(entrenables, lr=1e-3)
sum(p.numel() for p in entrenables)    # 1539
```

## BatchNorm no obedece a requires_grad

`requires_grad=False` detiene los **pesos**. Pero la media y la varianza de BatchNorm no son pesos: son buffers y cambian con cada lote en modo `train()`.

```python
antes = red.bn1.running_mean.clone()
red.train()
_ = red(torch.rand(4, 3, 224, 224))
torch.equal(antes, red.bn1.running_mean)    # False
```

Tu cuerpo "congelado" cambió. La solución es dejarlo en `eval()` durante el entrenamiento:

```python
def modo_entrenamiento(red: nn.Module) -> None:
    """Cuerpo en eval(), cabeza en train()."""
    red.eval()
    red.fc.train()
```

## Guardar

```python
estado = {"clases": ["a", "b", "c"], "pesos": red.state_dict()}
```

Guarda también los nombres de las clases en orden y el nombre de los pesos originales: definen las transformaciones que hay que aplicar.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Congelar parámetros
- [ ] Reemplazar la cabeza en distintas familias
- [ ] Mantener BatchNorm quieta
- [ ] Comprobar qué se entrena

---

[➡️ Siguiente: ¿Valió la Pena?](05-evaluar-transferencia.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-15](../README.md)
