# 📋 Cheat Sheet - Semana 14: CNNs Avanzadas y Arquitecturas Modernas

## Bloque residual

```python
torch.relu(self.cuerpo(x) + self.atajo(x))
```

Atajo: `nn.Identity()`, o `Conv2d(e, s, 1, stride=stride)` con BatchNorm si cambian las formas.

## Tipos de convolución

| Tipo | Código | Parámetros sin sesgo |
|---|---|---|
| Normal | `Conv2d(e, s, 3)` | `e × s × 9` |
| Puntual | `Conv2d(e, s, 1)` | `e × s` |
| En profundidad | `Conv2d(e, e, 3, groups=e)` | `e × 9` |

## Bloques

| Bloque | Orden |
|---|---|
| ResNet-18 | 3x3, 3x3 |
| Cuello de botella | 1x1 reduce, 3x3, 1x1 expande |
| Residual invertido | 1x1 expande, 3x3 en profundidad, 1x1 comprime |

## Costo

```python
sum(p.numel() for p in modelo.parameters())      # parámetros
capa.weight.numel() * salida[0, 0].numel()       # MACs de una Conv2d
```

## Latencia

1. `modelo.eval()` y `torch.inference_mode()`
2. Tres pasadas de calentamiento
3. Mediana de 20 pasadas
4. En GPU, `torch.cuda.synchronize()`

## Modelos listos

```python
from torchvision import models
models.get_model("resnet18", weights=None)
models.list_models(module=models)
```

---

[⬅️ Volver a Week-14](../README.md) | [📖 Glosario](glosario.md)
