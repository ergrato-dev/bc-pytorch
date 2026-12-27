# Padding, Stride y Tamaño

> Controlar cuánto mide la salida.

---

## La imagen se encoge

Un kernel de 3x3 no puede centrarse en el borde. Sin ayuda, cada capa pierde un píxel por lado:

```python
x = torch.rand(1, 1, 32, 32)
nn.Conv2d(1, 1, 3)(x).shape    # torch.Size([1, 1, 30, 30])
```

## Padding

Agrega un marco de ceros. Con kernel 3 y `padding=1` el tamaño se conserva:

```python
nn.Conv2d(1, 1, 3, padding=1)(x).shape    # torch.Size([1, 1, 32, 32])
nn.Conv2d(1, 1, 5, padding=2)(x).shape    # torch.Size([1, 1, 32, 32])
```

Para kernels impares: `padding = (kernel - 1) / 2`.

## Stride

Es cuánto avanza el kernel. Con `stride=2` salta una posición y la salida mide la mitad:

```python
nn.Conv2d(1, 1, 3, stride=2, padding=1)(x).shape    # torch.Size([1, 1, 16, 16])
```

![Mismo kernel con distinto padding y stride](../0-assets/03-padding-stride.svg)

## La fórmula

```
salida = piso((entrada + 2 × padding - kernel) / stride) + 1
```

```python
def salida(entrada: int, kernel: int, stride: int = 1, padding: int = 0) -> int:
    """Tamaño de salida de una convolución o un pooling."""
    return (entrada + 2 * padding - kernel) // stride + 1

salida(32, 3)                         # 30
salida(32, 3, stride=2, padding=1)    # 16
salida(224, 7, stride=2, padding=3)   # 112
```

Se aplica por separado al alto y al ancho.

## El error más común

La capa lineal del final necesita saber cuántos números recibe. Si te equivocas:

```
RuntimeError: mat1 and mat2 shapes cannot be multiplied (1x4096 and 1024x10)
```

El primer par dice lo que llegó: 1 ejemplo con **4096** valores. En vez de adivinar, pasa un tensor de prueba:

```python
cuerpo = nn.Sequential(nn.Conv2d(3, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten())
cuerpo(torch.zeros(1, 3, 32, 32)).shape    # torch.Size([1, 4096])
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Aplicar la fórmula del tamaño
- [ ] Conservar el tamaño con padding
- [ ] Reducir a la mitad con stride 2
- [ ] Corregir un error de formas en la capa lineal

---

[➡️ Siguiente: Pooling y Campo Receptivo](04-pooling-campo-receptivo.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-13](../README.md)
