# Weight Decay

> Preferir pesos pequeños.

---

## La idea

Para pasar exactamente por cada punto con ruido, una red necesita cambios bruscos, y para eso necesita pesos grandes. Si los pesos se mantienen pequeños, la función es más suave.

![La misma red sin y con weight decay](../0-assets/02-weight-decay.svg)

En cada paso, además de seguir el gradiente, AdamW encoge un poco los pesos:

```
peso = peso - tasa * weight_decay * peso - paso_de_Adam
```

```python
peso = nn.Parameter(torch.tensor([10.0]))
optimizador = torch.optim.AdamW([peso], lr=0.1, weight_decay=0.5)
peso.grad = torch.zeros(1)      # sin gradiente: solo actúa el decaimiento
optimizador.step()
peso.data    # tensor([9.5000])
```

Se resta `0.1 * 0.5 * 10 = 0.5`. Un peso sobrevive solo si el gradiente lo **defiende** en cada paso, es decir, si es útil.

## Relación con L2

La regularización **L2** suma `λ * suma(pesos²)` a la pérdida. Con SGD es equivalente a weight decay. Con Adam no, porque el término pasa por el ajuste por parámetro. Por eso existe AdamW (semana 08).

## Qué parámetros no deben decaer

- **Sesgos**: solo desplazan la salida; encogerlos no evita el sobreajuste.
- **Escalas de las capas de normalización**: su valor natural es 1, no 0.

Una regla práctica: decaen los tensores de 2 o más dimensiones.

```python
def grupos(modelo: nn.Module, decaimiento: float) -> list[dict]:
    """Weight decay solo para matrices de pesos."""
    con = [p for p in modelo.parameters() if p.ndim >= 2]
    sin = [p for p in modelo.parameters() if p.ndim < 2]
    return [{"params": con, "weight_decay": decaimiento}, {"params": sin, "weight_decay": 0.0}]

modelo = nn.Sequential(nn.Linear(10, 32), nn.LayerNorm(32), nn.ReLU(), nn.Linear(32, 3))
optimizador = torch.optim.AdamW(grupos(modelo, 0.05), lr=1e-3)
[len(g["params"]) for g in optimizador.param_groups]    # [2, 4]
```

Los 2 son las matrices de las capas lineales. Los 4 son dos sesgos, y la escala y el desplazamiento de LayerNorm.

## Qué valor usar

`AdamW` usa 0.01 si no dices nada. Prueba 0.01, 0.1 y 1.0, en escala logarítmica. Recuerda que el efecto real es `tasa * weight_decay`: si cambias la tasa, cambia también el decaimiento.

Si es demasiado alto, los pesos se acercan a cero y el modelo subajusta.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar por qué los pesos pequeños dan funciones más suaves
- [ ] Calcular un paso con decaimiento
- [ ] Separar parámetros con y sin decaimiento
- [ ] Elegir un valor inicial

---

[➡️ Siguiente: Dropout](03-dropout.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-12](../README.md)
