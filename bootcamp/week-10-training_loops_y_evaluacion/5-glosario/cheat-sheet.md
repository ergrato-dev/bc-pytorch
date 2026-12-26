# 📋 Cheat Sheet - Semana 10: Training Loops y Evaluación

## Entrenar una época

```python
def entrenar_epoca(modelo, cargador, criterio, optimizador) -> float:
    modelo.train()
    suma = 0.0
    for x, y in cargador:
        perdida = criterio(modelo(x), y)
        optimizador.zero_grad()
        perdida.backward()
        optimizador.step()
        suma += perdida.item() * len(y)
    return suma / len(cargador.dataset)
```

## Evaluar

```python
@torch.no_grad()
def evaluar(modelo, cargador, criterio) -> tuple[float, float]:
    modelo.eval()
    suma, aciertos = 0.0, 0
    for x, y in cargador:
        logits = modelo(x)
        suma += criterio(logits, y).item() * len(y)
        aciertos += (logits.argmax(1) == y).sum().item()
    return suma / len(cargador.dataset), aciertos / len(cargador.dataset)
```

## Métricas

```python
matriz = torch.bincount(real * C + predicha, minlength=C**2).reshape(C, C)  # filas: real
precision = matriz.diag() / matriz.sum(0).clamp(min=1)
recall = matriz.diag() / matriz.sum(1).clamp(min=1)
f1 = 2 * precision * recall / (precision + recall).clamp(min=1e-9)
```

## Mejor modelo y reanudar

```python
pesos = copy.deepcopy(modelo.state_dict())
torch.save({"epoca": e, "modelo": modelo.state_dict(), "optimizador": optimizador.state_dict()}, ruta)
```

## Leer curvas

| Entrenamiento | Validación | Diagnóstico |
|---|---|---|
| Alta | Alta | Subajuste |
| Baja | Baja | Buen ajuste |
| Baja | Sube | Sobreajuste |

## Si no aprende

1. Pérdida inicial cercana a `ln(C)`
2. Memorizar un lote
3. Gradientes distintos de `None`
4. Tres tasas
5. Mirar los datos

---

[⬅️ Volver a Week-10](../README.md) | [📖 Glosario](glosario.md)
