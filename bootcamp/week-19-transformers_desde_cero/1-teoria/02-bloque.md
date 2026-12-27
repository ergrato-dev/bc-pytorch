# El Bloque Transformer

> Atención para mezclar posiciones, una red para pensar en cada una.

---

## Dos pasos con papeles distintos

```
x = x + atención(norma(x))     # las posiciones se comunican
x = x + red(norma(x))          # cada posición procesa lo que recibió
```

- La **atención** mueve información **entre** posiciones.
- La **red** trabaja en cada posición **por separado**: dos capas lineales con una activación en medio, 4 veces más anchas por dentro.

![Un bloque con sus dos atajos](../0-assets/02-bloque.svg)

## Las piezas que ya conoces

| Pieza | Para qué | Semana |
|---|---|:---:|
| Atención con varias cabezas | Elegir qué mirar | 18 |
| Máscara causal | No mirar el futuro | 18 |
| Atajo (`x + ...`) | Que el gradiente llegue al fondo | 11 y 14 |
| LayerNorm | Mantener la escala estable | 12 |

Se usa LayerNorm y no BatchNorm porque normaliza cada posición por su cuenta: no depende del lote ni del relleno.

## El código

```python
class Bloque(nn.Module):
    """Atención causal y red por posición, con norma previa y atajos. [N, T, D] -> [N, T, D]."""

    def __init__(self, dim: int, cabezas: int):
        super().__init__()
        self.cabezas = cabezas
        self.norma_1, self.norma_2 = nn.LayerNorm(dim), nn.LayerNorm(dim)
        self.qkv, self.mezcla = nn.Linear(dim, 3 * dim), nn.Linear(dim, dim)
        self.red = nn.Sequential(nn.Linear(dim, 4 * dim), nn.GELU(), nn.Linear(4 * dim, dim))

    def atencion(self, x: torch.Tensor) -> torch.Tensor:
        N, T, D = x.shape
        q, k, v = (t.view(N, T, self.cabezas, -1).transpose(1, 2) for t in self.qkv(x).chunk(3, dim=-1))
        z = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        return self.mezcla(z.transpose(1, 2).reshape(N, T, D))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = x + self.atencion(self.norma_1(x))
        return x + self.red(self.norma_2(x))

bloque = Bloque(64, 4)
bloque(torch.rand(2, 10, 64)).shape    # torch.Size([2, 10, 64])
```

La entrada y la salida tienen la **misma forma**. Por eso se pueden apilar los que quieras.

## Norma antes o después

El artículo original normalizaba después de sumar. Hoy se normaliza **antes** (*pre-norm*), como aquí: el atajo queda libre de punta a punta y el entrenamiento es más estable.

## ¿Dónde están los parámetros?

```python
def parametros(m: nn.Module) -> int:
    return sum(p.numel() for p in m.parameters())

parametros(bloque.red), parametros(bloque.qkv) + parametros(bloque.mezcla)    # (33088, 16640)
```

La red tiene cerca de dos tercios del total; la atención, el resto.

## Codificador y decodificador

| Tipo | Máscara | Sirve para |
|---|---|---|
| Codificador | Ve todo el texto | Clasificar, buscar (semana 20) |
| Decodificador | Causal | Generar texto (esta semana) |
| Ambos | Uno lee y el otro escribe mirándolo | Traducir, resumir |

El bloque es el mismo: la diferencia principal es `is_causal`.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Decir qué hace la atención y qué hace la red
- [ ] Escribir un bloque con norma previa y atajos
- [ ] Explicar por qué se usa LayerNorm
- [ ] Distinguir codificador de decodificador

---

[➡️ Siguiente: El Modelo Completo](03-modelo-completo.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-19](../README.md)
