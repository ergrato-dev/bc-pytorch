# 📋 Cheat Sheet - Semana 15: Transfer Learning

## Cargar

```python
pesos = models.ResNet18_Weights.IMAGENET1K_V1    # versión fija
red = models.resnet18(weights=pesos).eval()
preparar = pesos.transforms()                    # 224x224, media de ImageNet
```

## Extractor

```python
red.fc = nn.Identity()
with torch.inference_mode():
    z = red(x)                                   # [N, 512]
```

## Congelar y cambiar la cabeza

```python
for p in red.parameters():
    p.requires_grad = False
red.fc = nn.Linear(red.fc.in_features, clases)   # después de congelar
optimizador = torch.optim.AdamW(red.fc.parameters(), lr=1e-3)
```

| Familia | Cabeza |
|---|---|
| ResNet | `fc` |
| MobileNet, EfficientNet, ConvNeXt | `classifier[-1]` |
| ViT | `heads.head` |

## Entrenar la cabeza

```python
red.eval()        # BatchNorm quieta
red.fc.train()
```

## Similitud coseno

```python
z = nn.functional.normalize(z, dim=1)
similitud = z @ z.T
```

## Comparar

1. Clase mayoritaria
2. Red desde cero
3. Curva de datos con varias muestras
4. Fotos repetidas entre particiones

---

[⬅️ Volver a Week-15](../README.md) | [📖 Glosario](glosario.md)
