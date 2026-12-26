# Indexación y Cambios de Forma

> Reorganizar ejes sin mezclar los datos.

---

## Indexación

Igual que en NumPy:

```python
x = torch.arange(12).reshape(3, 4)
x[1, 2]           # tensor(6)
x[:, 0]           # columna 0, forma (3,)
x[x > 6]          # máscara
x[[0, 2]]         # filas 0 y 2
x[..., -1]        # último valor del último eje, sirve con cualquier cantidad de ejes
```

## `reshape` y `view`

Ambos cambian la forma y conservan el orden de los elementos.

```python
x.reshape(2, 6)
x.reshape(-1)       # aplanar: (12,)
x.view(4, 3)
```

`view` nunca copia y falla si la memoria no lo permite, por ejemplo después de un `permute`. `reshape` copia si hace falta. Ante la duda, `reshape`.

## `permute` y `transpose`

Cambian el **orden de los ejes**.

```python
imagen = torch.rand(224, 200, 3)          # alto, ancho, canales
imagen.permute(2, 0, 1).shape             # (3, 224, 200): canales, alto, ancho
matriz.T                                  # transpuesta de una matriz
lote.transpose(1, 2)                      # intercambia dos ejes
```

![reshape y permute](../0-assets/03-reshape-permute.svg)

> `imagen.reshape(3, 224, 200)` también da esa forma, pero **mezcla los píxeles**. Si quieres mover ejes, usa `permute`.

## Ejes de tamaño 1

```python
v = torch.randn(3)
v.unsqueeze(0).shape    # (1, 3): un lote con un ejemplo
v.unsqueeze(1).shape    # (3, 1): una columna
torch.randn(8, 1).squeeze(1).shape   # (8,)
```

Indica siempre el eje en `squeeze`. Sin él elimina **todos** los ejes de tamaño 1, incluido el lote si tiene un solo ejemplo.

## Unir tensores

```python
a, b = torch.zeros(2, 3), torch.ones(2, 3)
torch.cat([a, b], dim=0).shape     # (4, 3): alarga un eje existente
torch.stack([a, b], dim=0).shape   # (2, 2, 3): crea un eje nuevo
```

Con `stack` se forma un lote a partir de ejemplos sueltos.

## Aplanar conservando el lote

```python
imagenes = torch.rand(64, 1, 28, 28)
imagenes.flatten(1).shape    # (64, 784)
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Elegir entre `reshape` y `permute`
- [ ] Agregar un eje de lote con `unsqueeze`
- [ ] Distinguir `cat` de `stack`
- [ ] Aplanar un lote de imágenes

---

[➡️ Siguiente: Operaciones con Tensores](04-operaciones-tensores.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-05](../README.md)
