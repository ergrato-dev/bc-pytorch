# Longitud Variable y Evaluación

> Rellenar sin contaminar y comparar con honestidad.

---

## Rellenar

Un lote es un tensor rectangular, pero las frases y las visitas de un cliente tienen largos distintos. Se completan con ceros:

```python
from torch.nn.utils.rnn import pack_padded_sequence, pad_sequence

secuencias = [torch.rand(5, 2), torch.rand(3, 2), torch.rand(8, 2)]
largos = torch.tensor([len(s) for s in secuencias])
lote = pad_sequence(secuencias, batch_first=True)
lote.shape    # torch.Size([3, 8, 2])
```

## Ignorar el relleno

El cero de relleno **no es neutro**: la red lo lee como un dato y su estado cambia. `pack_padded_sequence` le indica dónde termina cada una:

![El estado correcto es el del último paso real](../0-assets/05-relleno.svg)

```python
torch.manual_seed(42)
gru = nn.GRU(2, 16, batch_first=True)
paquete = pack_padded_sequence(lote, largos, batch_first=True, enforce_sorted=False)
_, h_n = gru(paquete)

_, sola = gru(secuencias[1][None])              # la de 3 pasos, sin relleno
torch.allclose(h_n[0, 1], sola[0, 0], atol=1e-6)     # True
salida, _ = gru(lote)
torch.allclose(salida[1, -1], sola[0, 0], atol=1e-6)    # False
```

Usa `h_n`, no `salida[:, -1]`. `largos` debe estar en la CPU.

## Pronosticar varios pasos

| Forma | Cómo | Desventaja |
|---|---|---|
| Directa | La capa final da 7 valores a la vez | Un modelo por horizonte |
| Recursiva | Predice un día, lo agrega a la ventana y repite | Los errores se acumulan |

Empieza por la directa: `salidas=7` y un objetivo de forma `[N, 7]`.

## Comparar

Pon todo en la misma tabla, con el mismo tramo de validación:

1. Ingenuo y estacional
2. Una **regresión lineal sobre la ventana**: es una línea base fuerte
3. RNN, GRU y LSTM, con 3 semillas

Si la red mejora 2% a la regresión, quizá no valga su costo. Revisa además **cuándo** se equivoca: un promedio bueno puede esconder errores grandes justo en los días de promoción.

## Lo que sigue

Una red recurrente comprime toda la historia en un vector de tamaño fijo. ¿Y si pudiera volver a mirar cualquier paso cuando lo necesite? Eso es la **atención**, el tema de la semana 18.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Rellenar secuencias con `pad_sequence`
- [ ] Empaquetar para ignorar el relleno
- [ ] Pronosticar varios pasos
- [ ] Comparar contra líneas base

---

[➡️ Siguiente: Notebook interactivo](notebooks/17_redes_recurrentes.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-17](../README.md)
