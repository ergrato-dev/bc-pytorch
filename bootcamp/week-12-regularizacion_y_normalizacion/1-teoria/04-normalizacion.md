# BatchNorm y LayerNorm

> Mantener estables los valores dentro de la red.

---

## Por qué normalizar por dentro

Estandarizas las entradas para que todas tengan una escala parecida. Pero después de la primera capa los valores vuelven a tomar cualquier escala, y cambian en cada paso. Normalizar **entre capas** permite tasas más altas y redes más profundas.

![Dimensión que normaliza cada una](../0-assets/04-batch-layer.svg)

## BatchNorm

Para cada característica, resta la media **del lote** y divide por su desviación. Luego aplica una escala y un desplazamiento que se aprenden, por si a la red le conviene otra cosa.

```python
bn = nn.BatchNorm1d(1)
x = torch.tensor([[0.0], [10.0]])
bn(x).squeeze(1)    # tensor([-1.0000,  1.0000], grad_fn=<SqueezeBackward1>)
```

Al evaluar no puede depender del lote: podrías predecir un solo ejemplo. Por eso, mientras entrena, guarda un **promedio móvil**:

```python
bn.running_mean    # tensor([0.5000])
```

La media del lote era 5 y el promedio empieza en 0: `0.9 * 0 + 0.1 * 5 = 0.5`. En `eval()` usa esos valores guardados. Son *buffers*: viajan en el `state_dict`.

Consecuencias:

- Olvidar `eval()` hace que tu predicción dependa de los otros ejemplos del lote.
- Con lotes muy pequeños, la media es puro ruido. Con un lote de 1 al entrenar, da error.

## LayerNorm

Normaliza **cada ejemplo** por separado, usando todas sus características. No depende del lote, así que hace lo mismo al entrenar y al evaluar.

```python
ln = nn.LayerNorm(4)
ln(torch.tensor([[1.0, 2.0, 3.0, 4.0]])).detach()
# tensor([[-1.3416, -0.4472,  0.4472,  1.3416]])
```

| | BatchNorm | LayerNorm |
|---|---|---|
| Promedia sobre | Los ejemplos del lote | Las características de un ejemplo |
| Al evaluar | Valores guardados | Igual que al entrenar |
| Lotes pequeños | Mal | Bien |
| Uso típico | Redes convolucionales | Transformers y secuencias |

## Dónde ponerla

El orden clásico es lineal, normalización, activación:

```python
def bloque(entradas: int, salidas: int) -> nn.Sequential:
    """Lineal sin sesgo, BatchNorm y ReLU."""
    return nn.Sequential(
        nn.Linear(entradas, salidas, bias=False), nn.BatchNorm1d(salidas), nn.ReLU()
    )

bloque(20, 64)(torch.randn(8, 20)).shape    # torch.Size([8, 64])
```

`bias=False` porque BatchNorm resta la media y ya tiene su propio desplazamiento: el sesgo no serviría de nada.

No pongas normalización después de la capa de salida.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Decir sobre qué dimensión promedia cada una
- [ ] Explicar qué usa BatchNorm al evaluar
- [ ] Ubicar la normalización en un bloque
- [ ] Elegir según el tamaño de lote

---

[➡️ Siguiente: Aumento de Datos y Ablación](05-combinar-tecnicas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-12](../README.md)
