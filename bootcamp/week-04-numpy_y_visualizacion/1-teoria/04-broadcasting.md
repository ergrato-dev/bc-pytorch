# Broadcasting

> Cómo opera NumPy con formas distintas.

---

## La idea

NumPy puede operar arrays de formas distintas: repite, sin copiar en memoria, los ejes de tamaño 1.

```python
tabla = np.array([[1, 2, 3],
                  [4, 5, 6]])        # (2, 3)
tabla + np.array([10, 20, 30])       # (3,)
# [[11 22 33]
#  [14 25 36]]
```

## La regla

Alinea las formas **por la derecha**. Cada par de tamaños debe ser igual, o uno de los dos debe ser 1. Si a una forma le faltan ejes, se completan con 1 a la izquierda.

| A | B | Resultado |
|---|---|---|
| `(2, 3)` | `(3,)` | `(2, 3)` |
| `(2, 3)` | `(2, 1)` | `(2, 3)` |
| `(4, 1)` | `(1, 5)` | `(4, 5)` |
| `(2, 3)` | `(2,)` | Error: 3 y 2 no coinciden |

![Broadcasting](../0-assets/04-broadcasting.svg)

```python
fila = np.array([100, 200])     # quiero sumar un valor por fila
tabla + fila                    # ❌ ValueError
tabla + fila[:, None]           # ✅ (2,) pasa a (2, 1)
```

`None` (o `np.newaxis`) inserta un eje de tamaño 1.

## Estandarizar

Cada columna queda con media 0 y desviación 1. Evita que una característica domine solo por su escala.

```python
X = np.array([[1200.0, 5], [25, 50], [3.5, 200]])   # (3, 2)
Z = (X - X.mean(axis=0)) / X.std(axis=0)            # (3, 2) con (2,)
```

Si una columna es constante, su desviación es 0 y la división da `nan`. Revísalo antes.

## Distancias entre todos los pares

```python
diferencia = Z[:, None, :] - Z[None, :, :]        # (3, 1, 2) - (1, 3, 2) = (3, 3, 2)
distancia = np.sqrt((diferencia ** 2).sum(axis=2))  # (3, 3)
```

`distancia[i, j]` es la distancia entre los elementos `i` y `j`. La diagonal es 0.

## El error silencioso

```python
real = np.array([1.0, 2.0, 3.0])            # (3,)
predicho = np.array([[1.0], [2.0], [3.0]])  # (3, 1)
(real - predicho).shape                     # (3, 3), no (3,)
```

No hay excepción, pero el error promedio calculado con eso está mal. Verifica formas con `assert a.shape == b.shape` antes de comparar predicciones.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Aplicar la regla desde la derecha
- [ ] Agregar un eje con `None`
- [ ] Estandarizar columnas
- [ ] Detectar el broadcasting accidental `(n,)` con `(n, 1)`

---

[➡️ Siguiente: Visualización con Matplotlib](05-visualizacion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-04](../README.md)
