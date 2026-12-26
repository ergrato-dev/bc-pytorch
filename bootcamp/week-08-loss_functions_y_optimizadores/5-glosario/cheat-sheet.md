# 📋 Cheat Sheet - Semana 08: Loss Functions y Optimizadores

## Elegir la pérdida

| Tarea | Pérdida | Salida | Objetivo |
|---|---|---|---|
| Regresión | `nn.MSELoss()` | `(n, 1)` | `(n, 1) float32` |
| Regresión con atípicos | `nn.HuberLoss()` o `nn.L1Loss()` | `(n, 1)` | `(n, 1) float32` |
| Una clase entre C | `nn.CrossEntropyLoss()` | logits `(n, C)` | `(n,) int64` |
| Sí o no, o varias etiquetas | `nn.BCEWithLogitsLoss()` | logits `(n, k)` | `(n, k) float32` |

## Ciclo

```python
criterio = nn.CrossEntropyLoss()
optimizador = torch.optim.AdamW(modelo.parameters(), lr=1e-3)

for paso in range(pasos):
    perdida = criterio(modelo(X), y)
    optimizador.zero_grad()
    perdida.backward()
    optimizador.step()
```

## Optimizadores

```python
torch.optim.SGD(ps, lr=0.1)
torch.optim.SGD(ps, lr=0.01, momentum=0.9)
torch.optim.AdamW(ps, lr=1e-3, weight_decay=0.01)
optimizador.param_groups[0]["lr"]          # tasa actual
```

## Schedulers y recorte

```python
scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizador, T_max=epocas)
scheduler.step()                           # después de optimizador.step()
nn.utils.clip_grad_norm_(modelo.parameters(), 1.0)   # entre backward y step
```

## Predecir

```python
clase = logits.argmax(dim=1)
probabilidad = torch.softmax(logits, dim=1)
positiva = torch.sigmoid(logit) > 0.5
```

Pérdida de adivinar entre C clases: `ln(C)`. Con 3 clases, 1.10; con 10, 2.30.

---

[⬅️ Volver a Week-08](../README.md) | [📖 Glosario](glosario.md)
