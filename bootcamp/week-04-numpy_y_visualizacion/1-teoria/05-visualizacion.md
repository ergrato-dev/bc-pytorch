# Visualización con Matplotlib

> Elegir el gráfico y rotularlo.

---

## Figura y ejes

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot([1, 2, 3], [10, 7, 5], marker="o")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas (miles de pesos)")
ax.set_title("Las ventas bajan cada mes")
plt.show()
```

- **Figure** (`fig`): el lienzo completo.
- **Axes** (`ax`): un gráfico con sus ejes. `plt.subplots(1, 2)` crea dos.

Usa los métodos de `ax`: con varios gráficos, queda claro en cuál dibujas.

## Qué gráfico usar

| Pregunta | Gráfico | Método |
|---|---|---|
| ¿Cómo cambia en el tiempo? | Líneas | `ax.plot` |
| ¿Cómo se comparan categorías? | Barras | `ax.bar`, `ax.barh` |
| ¿Cómo se distribuye? | Histograma | `ax.hist` |
| ¿Se relacionan dos variables? | Dispersión | `ax.scatter` |
| ¿Qué valores tiene una matriz? | Mapa de calor | `ax.imshow` |

![Elegir un gráfico](../0-assets/05-elegir-grafico.svg)

## Varios gráficos

```python
rng = np.random.default_rng(0)
x = rng.normal(50, 10, 200)
y = 2 * x + rng.normal(0, 15, 200)

fig, (izq, der) = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
izq.hist(x, bins=20)
izq.set(title="Distribución de x", xlabel="x", ylabel="Cantidad")
der.scatter(x, y, s=12, alpha=0.6)
der.set(title="y crece con x", xlabel="x", ylabel="y")
fig.savefig("analisis.png", dpi=150)
```

## Buenas prácticas

- Rotula los ejes con **unidad**.
- El título dice la conclusión, no el tipo de gráfico.
- Las barras empiezan en 0. Si cortas el eje, exageras diferencias.
- No dependas solo del color: usa también marcadores, etiquetas o posición.
- Para matrices, agrega `fig.colorbar`. Usa `viridis` para magnitudes y `coolwarm` con `vmin=-1, vmax=1` para correlaciones.

## Correlación

```python
np.corrcoef(x, y)[0, 1]    # entre -1 y 1
```

Mide relación **lineal**. No prueba causa, y puede ser casi 0 aunque exista una relación curva: mira siempre la dispersión.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Distinguir `fig` de `ax`
- [ ] Elegir gráfico según la pregunta
- [ ] Rotular ejes con unidades
- [ ] Explicar qué no dice una correlación

---

[➡️ Siguiente: Notebook interactivo](notebooks/04_numpy_visualizacion.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-04](../README.md)
