# Cargar un Modelo Entrenado

> Los pesos vienen con sus propias transformaciones.

---

## Pesos con versión

En torchvision cada modelo tiene una lista de pesos disponibles:

```python
pesos = models.ResNet18_Weights.IMAGENET1K_V1
red = models.resnet18(weights=pesos).eval()    # la primera vez descarga 45 MB
```

- `weights=None`: pesos al azar.
- `IMAGENET1K_V1`: una versión fija. Úsala siempre para que tu resultado se pueda repetir.
- `DEFAULT`: la mejor disponible. **Puede cambiar** al actualizar torchvision.

La descarga queda en `~/.cache/torch` y se verifica con el código que lleva el nombre del archivo.

## Las transformaciones correctas

La red aprendió con imágenes preparadas de una manera exacta. Las tuyas deben pasar por lo mismo:

```python
preparar = pesos.transforms()
preparar.crop_size, preparar.resize_size    # ([224], [256])
preparar.mean                               # [0.485, 0.456, 0.406]
preparar.std                                # [0.229, 0.224, 0.225]
```

Redimensiona el lado menor a 256, recorta el centro de 224x224, escala a 0-1 y normaliza con la media y la desviación **de ImageNet**, no las de tus datos.

![La imagen pasa por los mismos pasos que en el entrenamiento original](../0-assets/02-transformaciones.svg)

```python
from PIL import Image

foto = Image.new("RGB", (640, 480), "orange")
preparar(foto).shape    # torch.Size([3, 224, 224])
```

Acepta imágenes de Pillow o tensores `uint8`. Cuidado con el recorte central: si tu objeto está en una esquina, desaparece.

## Metadatos

```python
pesos.meta["num_params"]           # 11689512
len(pesos.meta["categories"])      # 1000
pesos.meta["categories"][:3]       # ['tench', 'goldfish', 'great white shark']
```

## Predecir

```python
with torch.inference_mode():
    probabilidades = red(preparar(foto)[None]).softmax(dim=1)
probabilidades.shape    # torch.Size([1, 1000])
valores, indices = probabilidades[0].topk(3)
nombres = [pesos.meta["categories"][i] for i in indices]
```

Una imagen de un solo color también recibe una clase: el modelo **siempre** responde, aunque la pregunta no tenga sentido.

## Antes de usarlo

- **Licencia**: la del código y la de los pesos pueden ser distintas, y los datos de entrenamiento también tienen condiciones. Revísalas si vas a publicar o vender.
- **Origen**: descarga solo de fuentes conocidas. Con archivos propios usa `torch.load(ruta, weights_only=True)`.
- **Sesgo**: ImageNet tiene más fotos de unas regiones y contextos que de otros. Mide el resultado en los casos que te importan, no solo el promedio.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Cargar un modelo con una versión fija de pesos
- [ ] Usar las transformaciones correctas
- [ ] Leer los metadatos de los pesos
- [ ] Predecir una clase de ImageNet

---

[➡️ Siguiente: Extraer Características](03-extraer-caracteristicas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-15](../README.md)
