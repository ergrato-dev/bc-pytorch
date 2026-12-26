# NumPy, Memoria y Reproducibilidad

> Mover datos entre bibliotecas sin sorpresas.

---

## De NumPy a PyTorch

```python
import numpy as np
import torch

a = np.array([1.0, 2.0, 3.0])       # float64
t = torch.from_numpy(a)             # comparte memoria, float64
c = torch.tensor(a)                 # copia, float64
f = torch.tensor(a, dtype=torch.float32)   # copia lista para un modelo

a[0] = 99
t[0].item(), c[0].item()    # (99.0, 1.0)
```

| Función | ¿Comparte memoria? |
|---|---|
| `torch.from_numpy(a)` | Sí |
| `torch.as_tensor(a)` | Sí, si no cambia el tipo ni el dispositivo |
| `torch.tensor(a)` | No, siempre copia |

![Memoria compartida](../0-assets/05-puente-numpy.svg)

## De PyTorch a NumPy

```python
t.numpy()                          # comparte memoria; solo en CPU y sin gradiente
t.detach().cpu().numpy()           # funciona siempre
```

`detach()` separa el tensor del cálculo de gradientes. Lo entenderás la próxima semana; por ahora, úsalo para graficar.

## Vistas y copias

Un slice de un tensor es una vista, igual que en NumPy. `x.clone()` crea una copia.

```python
x = torch.zeros(4)
v = x[:2]
v[0] = 1        # x cambia
y = x.clone()
y[1] = 5        # x no cambia
```

## Reproducibilidad

```python
SEMILLA = 42
torch.manual_seed(SEMILLA)
rng = np.random.default_rng(SEMILLA)
```

PyTorch y NumPy tienen generadores **independientes**: fijar uno no fija el otro. La misma semilla puede dar resultados distintos entre versiones de PyTorch o entre CPU y GPU; por eso el bootcamp fija también las versiones.

## Separar entrenamiento y prueba

Para saber si un método funciona, se mide con datos que no usó:

```python
n = len(X)
orden = torch.randperm(n, generator=torch.Generator().manual_seed(42))
corte = int(0.8 * n)
train, test = orden[:corte], orden[corte:]
X_train, X_test = X[train], X[test]
```

La media y la desviación para estandarizar se calculan **solo con entrenamiento** y se aplican a ambos. Usar los datos de prueba filtra información y da una medida optimista.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Decir qué conversiones comparten memoria
- [ ] Convertir un tensor a NumPy para graficar
- [ ] Copiar con `clone`
- [ ] Separar datos y estandarizar sin filtrar información

---

[➡️ Siguiente: Notebook interactivo](notebooks/05_tensores.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-05](../README.md)
