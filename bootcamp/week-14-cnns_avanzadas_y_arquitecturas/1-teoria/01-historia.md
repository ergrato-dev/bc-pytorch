# De LeNet a ConvNeXt

> Qué problema resolvió cada arquitectura.

---

## Una idea por arquitectura

| Año | Red | Aporte |
|:---:|---|---|
| 1998 | LeNet-5 | Convolución y pooling alternados, para leer dígitos |
| 2012 | AlexNet | Red grande con ReLU y Dropout, entrenada en GPU |
| 2014 | VGG | Solo kernels de 3x3, apilados |
| 2014 | GoogLeNet | Ramas en paralelo y convoluciones de 1x1 |
| 2015 | ResNet | Atajos que permiten más de 100 capas |
| 2017 | MobileNet | Convoluciones separables para teléfonos |
| 2019 | EfficientNet | Crecer profundidad, ancho y resolución a la vez |
| 2022 | ConvNeXt | Una ResNet actualizada con ideas de los Transformers |

No tienes que memorizar los años. Lo útil es reconocer las piezas: aparecen mezcladas en casi todos los modelos actuales.

![Cada familia agregó una pieza](../0-assets/01-historia.svg)

## VGG: apilar 3x3

Dos capas de 3x3 ven 5x5 píxeles, igual que una de 5x5. Pero cuestan menos:

```python
def parametros(modulo: nn.Module) -> int:
    return sum(p.numel() for p in modulo.parameters())

una_de_5 = nn.Conv2d(64, 64, 5, padding=2, bias=False)
dos_de_3 = nn.Sequential(
    nn.Conv2d(64, 64, 3, padding=1, bias=False), nn.ReLU(),
    nn.Conv2d(64, 64, 3, padding=1, bias=False),
)
parametros(una_de_5)    # 102400
parametros(dos_de_3)    # 73728
```

28% menos parámetros, y una activación más en medio.

## El problema de VGG

VGG-16 tiene más de 138 millones de parámetros. La mayoría **no** está en las convoluciones, sino en su primera capa lineal, que recibe el mapa aplanado:

```python
512 * 7 * 7 * 4096    # 102760448
```

Las redes posteriores usan promedio global y se ahorran esa capa.

## El límite de apilar

Si 20 capas funcionan bien, ¿56 funcionan mejor? En 2015 se comprobó que no: la red de 56 capas daba **más error, incluso en entrenamiento**. No es sobreajuste, porque una red que sobreajusta acierta en entrenamiento. Es un problema de optimización, y se llama **degradación**.

Es raro: la red profunda podría copiar a la corta y dejar las otras capas sin hacer nada. Pero aprender a "no hacer nada" con convoluciones y ReLU resulta difícil. La siguiente lección muestra la solución.

## Leer los nombres

- **ResNet-18**, **ResNet-50**: el número son las capas con pesos.
- **MobileNetV3-Small**: versión 3, tamaño pequeño.
- **EfficientNet-B0** a **B7**: de menor a mayor.
- **ConvNeXt-Tiny**: el tamaño más chico de la familia.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Decir qué aportó cada familia
- [ ] Explicar por qué dos kernels de 3x3 reemplazan uno de 5x5
- [ ] Reconocer el problema de degradación
- [ ] Leer el nombre de una arquitectura

---

[➡️ Siguiente: Bloques Residuales](02-bloques-residuales.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-14](../README.md)
