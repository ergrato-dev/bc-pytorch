# Schedulers y Recorte de Gradiente

> Cambiar la tasa durante el entrenamiento y evitar pasos explosivos.

---

## Por qué cambiar la tasa

Al principio conviene avanzar rápido; al final, dar pasos pequeños para asentarse en el mínimo. Un **scheduler** modifica la tasa del optimizador siguiendo un plan.

```python
modelo = nn.Linear(3, 1)
optimizador = torch.optim.SGD(modelo.parameters(), lr=0.1)
scheduler = torch.optim.lr_scheduler.StepLR(optimizador, step_size=2, gamma=0.1)

tasas = []
for epoca in range(6):
    tasas.append(optimizador.param_groups[0]["lr"])
    optimizador.step()      # aquí va el entrenamiento de la época
    scheduler.step()

[round(t, 4) for t in tasas]    # [0.1, 0.1, 0.01, 0.01, 0.001, 0.001]
```

`scheduler.step()` va **después** de `optimizador.step()`. Al revés te saltas la primera tasa.

![Tasa por época con StepLR y con calentamiento más coseno](../0-assets/05-schedulers.svg)

## Opciones comunes

| Scheduler | Qué hace |
|---|---|
| `StepLR` | Multiplica por `gamma` cada `step_size` |
| `CosineAnnealingLR` | Baja suavemente hasta casi 0 en `T_max` pasos |
| `ReduceLROnPlateau` | Baja cuando la pérdida de validación deja de mejorar |
| `LinearLR` | Sube o baja en línea recta; sirve de calentamiento |

`ReduceLROnPlateau` es distinto: necesita el valor que vigila, `scheduler.step(perdida_validacion)`.

## Calentamiento

Empezar con una tasa baja y subirla evita pasos bruscos cuando los pesos aún son aleatorios. Se combina con `SequentialLR`. Es habitual en Transformers (semana 19).

## Recorte de gradiente

Un lote raro puede producir un gradiente enorme y arruinar los pesos. `clip_grad_norm_` limita la norma total sin cambiar la dirección:

```python
perdida = (modelo(torch.full((4, 3), 1000.0)) ** 2).mean()
optimizador.zero_grad()
perdida.backward()
nn.utils.clip_grad_norm_(modelo.parameters(), max_norm=1.0)
norma = torch.cat([p.grad.flatten() for p in modelo.parameters()]).norm()
round(norma.item(), 3)    # 1.0
optimizador.step()
```

Va **entre** `backward()` y `step()`.

## Orden recomendado

Primero encuentra una buena tasa fija. Agrega un scheduler después, y solo si la pérdida se estanca u oscila al final.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar por qué se reduce la tasa
- [ ] Llamar a `step` del scheduler en el lugar correcto
- [ ] Elegir entre escalones, coseno y meseta
- [ ] Recortar gradientes

---

[➡️ Siguiente: Notebook interactivo](notebooks/08_perdidas_optimizadores.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-08](../README.md)
