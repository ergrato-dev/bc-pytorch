# Selección, Vistas y Copias

> Elegir datos y saber si compartes memoria.

---

## Índices y slices

```python
a = np.arange(12).reshape(3, 4)
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

a[1, 2]       # 6
a[1]          # [4 5 6 7]: fila 1
a[:, 2]       # [2 6 10]: columna 2, forma (3,)
a[:, 2:3]     # misma columna, forma (3, 1)
a[:2, 1:3]    # [[1 2], [5 6]]
```

Un entero **elimina** el eje; un slice lo **conserva**.

## Máscaras booleanas

```python
a > 6                     # array de True y False, misma forma
a[a > 6]                  # [7 8 9 10 11]
a[(a > 2) & (a < 7)]      # [3 4 5 6]
(a > 6).sum()             # 5: cuántos cumplen
```

Usa `&`, `|` y `~` con paréntesis. `and` y `or` dan `ValueError` porque un array no tiene un único valor de verdad.

Para elegir filas según una columna: `a[a[:, 0] > 3]`.

## `np.where`

```python
np.where(a > 6, 1, 0)     # 1 donde se cumple, 0 donde no
```

## Índices con listas

```python
a[[0, 2]]                 # filas 0 y 2
orden = np.argsort(a[:, 1])[::-1]
a[orden]                  # filas ordenadas por la columna 1, de mayor a menor
```

`argsort` retorna **posiciones**, no valores: sirve para ordenar varias tablas con el mismo criterio.

## Vista o copia

Un slice es una **vista**: comparte memoria con el original.

```python
a = np.arange(5)
v = a[1:4]
v[0] = 99
a             # [0 99 2 3 4]: cambió el original

c = a[1:4].copy()
c[0] = -1     # a no cambia
```

![Vista y copia](../0-assets/02-vista-copia.svg)

| Operación | Resultado |
|---|---|
| `a[1:4]`, `a.T` | Vista |
| `a.reshape(...)` | Vista cuando es posible |
| `a[mascara]`, `a[[0, 2]]` | Copia |
| `a.copy()`, `a.astype(...)` | Copia |

`np.shares_memory(a, v)` te saca de dudas.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Extraer filas, columnas y bloques
- [ ] Combinar condiciones con `&` y paréntesis
- [ ] Ordenar una tabla por una columna con `argsort`
- [ ] Predecir si modificar un resultado cambia el original

---

[➡️ Siguiente: Vectorización, Ejes y Producto Matricial](03-vectorizacion-ejes.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-04](../README.md)
