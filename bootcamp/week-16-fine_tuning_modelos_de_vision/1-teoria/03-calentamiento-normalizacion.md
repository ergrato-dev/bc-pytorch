# Calentamiento, Recorte y BatchNorm

> Empezar despacio para no romper nada.

---

## Calentamiento

Los primeros pasos son los más peligrosos: la cabeza es nueva y las estadísticas de AdamW apenas se forman. El **calentamiento** (*warmup*) sube la tasa poco a poco. Después baja con forma de coseno:

![Sube durante el calentamiento y luego baja](../0-assets/03-calentamiento.svg)

```python
import math

def factor(paso: int, calentamiento: int, total: int) -> float:
    """Multiplicador de la tasa: sube lineal y baja con coseno."""
    if paso < calentamiento:
        return (paso + 1) / calentamiento
    avance = (paso - calentamiento) / max(1, total - calentamiento)
    return 0.5 * (1 + math.cos(math.pi * avance))

[round(factor(p, 10, 100), 2) for p in (0, 4, 9, 55, 99)]    # [0.1, 0.5, 1.0, 0.5, 0.0]
```

`LambdaLR` aplica ese factor a **cada grupo**, así que las proporciones entre etapas se conservan:

```python
red = nn.Sequential(nn.Linear(4, 4), nn.Linear(4, 2))
optimizador = torch.optim.AdamW([
    {"params": red[0].parameters(), "lr": 1e-4},
    {"params": red[1].parameters(), "lr": 1e-3},
])
programa = torch.optim.lr_scheduler.LambdaLR(optimizador, lambda p: factor(p, 10, 100))
[round(g["lr"], 6) for g in optimizador.param_groups]    # [1e-05, 0.0001]
```

Llama a `programa.step()` después de **cada lote**, no de cada época. Un calentamiento de 5% a 10% de los pasos suele bastar.

## Recortar el gradiente

Si un lote raro produce un gradiente enorme, un solo paso puede dañar el modelo. El recorte limita su tamaño sin cambiar la dirección:

```python
red(torch.randn(8, 4) * 1000).pow(2).mean().backward()
antes = nn.utils.clip_grad_norm_(red.parameters(), max_norm=1.0)    # retorna la norma original
antes > 1    # tensor(True)
norma = torch.stack([p.grad.norm() for p in red.parameters()]).norm()
torch.isclose(norma, torch.tensor(1.0), atol=1e-3)    # tensor(True)
```

Va **entre** `backward()` y `optimizador.step()`. Registra la norma original: si crece sin parar, la tasa es muy alta.

## BatchNorm

Con el cuerpo en `train()`, BatchNorm usa la media de tu lote y mueve los promedios que aprendió con ImageNet. Con lotes pequeños esa media es ruido.

| Situación | Qué hacer |
|---|---|
| Lotes de menos de 16, o pocas imágenes | Deja BatchNorm en `eval()` |
| Muchos datos distintos a ImageNet, lotes de 32 o más | Prueba `train()` |

```python
def congelar_batchnorm(red: nn.Module) -> None:
    """Se llama después de cada red.train()."""
    for m in red.modules():
        if isinstance(m, nn.BatchNorm2d):
            m.eval()

red = models.resnet18(weights=None).train()
congelar_batchnorm(red)
red.training, red.bn1.training    # (True, False)
```

ConvNeXt y los Transformers usan LayerNorm y no tienen este problema.

## Si el arranque es inestable

1. ¿Las imágenes están normalizadas con los valores de ImageNet?
2. ¿La tasa del cuerpo es 10 veces menor que la de la cabeza?
3. ¿Hay calentamiento?
4. ¿BatchNorm está quieta?

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Programar calentamiento y descenso coseno
- [ ] Recortar el gradiente en el lugar correcto
- [ ] Decidir qué hacer con BatchNorm
- [ ] Diagnosticar un arranque inestable

---

[➡️ Siguiente: Aumento de Imágenes](04-aumento-imagenes.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-16](../README.md)
