# Del Texto a los Ids

> Cómo partir un texto antes de dárselo al modelo.

---

## Tres formas de partir

Un modelo recibe números. Hay que decidir cuál es la unidad, llamada **token**:

```python
texto = "la tela es buena"
list(texto)[:7]    # ['l', 'a', ' ', 't', 'e', 'l', 'a']
texto.split()      # ['la', 'tela', 'es', 'buena']
```

| Unidad | Vocabulario | Largo del texto | Palabras nuevas |
|---|---|---|---|
| Caracteres | Decenas | Muy largo | Nunca |
| Palabras | Decenas de miles | Corto | Quedan como desconocidas |
| Subpalabras | Miles | Medio | Se arman con pedazos |

![El mismo texto partido de tres formas](../0-assets/01-tokens.svg)

Vocabulario pequeño obliga a textos largos, y el costo de la atención crece con el cuadrado del largo. Las subpalabras son el punto medio que usan casi todos los modelos actuales.

## Ida y vuelta

```python
simbolos = sorted(set(texto))
a_id = {s: i for i, s in enumerate(simbolos)}
ids = [a_id[s] for s in texto]
ids[:4]    # [4, 1, 0, 7]
"".join(simbolos[i] for i in ids) == texto    # True
```

Comprueba siempre la ida y vuelta: si no recuperas el texto original, perdiste información.

## Pares frecuentes (BPE)

El método más usado para crear subpalabras empieza con caracteres y une, una y otra vez, el **par de vecinos más frecuente**:

```python
from collections import Counter

def par_mas_frecuente(tokens: list[str]) -> tuple[str, str]:
    return Counter(zip(tokens, tokens[1:])).most_common(1)[0][0]

def unir(tokens: list[str], par: tuple[str, str]) -> list[str]:
    """Reemplaza cada aparición del par por un solo token."""
    salida, i = [], 0
    while i < len(tokens):
        if tuple(tokens[i : i + 2]) == par:
            salida.append(tokens[i] + tokens[i + 1])
            i += 2
        else:
            salida.append(tokens[i])
            i += 1
    return salida

tokens = list("pantalón pantalones pantaloneta")
for _ in range(5):
    tokens = unir(tokens, par_mas_frecuente(tokens))
tokens[:4]    # ['pantal', 'ó', 'n', ' ']
```

Con cinco uniones aparece `pantal`, una raíz que las tres palabras comparten. Nadie le enseñó gramática: salió de contar.

## Lo que hay que cuidar

- El vocabulario se construye con **entrenamiento**. Un carácter nuevo en validación da error.
- Mayúsculas, tildes y emojis cuentan como símbolos distintos. Decide antes si los conservas.
- El mismo texto gasta más tokens en unos idiomas que en otros. En español suele gastar más que en inglés, porque muchos vocabularios se hicieron con textos en inglés.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Comparar caracteres, palabras y subpalabras
- [ ] Codificar un texto y recuperarlo
- [ ] Explicar cómo BPE elige qué unir
- [ ] Decir por qué el largo en tokens importa

---

[➡️ Siguiente: El Bloque Transformer](02-bloque.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-19](../README.md)
