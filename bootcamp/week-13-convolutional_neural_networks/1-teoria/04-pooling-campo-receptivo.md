# Pooling y Campo Receptivo

> Resumir regiones y ver cada vez más lejos.

---

## Max pooling

Divide el mapa en regiones y se queda con el valor más alto de cada una. No tiene parámetros.

```python
mapa = torch.tensor([[1.0, 3.0, 0.0, 0.0],
                     [2.0, 0.0, 0.0, 5.0],
                     [0.0, 0.0, 1.0, 1.0],
                     [0.0, 4.0, 1.0, 2.0]])
nn.MaxPool2d(2)(mapa[None, None])[0, 0]
# tensor([[3., 5.],
#         [4., 2.]])
```

El filtro responde "¿está mi patrón aquí?". El máximo conserva la respuesta más fuerte y olvida el píxel exacto. Así la red tolera **pequeños** desplazamientos.

Reducir también ahorra: con la mitad de alto y ancho, la siguiente capa hace la cuarta parte de las operaciones.

## Campo receptivo

Es la zona de la imagen original que influye en un valor de salida. Una capa de 3x3 ve 3x3 píxeles. Dos seguidas ven 5x5, porque cada entrada de la segunda ya resume 3x3.

![Cada capa ve una zona más grande de la imagen](../0-assets/04-campo-receptivo.svg)

Se calcula capa por capa. `salto` es cuántos píxeles originales separan dos valores vecinos:

```python
def campo_receptivo(capas: list[tuple[int, int]]) -> int:
    """Recibe pares (kernel, stride) desde la entrada."""
    campo, salto = 1, 1
    for kernel, stride in capas:
        campo += (kernel - 1) * salto
        salto *= stride
    return campo

campo_receptivo([(3, 1), (3, 1)])            # 5
campo_receptivo([(3, 1), (2, 2)] * 3)        # 22
```

El segundo caso son tres bloques de convolución y pooling: ven 22 píxeles. Reducir el tamaño hace crecer el campo mucho más rápido que agregar capas.

Si tu objeto ocupa 60 píxeles y tu red ve 22, solo reconoce **partes**. Agrega un bloque o reduce la imagen.

## Promedio global

Al final queda un mapa por canal. `AdaptiveAvgPool2d(1)` promedia cada uno y deja un número por canal:

```python
cabeza = nn.Sequential(nn.AdaptiveAvgPool2d(1), nn.Flatten())
cabeza(torch.rand(8, 64, 4, 4)).shape    # torch.Size([8, 64])
cabeza(torch.rand(8, 64, 9, 7)).shape    # torch.Size([8, 64])
```

Dos ventajas sobre aplanar: muchos menos parámetros en la capa lineal, y la red acepta imágenes de otro tamaño. La desventaja: pierde la posición. Si importa **dónde** está el objeto, aplana.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Calcular un max pooling a mano
- [ ] Explicar para qué sirve reducir el tamaño
- [ ] Calcular el campo receptivo de varias capas
- [ ] Usar promedio global antes de la capa final

---

[➡️ Siguiente: Una CNN Completa](05-cnn-completa.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-13](../README.md)
