# Vectores y Sonda Lineal

> Un vector por texto, sin entrenar el modelo.

---

## De estados a un vector

El modelo entrega un vector por **token**:

```python
modelo = modelo.eval()
with torch.no_grad():
    estados = modelo(**lote).last_hidden_state
estados.shape    # torch.Size([2, 10, 384])
```

Para clasificar hace falta uno por **texto**. Se promedian los tokens reales, sin el relleno:

```python
@torch.no_grad()
def vectores(textos: list[str]) -> torch.Tensor:
    """Un vector de largo 1 por texto. [N, 384]."""
    lote = tokenizador(textos, padding=True, truncation=True, max_length=64, return_tensors="pt")
    estados = modelo(**lote).last_hidden_state
    visible = lote["attention_mask"][..., None]
    media = (estados * visible).sum(dim=1) / visible.sum(dim=1)
    return F.normalize(media, dim=1)
```

`F.normalize` deja cada vector con largo 1, así el producto punto mide solo la dirección.

![Media con máscara y una capa lineal](../0-assets/03-sonda.svg)

## Textos parecidos, vectores cercanos

```python
a, b, c = vectores(["el pedido llegó tarde", "la entrega se demoró", "la tela es suave"])
(a @ b > a @ c).item()    # True
```

Las dos primeras frases **no comparten ninguna palabra**. Para TF-IDF son tan distintas como cualquier otro par. El modelo aprendió que hablan de lo mismo porque aparecen en contextos parecidos.

En este modelo casi todos los parecidos están entre 0.7 y 1. Lo que importa es el **orden**, no el valor.

## La sonda

Congela el modelo, calcula los vectores una sola vez y entrena una regresión logística encima. Es lo que hiciste con imágenes en la semana 15:

```python
from sklearn.linear_model import LogisticRegression

textos = ["llegó tarde", "nunca lo entregaron", "tela muy fina", "se descosió la manga"]
sonda = LogisticRegression(max_iter=1000).fit(vectores(textos).numpy(), [0, 0, 1, 1])
sonda.predict(vectores(["todavía espero el paquete"]).numpy()).tolist()    # [0]
```

Con **cuatro** ejemplos ya acierta una frase con palabras nuevas.

## Por qué empezar aquí

| | Sonda | Fine-tuning |
|---|---|---|
| Tiempo | Segundos | Minutos u horas |
| Datos necesarios | Decenas | Cientos o miles |
| Riesgo de sobreajuste | Bajo | Alto |
| Techo | Lo que ya sabe el modelo | Más alto, si hay datos |

En los 200 comentarios del notebook la sonda supera a TF-IDF por más de 20 puntos en un segundo. Es la línea base que el fine-tuning tiene que vencer.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Obtener un vector por texto con media enmascarada
- [ ] Explicar por qué dos frases sin palabras en común quedan cerca
- [ ] Entrenar una sonda lineal
- [ ] Decir cuándo la sonda es suficiente

---

[➡️ Siguiente: Fine-tuning](04-fine-tuning.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-20](../README.md)
