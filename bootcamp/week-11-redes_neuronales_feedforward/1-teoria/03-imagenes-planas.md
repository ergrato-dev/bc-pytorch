# Imágenes con un MLP

> Aplanar, clasificar y conocer el límite.

---

## Una imagen es un tensor

En PyTorch, un lote de imágenes tiene forma `(lote, canales, alto, ancho)`. Una foto a color tiene 3 canales; una en escala de grises, 1.

Una capa lineal espera `(lote, características)`. `nn.Flatten` une todo menos el lote:

```python
lote = torch.rand(32, 1, 8, 8)
nn.Flatten()(lote).shape    # torch.Size([32, 64])
```

![Una imagen de 8x8 se convierte en 64 entradas](../0-assets/03-aplanar.svg)

## El modelo

```python
modelo = nn.Sequential(
    nn.Flatten(),
    nn.Linear(8 * 8, 64),
    nn.ReLU(),
    nn.Linear(64, 10),
)
modelo(lote).shape    # torch.Size([32, 10])
```

Con los dígitos de 8x8 de scikit-learn, esto supera el 95% de aciertos. Lo harás en la práctica 4.

Los píxeles van entre 0 y 1: divide entre el valor máximo (16 en ese conjunto, 255 en fotos comunes).

## El límite: no sabe que es una imagen

Para un MLP, el píxel 0 y el píxel 1 no son vecinos: son dos columnas cualquiera. Si barajas los píxeles **con el mismo orden** en todas las imágenes, aprende igual de bien. Una persona no podría reconocer nada.

Consecuencias:

- **No reconoce posiciones nuevas**: un 7 corrido dos píxeles activa entradas distintas. Debe aprenderlo otra vez.
- **Crece demasiado** con el tamaño de la imagen:

```python
entradas = 3 * 224 * 224
entradas                  # 150528
entradas * 512 + 512      # 77070848
```

Son 77 millones de parámetros solo en la primera capa, para una foto pequeña.

Las redes **convolucionales** (semana 13) resuelven ambos problemas: miran zonas pequeñas y reutilizan los mismos pesos en toda la imagen.

## Cuándo sí sirve un MLP

- Tablas.
- Imágenes muy pequeñas y centradas.
- Como **última parte** de una red grande: casi todas terminan en una o dos capas lineales.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar las formas de un lote de imágenes
- [ ] Usar `nn.Flatten`
- [ ] Calcular los parámetros de la primera capa
- [ ] Decir qué información pierde un MLP

---

[➡️ Siguiente: Embeddings para Categorías](04-embeddings-tablas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-11](../README.md)
