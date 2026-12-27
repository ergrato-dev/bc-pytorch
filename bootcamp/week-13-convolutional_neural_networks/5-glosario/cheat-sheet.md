# 📋 Cheat Sheet - Semana 13: Convolutional Neural Networks (CNNs)

## Formas

```python
x.shape                                  # [N, C, H, W]
torch.from_numpy(img).permute(2, 0, 1)   # [H, W, C] a [C, H, W]
x.permute(1, 2, 0)                       # para plt.imshow
```

## Tamaño de salida

```
salida = piso((entrada + 2 × padding - kernel) / stride) + 1
```

| Configuración | Efecto |
|---|---|
| `kernel 3, padding 1` | Igual tamaño |
| `kernel 3, stride 2, padding 1` | Mitad |
| `MaxPool2d(2)` | Mitad |

## Parámetros de Conv2d

```
filtros × (canales de entrada × kernel × kernel + 1)
```

## Bloque típico

```python
nn.Sequential(
    nn.Conv2d(e, s, 3, padding=1, bias=False), nn.BatchNorm2d(s), nn.ReLU(), nn.MaxPool2d(2)
)
```

## Cabeza

```python
nn.Sequential(nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(canales, clases))
```

## Campo receptivo

```python
campo, salto = 1, 1
for kernel, stride in capas:
    campo += (kernel - 1) * salto
    salto *= stride
```

## Imágenes desde carpetas

```python
preparar = v2.Compose([v2.Resize((64, 64)), v2.ToImage(), v2.ToDtype(torch.float32, scale=True)])
datasets.ImageFolder("datos/train", transform=preparar)
```

---

[⬅️ Volver a Week-13](../README.md) | [📖 Glosario](glosario.md)
