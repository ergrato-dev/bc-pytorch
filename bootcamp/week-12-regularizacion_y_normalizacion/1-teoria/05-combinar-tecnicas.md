# Aumento de Datos y Ablación

> Más variedad, etiquetas suaves y cómo saber qué funcionó.

---

## Aumento de datos

Crear variaciones de los ejemplos de entrenamiento **sin cambiar su etiqueta**. Una foto de un gato corrida unos píxeles sigue siendo un gato.

```python
def correr(imagenes: torch.Tensor) -> torch.Tensor:
    """Desplaza el lote hasta un píxel en cada dirección."""
    dy, dx = torch.randint(-1, 2, (2,)).tolist()
    return torch.roll(imagenes, shifts=(dy, dx), dims=(-2, -1))

correr(torch.rand(16, 1, 8, 8)).shape    # torch.Size([16, 1, 8, 8])
```

La pregunta clave es **qué variaciones son válidas en tu problema**:

| Transformación | Válida para | Cuidado con |
|---|---|---|
| Voltear en horizontal | Animales, objetos | Texto, dígitos, señales de tránsito |
| Rotar 180° | Fotos aéreas | Un 6 se convierte en 9 |
| Ruido pequeño | Medidas de sensores, precios | Columnas donde un cambio mínimo importa |
| Cambiar la categoría | Casi nunca | Suele cambiar la respuesta |

Solo en **entrenamiento**, y con un sorteo nuevo en cada época.

Conservar la etiqueta no basta: la variación debe **parecerse a lo que verás al predecir**. Desplazar dígitos que siempre llegan centrados puede empeorar el resultado. Mídelo antes de adoptarlo.

## Suavizado de etiquetas

La entropía cruzada premia estar 100% seguro, lo que empuja los logits a crecer sin fin. El suavizado pide, por ejemplo, 90% de seguridad y reparte el resto entre todas las clases:

```python
logits = torch.tensor([[12.0, 0.0, 0.0]])
y = torch.tensor([0])
nn.CrossEntropyLoss()(logits, y) < 1e-4            # tensor(True)
nn.CrossEntropyLoss(label_smoothing=0.1)(logits, y)    # tensor(0.8000)
```

Estar demasiado seguro ahora cuesta. Sirve también si algunas etiquetas pueden estar mal. No compares esta pérdida con la de un modelo sin suavizado: usa la exactitud.

## ¿Qué funcionó?

Activaste cuatro técnicas y la validación mejoró. ¿Cuál fue? Un **estudio de ablación** lo responde: parte del modelo completo y quita **una** a la vez.

![Quitar una técnica a la vez muestra cuánto aporta](../0-assets/05-ablacion.svg)

Reglas para que valga:

1. **Una** diferencia por fila.
2. Las mismas semillas en todas las filas, 3 o más.
3. Decisiones con validación, no con prueba.
4. Si la diferencia es menor que la desviación, escribe "sin evidencia de mejora".

Si quitar algo no empeora el resultado, quítalo: el modelo queda más simple.

## Receta

1. Modelo que sobreajusta.
2. Parada temprana y weight decay.
3. Aumento de datos, si hay transformaciones válidas.
4. Dropout, si la brecha sigue siendo grande.
5. Normalización si la red es profunda o el entrenamiento es inestable.
6. Ablación, y quedarse con lo que aporta.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Elegir transformaciones que conservan la etiqueta
- [ ] Explicar el suavizado de etiquetas
- [ ] Diseñar una ablación
- [ ] Combinar técnicas en un orden razonable

---

[➡️ Siguiente: Notebook interactivo](notebooks/12_regularizacion_normalizacion.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-12](../README.md)
