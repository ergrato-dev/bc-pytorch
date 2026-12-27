# Tasas por Etapa

> Lo general se toca poco; lo nuevo, más.

---

## Un paso distinto para cada parte

La cabeza empieza de cero y necesita pasos grandes. Las primeras capas detectan bordes: casi no hay que tocarlas. Con tasas **discriminativas** cada etapa hacia atrás recibe una fracción de la siguiente:

![Tasas por etapa con factor 0.3](../0-assets/02-tasas.svg)

```python
def grupos_por_etapa(red: nn.Module, tasa: float, factor: float = 0.3) -> list[dict]:
    """Un grupo por etapa; la cabeza recibe la tasa completa."""
    etapas = [red.fc, red.layer4, red.layer3, red.layer2, red.layer1, nn.ModuleList([red.conv1, red.bn1])]
    return [
        {"params": list(etapa.parameters()), "lr": tasa * factor**i}
        for i, etapa in enumerate(etapas)
    ]

red = models.resnet18(weights=None)
grupos = grupos_por_etapa(red, tasa=1e-3)
[round(g["lr"], 7) for g in grupos]    # [0.001, 0.0003, 9e-05, 2.7e-05, 8.1e-06, 2.4e-06]
optimizador = torch.optim.AdamW(grupos, weight_decay=0.05)
```

## Comprobar que está todo

Si una capa no entra en ningún grupo, nunca se entrena y nadie avisa. Cuenta:

```python
en_grupos = sum(p.numel() for g in grupos for p in g["params"])
en_grupos == sum(p.numel() for p in red.parameters())    # True
```

Si un parámetro aparece **dos** veces, PyTorch sí da error.

## Weight decay

Como en la semana 12: solo para matrices y kernels, no para sesgos ni normalización. Se combina separando cada etapa en dos:

```python
def separar(grupo: dict, decaimiento: float) -> list[dict]:
    """Divide un grupo según lleve weight decay o no."""
    con = [p for p in grupo["params"] if p.ndim >= 2]
    sin = [p for p in grupo["params"] if p.ndim < 2]
    return [
        {"params": con, "lr": grupo["lr"], "weight_decay": decaimiento},
        {"params": sin, "lr": grupo["lr"], "weight_decay": 0.0},
    ]

completos = [g for grupo in grupos for g in separar(grupo, 0.05)]
len(completos)    # 12
```

## Con qué valores empezar

| Parte | AdamW |
|---|---|
| Cabeza | 1e-3 |
| Última etapa | 1e-4 a 3e-4 |
| Primeras etapas | 1e-5 o menos |

Son puntos de partida. Si solo puedes ajustar un número, ajusta la tasa del cuerpo: prueba 3e-5, 1e-4 y 3e-4.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Crear un grupo de parámetros por etapa
- [ ] Calcular la tasa de cada grupo
- [ ] Comprobar que no falta ningún parámetro
- [ ] Excluir la normalización del weight decay

---

[➡️ Siguiente: Calentamiento, Recorte y BatchNorm](03-calentamiento-normalizacion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-16](../README.md)
