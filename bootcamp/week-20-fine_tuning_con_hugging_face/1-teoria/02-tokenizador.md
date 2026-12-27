# El Tokenizador

> Subpalabras, símbolos especiales y máscara.

---

## Cada modelo tiene el suyo

El tokenizador y los pesos se entrenaron juntos. El id 29508 significa algo **solo** en ese modelo.

```python
tokenizador.tokenize("La camisa llegó tarde y la tela es pésima")
# ['▁La', '▁camisa', '▁llegó', '▁tarde', '▁y', '▁la', '▁tela', '▁es', '▁pés', 'ima']
```

Son subpalabras, como las que construiste en la semana 19. `▁` marca el inicio de una palabra. "pésima" se partió en dos porque es menos frecuente.

## Un lote

```python
lote = tokenizador(
    ["la tela es buena", "el envío llegó tarde y nadie respondió"],
    padding=True, truncation=True, max_length=64, return_tensors="pt",
)
lote["input_ids"].shape                  # torch.Size([2, 10])
lote["attention_mask"].tolist()[0]       # [1, 1, 1, 1, 1, 1, 0, 0, 0, 0]
```

| Opción | Qué hace |
|---|---|
| `padding=True` | Rellena hasta el texto más largo **del lote** |
| `truncation=True, max_length=64` | Corta lo que pase de 64 tokens |
| `return_tensors="pt"` | Retorna tensores de PyTorch |

![De texto a ids con su máscara](../0-assets/02-tokenizador.svg)

## Símbolos especiales

```python
tokenizador.convert_ids_to_tokens(lote["input_ids"][0].tolist())
# ['<s>', '▁la', '▁tela', '▁es', '▁buena', '</s>', '<pad>', '<pad>', '<pad>', '<pad>']
```

- `<s>` y `</s>` marcan inicio y fin. Se agregan solos.
- `<pad>` es el relleno. En este modelo su id es 1, **no 0**: usa `attention_mask`, no compares con cero.

```python
tokenizador.pad_token_id    # 1
```

`attention_mask` sigue la convención de "1 participa". El modelo la convierte por dentro.

## Truncar pierde información

```python
largo = "muy buena tela " * 40
len(tokenizador(largo)["input_ids"])                                    # 122
len(tokenizador(largo, truncation=True, max_length=64)["input_ids"])    # 64
```

Mide el largo de tus textos antes de fijar `max_length`. Si la información importante está al final, el corte se la lleva sin avisar.

## Vuelta al texto

```python
tokenizador.decode(lote["input_ids"][0], skip_special_tokens=True)    # 'la tela es buena'
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar por qué el tokenizador va con su modelo
- [ ] Preparar un lote con relleno y máscara
- [ ] Reconocer los símbolos especiales
- [ ] Elegir max_length mirando los datos

---

[➡️ Siguiente: Vectores y Sonda Lineal](03-vectores-sonda.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-20](../README.md)
