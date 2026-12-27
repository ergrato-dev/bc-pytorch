# Qué se Transfiere

> Las primeras capas sirven para casi cualquier imagen.

---

## Lo que ya sabe la red

ImageNet-1K tiene 1.28 millones de fotos en 1000 clases. Una red entrenada con ellas aprende por niveles:

| Capas | Qué detectan | ¿Sirve en otro problema? |
|---|---|---|
| Primeras | Bordes, colores | Casi siempre |
| Medias | Texturas, esquinas, patrones | A menudo |
| Últimas | Partes de objetos: ojos, ruedas | Depende del parecido |
| Cabeza | Las 1000 clases de ImageNet | No |

![De lo general a lo específico](../0-assets/01-niveles.svg)

**Transfer learning** es usar ese conocimiento en otra tarea. Se quita la cabeza, que habla de clases ajenas, y se pone una propia.

## Dos estrategias

- **Extracción de características**: el cuerpo queda **congelado** y solo se entrena la cabeza. Es rápida y casi no sobreajusta. Es el tema de esta semana.
- **Fine-tuning**: también se ajustan capas del cuerpo, con una tasa muy baja. Puede dar más, pero cuesta más y se daña con facilidad. Es el tema de la semana 16.

Empieza siempre por la primera. Es tu línea base para saber si la segunda vale la pena.

## Cuál usar

| Tus datos | Parecidos a fotos comunes | Muy distintos |
|---|---|---|
| Pocos (decenas por clase) | Extracción | Extracción con capas medias, o conseguir más datos |
| Muchos (miles por clase) | Fine-tuning | Fine-tuning completo |

Es una guía, no una ley: la validación decide.

## Cuánto te ahorras

ResNet-18 tiene 11.7 millones de parámetros. Con el cuerpo congelado y 3 clases solo entrenas la capa final:

```python
sum(p.numel() for p in nn.Linear(512, 3).parameters())    # 1539
```

1539 parámetros se pueden aprender con pocas imágenes. 11.7 millones, no.

## Cuándo no conviene

- Las imágenes no son fotos y su estructura es otra: espectrogramas, mapas de calor.
- Son muy pequeñas o de detalles finos que se pierden al redimensionar a 224x224.
- Los modelos disponibles no permiten tu uso, por su licencia o por el origen de sus datos.
- Una CNN pequeña desde cero ya resuelve el problema.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar qué aprende cada nivel de una CNN
- [ ] Distinguir extracción de características y fine-tuning
- [ ] Elegir una estrategia según tus datos
- [ ] Reconocer cuándo no conviene

---

[➡️ Siguiente: Cargar un Modelo Entrenado](02-cargar-modelos.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-15](../README.md)
