# Arrays: Forma y Tipo

> Qué es un `ndarray` y cómo crearlo.

---

## Por qué no basta una lista

Una lista guarda referencias a objetos de cualquier tipo. Un **array** guarda números del mismo tipo en un bloque de memoria, y NumPy los procesa con código compilado.

```python
import numpy as np

precios = [10, 20, 30]
precios * 2                  # [10, 20, 30, 10, 20, 30]: repite la lista

np.array(precios) * 2        # array([20, 40, 60]): multiplica cada valor
```

## Forma

```python
tabla = np.array([[1, 2, 3],
                  [4, 5, 6]])
tabla.shape   # (2, 3): 2 filas, 3 columnas
tabla.ndim    # 2 ejes
tabla.size    # 6 elementos
```

El **eje 0** recorre las filas y el **eje 1** las columnas. En este bootcamp cada fila es un ejemplo y cada columna una característica: `(ejemplos, características)`.

![Forma y ejes](../0-assets/01-forma-ejes.svg)

Cuidado con las formas `(3,)`, `(3, 1)` y `(1, 3)`: tienen los mismos datos, pero no se comportan igual al operar.

## Tipo de dato

```python
np.array([1, 2]).dtype        # int64
np.array([1, 2.5]).dtype      # float64: basta un decimal
np.array([1, 2], dtype=np.float32).dtype   # float32
```

NumPy usa `float64` por defecto; PyTorch, `float32`. En la semana 05 verás por qué importa.

Asignar un decimal a un array entero **lo trunca** sin avisar:

```python
a = np.array([1, 2, 3])
a[0] = 9.7      # a queda [9, 2, 3]
a = a.astype(float)   # copia con otro tipo
```

## Formas de crear arrays

```python
np.zeros((2, 3))          # ceros
np.ones(4)                # unos
np.full((2, 2), 7)        # un valor
np.arange(0, 10, 2)       # [0 2 4 6 8]: paso fijo, sin incluir el final
np.linspace(0, 1, 5)      # [0. 0.25 0.5 0.75 1.]: cantidad fija, incluye el final
np.eye(3)                 # identidad
```

## Azar reproducible

```python
rng = np.random.default_rng(42)
rng.normal(loc=50, scale=5, size=(100, 3))
rng.integers(0, 10, size=5)
```

Con la misma semilla obtienes los mismos números. Crea un generador al inicio y úsalo en todo el notebook.

## Cambiar la forma

```python
a = np.arange(6)
a.reshape(2, 3)      # [[0 1 2], [3 4 5]]
a.reshape(-1, 2)     # -1: NumPy calcula ese tamaño, (3, 2)
tabla.T              # transpuesta: (3, 2)
```

`reshape` conserva el orden de los elementos. No sirve para transponer.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Leer `shape`, `ndim` y `dtype`
- [ ] Decir qué representa cada eje
- [ ] Elegir entre `arange` y `linspace`
- [ ] Generar datos reproducibles

---

[➡️ Siguiente: Selección, Vistas y Copias](02-seleccion-vistas-copias.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-04](../README.md)
