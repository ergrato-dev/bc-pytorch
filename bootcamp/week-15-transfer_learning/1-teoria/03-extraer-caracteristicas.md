# Extraer Características

> Convertir cada imagen en 512 números útiles.

---

## Quitar la cabeza

En ResNet la última capa se llama `fc`. Si la cambias por `nn.Identity()`, la red entrega lo que había justo antes:

```python
extractor = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)
extractor.fc = nn.Identity()
extractor.eval()
with torch.inference_mode():
    z = extractor(torch.rand(4, 3, 224, 224))
z.shape    # torch.Size([4, 512])
```

Cada imagen es ahora un vector de 512 números, llamado *embedding*. Imágenes con contenido parecido dan vectores cercanos.

![Una pasada por el cuerpo, muchas épocas en la cabeza](../0-assets/03-extraccion.svg)

## Calcular una sola vez

El cuerpo no cambia, así que su salida tampoco. Pasa cada imagen **una vez**, guarda los vectores y entrena sobre ellos:

```python
@torch.no_grad()
def extraer(red: nn.Module, cargador) -> tuple[torch.Tensor, torch.Tensor]:
    """Características y clases de todas las imágenes, en orden."""
    red.eval()
    pares = [(red(x), y) for x, y in cargador]
    return torch.cat([p[0] for p in pares]), torch.cat([p[1] for p in pares])

lotes = [(torch.rand(2, 3, 224, 224), torch.tensor([0, 1])) for _ in range(3)]
x, y = extraer(extractor, lotes)
x.shape, y.shape    # (torch.Size([6, 512]), torch.Size([6]))
```

Entrenar 200 pasos sobre los vectores tarda menos de un segundo. Hacerlo pasando las fotos cada vez tardaría minutos en CPU.

La desventaja: con vectores fijos no hay aumento de datos. Si lo necesitas, extrae varias versiones aumentadas de cada imagen de **entrenamiento**.

## Sonda lineal

Es una sola capa lineal sobre las características:

```python
sonda = nn.Linear(512, 2)
optimizador = torch.optim.AdamW(sonda.parameters(), lr=1e-2, weight_decay=1e-2)
for _ in range(200):
    perdida = nn.functional.cross_entropy(sonda(x), y)
    optimizador.zero_grad()
    perdida.backward()
    optimizador.step()
```

Si una capa lineal separa bien tus clases, las características ya contienen lo necesario. Si no, tienes tres caminos: otro modelo, más datos o fine-tuning.

## Buscar parecidos

Con los mismos vectores puedes buscar imágenes similares sin entrenar nada. La **similitud coseno** compara la dirección de dos vectores: 1 significa igual.

```python
z = nn.functional.normalize(x, dim=1)
similitud = z @ z.T
similitud.shape                                                  # torch.Size([6, 6])
torch.allclose(similitud.diag(), torch.ones(6), atol=1e-5)       # True
```

Sirve para encontrar fotos casi repetidas en tus datos antes de dividirlos.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Convertir una red en extractor
- [ ] Guardar las características para no recalcularlas
- [ ] Entrenar una sonda lineal
- [ ] Buscar imágenes parecidas

---

[➡️ Siguiente: Cambiar la Cabeza](04-cambiar-cabeza.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-15](../README.md)
