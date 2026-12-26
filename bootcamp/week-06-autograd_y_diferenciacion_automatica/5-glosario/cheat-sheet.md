# 📋 Cheat Sheet - Semana 06: Autograd y Diferenciación Automática

## Gradientes

```python
w = torch.zeros(3, requires_grad=True)
perdida = ((X @ w - y) ** 2).mean()   # escalar
perdida.backward()
w.grad                                # misma forma que w
w.grad = None                         # limpiar
```

## Ciclo de entrenamiento

```python
for paso in range(pasos):
    perdida = ((X @ w + b - y) ** 2).mean()
    perdida.backward()
    with torch.no_grad():
        w -= tasa * w.grad
        b -= tasa * b.grad
    w.grad = None
    b.grad = None
    historial.append(perdida.item())
```

## Controlar el registro

```python
with torch.no_grad(): ...         # evaluar o actualizar
with torch.inference_mode(): ...  # solo predecir
x.detach(); perdida.item()
w.requires_grad_(False)           # congelar
```

## Diagnóstico

| Síntoma | Causa probable |
|---|---|
| `w.grad` es `None` | Falta `backward()`, o `w` ya no es hoja |
| Pérdida `nan` o `inf` | Tasa muy alta o datos sin estandarizar |
| Pérdida casi constante | Tasa muy baja |
| Pérdida inestable sin razón | Gradientes sin limpiar |
| `only for scalar outputs` | Falta `.mean()` o `.sum()` |
| `backward through the graph a second time` | Recalcula la predicción en cada paso |

---

[⬅️ Volver a Week-06](../README.md) | [📖 Glosario](glosario.md)
