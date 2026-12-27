# Comparar, Guardar y Entregar

> ¿Valió la pena? Y cómo dejarlo listo para otro.

---

## Una comparación justa

Todos los métodos con la **misma** división y la misma métrica:

| Método | Pregunta que responde |
|---|---|
| Clase más frecuente | ¿Cuál es el piso? |
| TF-IDF | ¿Bastan las palabras? |
| Sonda | ¿Basta lo que el modelo ya sabe? |
| Fine-tuning | ¿Aporta ajustarlo? |
| Misma red, pesos al azar | ¿Cuánto viene del preentrenamiento? |

![Resultados en los 200 comentarios del curso](../0-assets/05-resultados.svg)

La última fila es la más reveladora: la misma arquitectura sin preentrenar no aprende casi nada con 120 textos. Lo valioso son los pesos.

Con validaciones pequeñas, 1 o 2 puntos son ruido. Con 80 textos, **un** acierto más vale 1.25 puntos:

```python
round(100 / 80, 2)    # 1.25
```

Si la sonda y el fine-tuning quedan así de cerca, elige la sonda: es más barata, más estable y más fácil de mantener.

## Guardar

`save_pretrained` escribe pesos en `safetensors` y configuración. Los nombres de las clases van dentro:

```python
import tempfile

nombres = {0: "atención", 1: "calidad", 2: "envío", 3: "talla"}
lista.config.id2label = nombres
lista.config.label2id = {v: k for k, v in nombres.items()}
carpeta = tempfile.mkdtemp()
_ = lista.save_pretrained(carpeta), tokenizador.save_pretrained(carpeta)

copia = AutoModelForSequenceClassification.from_pretrained(carpeta, local_files_only=True)
copia.config.id2label[2]    # 'envío'
```

Guarda **siempre** el tokenizador con el modelo. `local_files_only=True` prueba que funciona sin conexión.

## La ficha

Entrega con el modelo: de cuál partiste y su revisión, licencia, con qué textos lo ajustaste, resultados por clase y **para qué no sirve**.

## Lo que el número esconde

- Un clasificador siempre responde, aunque le pregunten por el clima. No sabe decir "no sé".
- Una probabilidad de 0.99 no significa 99% de aciertos.
- Si los textos vienen de personas, revisa si falla más con ciertas formas de hablar.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Comparar métodos con la misma división
- [ ] Reconocer cuándo una diferencia es ruido
- [ ] Guardar y cargar un modelo sin conexión
- [ ] Escribir la ficha de un modelo

---

[➡️ Siguiente: Notebook interactivo](notebooks/20_hugging_face.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-20](../README.md)
