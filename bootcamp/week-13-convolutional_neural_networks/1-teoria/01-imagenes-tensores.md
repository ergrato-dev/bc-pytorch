# Imágenes como Tensores

> De un archivo a un lote [N, C, H, W].

---

## Cuatro dimensiones

Un lote de imágenes en PyTorch tiene forma `[N, C, H, W]`:

| Letra | Significado | Ejemplo |
|---|---|---|
| N | Imágenes en el lote | 32 |
| C | Canales: 1 en gris, 3 en RGB | 3 |
| H | Alto en píxeles | 64 |
| W | Ancho en píxeles | 64 |

![Una imagen RGB son tres matrices apiladas](../0-assets/01-canales.svg)

NumPy, Pillow y Matplotlib ponen los canales al final: `[H, W, C]`. Hay que moverlos:

```python
imagen = torch.randint(0, 256, (32, 48, 3), dtype=torch.uint8)    # [H, W, C]
x = imagen.permute(2, 0, 1).float() / 255
x.shape                  # torch.Size([3, 32, 48])
x.unsqueeze(0).shape     # torch.Size([1, 3, 32, 48])
```

Usa `permute`, no `reshape`. `reshape` acepta la misma forma pero reparte los números en otro orden, y la imagen queda destruida sin ningún error.

## Normalizar por canal

Igual que con una tabla: media 0 y desviación 1, con valores calculados **solo en entrenamiento**. Aquí hay una media por canal, no por píxel.

```python
lote = torch.rand(100, 3, 32, 32)
media = lote.mean(dim=(0, 2, 3))
desviacion = lote.std(dim=(0, 2, 3))
media.shape    # torch.Size([3])

normal = (lote - media[None, :, None, None]) / desviacion[None, :, None, None]
```

## Leer una carpeta

`ImageFolder` supone una carpeta por clase y ordena las clases por nombre:

```
datos/train/gato/001.jpg
datos/train/perro/001.jpg
```

```python
import tempfile
from pathlib import Path

from PIL import Image
from torchvision import datasets
from torchvision.transforms import v2

raiz = Path(tempfile.mkdtemp())
for clase in ("perro", "gato"):
    (raiz / clase).mkdir()
    Image.new("RGB", (80, 60)).save(raiz / clase / "001.png")

preparar = v2.Compose([
    v2.Resize((64, 64)),
    v2.ToImage(),
    v2.ToDtype(torch.float32, scale=True),    # de 0-255 a 0-1
])
datos = datasets.ImageFolder(raiz, transform=preparar)
datos.classes        # ['gato', 'perro']
datos[0][0].shape    # torch.Size([3, 64, 64])
```

## El problema de aplanar

Podrías aplanar la imagen y usar una red lineal, como con los dígitos de 8x8. Hay dos problemas.

**Demasiados pesos.** Una sola capa sobre una foto común:

```python
3 * 224 * 224 * 256    # 38535168
```

Más de 38 millones de pesos en la primera capa.

**Cada píxel es una columna distinta.** Si el objeto se mueve 5 píxeles, para la red lineal cambian todas las entradas. Tendría que aprender el mismo patrón en cada posición. La convolución resuelve ambos problemas.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Leer las cuatro dimensiones de un lote
- [ ] Mover canales con `permute`
- [ ] Normalizar por canal con datos de entrenamiento
- [ ] Explicar dos problemas de aplanar una imagen

---

[➡️ Siguiente: La Convolución](02-convolucion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-13](../README.md)
