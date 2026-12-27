# La Convolución

> Un filtro pequeño que recorre toda la imagen.

---

## Un filtro que se desliza

Un **kernel** es una matriz pequeña de pesos. Se coloca sobre un pedazo de la imagen, se multiplica elemento a elemento y se suma. Luego avanza un píxel y repite.

![El kernel produce un número por cada posición](../0-assets/02-convolucion.svg)

```python
imagen = torch.tensor([
    [0.0, 0.0, 1.0, 1.0],
    [0.0, 0.0, 1.0, 1.0],
    [0.0, 0.0, 1.0, 1.0],
])
borde = torch.tensor([[-1.0, 0.0, 1.0]] * 3)

(imagen[:, 0:3] * borde).sum()    # tensor(3.)
F.conv2d(imagen[None, None], borde[None, None])    # tensor([[[[3., 3.]]]])
```

Este kernel da un número grande donde la imagen pasa de oscuro a claro: detecta bordes verticales. En una zona lisa da 0:

```python
F.conv2d(torch.ones(1, 1, 3, 4), borde[None, None])    # tensor([[[[0., 0.]]]])
```

En una CNN **nadie escribe los kernels**: empiezan al azar y el entrenamiento los ajusta, como cualquier otro peso.

## Varios canales

Con una imagen RGB el kernel tiene también 3 canales: multiplica en los tres y suma todo en **un** número. Cada filtro produce un **mapa de características**. Con 16 filtros salen 16 mapas.

```python
capa = nn.Conv2d(in_channels=3, out_channels=16, kernel_size=3)
capa.weight.shape    # torch.Size([16, 3, 3, 3])
capa(torch.rand(8, 3, 32, 32)).shape    # torch.Size([8, 16, 30, 30])
```

## Contar parámetros

Cada filtro tiene `canales de entrada × alto × ancho` pesos y un sesgo:

```python
16 * (3 * 3 * 3 + 1)    # 448
sum(p.numel() for p in capa.parameters())    # 448
```

448 parámetros, **sin importar el tamaño de la imagen**. Compara con los 38 millones de la lección anterior.

## Por qué funciona

- **Localidad**: un borde o una esquina se reconocen mirando píxeles vecinos.
- **Pesos compartidos**: el mismo filtro recorre todo. Lo que aprende en una esquina sirve en la otra.

Por eso, si mueves la imagen, el mapa se mueve igual. Esa propiedad se llama **equivarianza**:

```python
torch.manual_seed(42)
filtro = nn.Conv2d(1, 1, 3)
x = torch.zeros(1, 1, 12, 12)
x[0, 0, 4:6, 4:6] = 1
movida = torch.roll(x, 2, dims=-1)
torch.allclose(torch.roll(filtro(x), 2, dims=-1), filtro(movida))    # True
```

Si tus datos **no** tienen estructura espacial, por ejemplo columnas de una tabla, la convolución no ayuda: el orden de las columnas es arbitrario.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Calcular a mano un valor de salida
- [ ] Contar los parámetros de una `Conv2d`
- [ ] Explicar por qué compartir pesos ayuda
- [ ] Decir qué representa un canal de salida

---

[➡️ Siguiente: Padding, Stride y Tamaño](03-padding-stride.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-13](../README.md)
