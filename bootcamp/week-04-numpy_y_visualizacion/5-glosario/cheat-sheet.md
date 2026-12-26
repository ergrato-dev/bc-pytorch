# 📋 Cheat Sheet - Semana 04: NumPy, Broadcasting y Visualización

## Crear

```python
np.array([[1, 2], [3, 4]], dtype=np.float32)
np.zeros((2, 3)); np.ones(3); np.full((2, 2), 7); np.eye(3)
np.arange(0, 10, 2); np.linspace(0, 1, 5)
rng = np.random.default_rng(42); rng.normal(0, 1, (100, 3))
```

## Seleccionar

```python
a[0]; a[:, 1]; a[:, 1:2]; a[-1, ::2]
a[(a > 2) & (a < 7)]
np.where(a > 0, a, 0)
a[np.argsort(a[:, 1])]
```

## Forma

```python
a.reshape(-1, 2); a.T; a[:, None]; a.squeeze(1)
np.column_stack([x, y]); np.concatenate([a, b], axis=0)
```

## Reducir y multiplicar

```python
a.sum(axis=0)                  # por columna
a.mean(axis=1, keepdims=True)  # por fila, conserva el eje
a.argmax(axis=1)
A @ B                          # (n, k) @ (k, m) -> (n, m)
```

## Estandarizar y distancias

```python
Z = (X - X.mean(axis=0)) / X.std(axis=0)
D = np.sqrt(((Z[:, None] - Z[None]) ** 2).sum(axis=2))
```

## Graficar

```python
fig, axs = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
axs[0].hist(x, bins=20); axs[1].scatter(x, y, alpha=0.6)
axs[0].set(title="...", xlabel="... (unidad)", ylabel="...")
fig.savefig("figura.png", dpi=150)
```

---

[⬅️ Volver a Week-04](../README.md) | [📖 Glosario](glosario.md)
