# 📋 Cheat Sheet - Semana 12: Regularización y Normalización

## Diagnóstico

| Entrenamiento | Validación | Qué hacer |
|---|---|---|
| Mala | Mala | Más capacidad; **no** regularizar |
| Buena | Mala | Regularizar o más datos |

## Bloque típico

```python
nn.Sequential(
    nn.Linear(e, s, bias=False), nn.BatchNorm1d(s), nn.ReLU(), nn.Dropout(0.3),
    ...,
    nn.Linear(s, clases),          # salida: sin normalización ni Dropout
)
```

## Weight decay

```python
con = [p for p in modelo.parameters() if p.ndim >= 2]
sin = [p for p in modelo.parameters() if p.ndim < 2]
torch.optim.AdamW(
    [{"params": con, "weight_decay": 0.05}, {"params": sin, "weight_decay": 0.0}], lr=1e-3
)
```

## Qué cambia con el modo

| Capa | `train()` | `eval()` |
|---|---|---|
| Dropout | Apaga y multiplica por `1/(1-p)` | No hace nada |
| BatchNorm | Media del lote | Media guardada |
| LayerNorm | Media del ejemplo | Igual |

## Otras técnicas

```python
nn.CrossEntropyLoss(label_smoothing=0.1)
x = x + 0.05 * torch.randn_like(x)                 # ruido, solo en entrenamiento
torch.roll(x, shifts=(dy, dx), dims=(-2, -1))      # desplazar imágenes
```

## Ablación

1. Una diferencia por fila
2. Mismas semillas, 3 o más
3. Validación, no prueba
4. Diferencia menor que la desviación: sin evidencia

---

[⬅️ Volver a Week-12](../README.md) | [📖 Glosario](glosario.md)
