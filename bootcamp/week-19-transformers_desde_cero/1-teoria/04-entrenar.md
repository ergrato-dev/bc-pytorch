# Entrenar un Modelo de Lenguaje

> Predecir el siguiente, una y otra vez.

---

## El objetivo ya está en el texto

No hacen falta etiquetas: la respuesta correcta es el símbolo que sigue. Se llama aprendizaje **autosupervisado**.

```python
texto = "la tela es buena"
entrada, objetivo = texto[:-1], texto[1:]
list(zip(entrada, objetivo))[:4]    # [('l', 'a'), ('a', ' '), (' ', 't'), ('t', 'e')]
```

![El objetivo es la entrada corrida un lugar](../0-assets/04-corrimiento.svg)

El corpus completo es una sola tira de ids. Cada lote toma tramos al azar:

```python
def crear_lote(datos: torch.Tensor, n: int, largo: int, g: torch.Generator) -> tuple[torch.Tensor, torch.Tensor]:
    """Tramos al azar. El objetivo es el mismo tramo corrido un símbolo."""
    inicios = torch.randint(0, len(datos) - largo, (n,), generator=g)
    tramos = torch.stack([datos[i : i + largo + 1] for i in inicios])
    return tramos[:, :-1], tramos[:, 1:]

x, y = crear_lote(torch.arange(1000), n=4, largo=16, g=torch.Generator().manual_seed(42))
x.shape, torch.equal(x[:, 1:], y[:, :-1])    # (torch.Size([4, 16]), True)
```

## La receta

- **AdamW** con recorte del gradiente en 1.0.
- **Calentamiento**: la tasa sube durante los primeros pasos. Sin él, los Transformers pueden desestabilizarse al inicio.
- **Descenso** de la tasa hasta el final.

```python
def factor(i: int, iteraciones: int = 800) -> float:
    """Sube en 100 pasos y después baja en línea recta."""
    return min(1, (i + 1) / 100) * (1 - 0.9 * i / iteraciones)

[round(factor(i), 2) for i in (0, 50, 99, 400, 799)]    # [0.01, 0.48, 0.89, 0.55, 0.1]
```

## Perplejidad

La pérdida es un logaritmo y cuesta interpretarla. Su exponencial se llama **perplejidad**: entre cuántas opciones igual de probables duda el modelo.

```python
round(math.exp(math.log(30)), 1)    # 30.0
round(math.exp(0.2), 2)             # 1.22
```

Una perplejidad de 30 con 30 símbolos es adivinar. Una de 1.22 es casi no dudar. Solo se puede comparar entre modelos con el **mismo vocabulario**.

## Línea base: los bigramas

¿Cuánto se logra mirando solo el símbolo anterior? Se cuenta y ya:

```python
def bigramas(datos: torch.Tensor, vocabulario: int) -> torch.Tensor:
    """Logaritmo de la probabilidad de cada símbolo según el anterior."""
    conteo = torch.ones(vocabulario, vocabulario)    # empieza en 1 para evitar ceros
    conteo.index_put_((datos[:-1], datos[1:]), torch.ones(len(datos) - 1), accumulate=True)
    return (conteo / conteo.sum(dim=1, keepdim=True)).log()

ids = torch.tensor([0, 1, 0, 1, 0, 2])
bigramas(ids, 3).exp()[0]    # tensor([0.1667, 0.5000, 0.3333])
```

Si tu Transformer no le gana, no está usando el contexto.

## Validación

Separa **textos completos** que el modelo no haya visto, no tramos de los mismos textos. Si el corpus tiene frases repetidas, quítalas antes de dividir: de lo contrario la validación mide memoria.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Construir la entrada y el objetivo
- [ ] Usar calentamiento y descenso de la tasa
- [ ] Interpretar la perplejidad
- [ ] Comparar contra bigramas

---

[➡️ Siguiente: Generar Texto](05-generar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-19](../README.md)
