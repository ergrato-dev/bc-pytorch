# Vectorización, Ejes y Producto Matricial

> Operar sobre todo el array sin bucles.

---

## Operaciones elemento a elemento

```python
precio = np.array([10.0, 20.0, 30.0])
cantidad = np.array([5, 2, 1])
precio * cantidad          # [50. 40. 30.]
np.sqrt(precio), np.exp(cantidad), np.log(precio)
```

**Vectorizar** es escribir la operación sobre arrays completos. El bucle sigue existiendo, pero en código compilado. En arrays grandes suele ser decenas de veces más rápido; mídelo con `%timeit`.

## Reducir por un eje

```python
m = np.array([[1, 2, 3],
              [4, 5, 6]])
m.sum()             # 21
m.sum(axis=0)       # [5 7 9]: una suma por columna
m.sum(axis=1)       # [ 6 15]: una suma por fila
```

Regla: **el eje que indicas desaparece**. De `(2, 3)`, `axis=0` deja `(3,)` y `axis=1` deja `(2,)`.

![Reducción por ejes](../0-assets/03-reduccion-ejes.svg)

Igual funcionan `mean`, `std`, `min`, `max` y `argmax`, que retorna la **posición** del máximo.

```python
m.mean(axis=1, keepdims=True)    # forma (2, 1): conserva el eje con tamaño 1
```

`keepdims=True` prepara el resultado para el broadcasting de la próxima lección.

## Producto punto y producto matricial

El producto punto multiplica por pares y suma:

```python
pesos = np.array([0.5, 0.3, 0.2])
notas = np.array([4.0, 3.0, 5.0])
pesos @ notas     # 0.5*4 + 0.3*3 + 0.2*5 = 3.9
```

Con matrices, `A @ B` hace un producto punto entre cada fila de `A` y cada columna de `B`:

```python
X = np.array([[4.0, 3.0, 5.0],
              [2.0, 5.0, 4.0]])      # 2 estudiantes, 3 notas
X @ pesos                            # [3.9 3.3]
```

Formas: `(n, k) @ (k, m)` da `(n, m)`. Los tamaños internos deben coincidir.

> `*` multiplica elemento a elemento. `@` es el producto matricial. Confundirlos es un error frecuente.

Una capa lineal de una red neuronal es `X @ W + b`: un producto matricial y un broadcasting.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Reemplazar un bucle por una operación vectorizada
- [ ] Predecir la forma después de reducir un eje
- [ ] Distinguir `*` de `@`
- [ ] Comprobar si dos formas permiten `@`

---

[➡️ Siguiente: Broadcasting](04-broadcasting.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-04](../README.md)
