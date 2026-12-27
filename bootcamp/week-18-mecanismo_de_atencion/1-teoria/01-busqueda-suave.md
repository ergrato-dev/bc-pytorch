# La Atención como Búsqueda

> Una consulta, varias claves y una mezcla de valores.

---

## El cuello de botella

La GRU de la semana 17 lee 100 pasos y entrega **un** vector. Todo lo que importa debe caber ahí y sobrevivir al viaje. La atención propone otra cosa: guarda los estados de todos los pasos y, al responder, **vuelve a mirarlos**.

## Un diccionario que no es exacto

Un diccionario de Python busca una clave idéntica:

```python
precios = {"camisa": 60, "pantalón": 90}
precios["camisa"]    # 60
```

La atención busca por **parecido** y retorna una mezcla. Hay tres piezas:

| Pieza | Pregunta que responde |
|---|---|
| **Consulta** (*query*) | ¿Qué estoy buscando? |
| **Clave** (*key*) | ¿Qué ofrece cada elemento? |
| **Valor** (*value*) | ¿Qué entrega si lo elijo? |

![La consulta se compara con cada clave y mezcla los valores](../0-assets/01-busqueda.svg)

## Paso a paso

Tres prendas descritas por dos rasgos (formal, abrigo) y su precio:

```python
claves = torch.tensor([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])    # camisa, buzo, saco
valores = torch.tensor([60.0, 80.0, 200.0])
consulta = torch.tensor([3.0, 0.0])    # busco algo formal

puntajes = claves @ consulta
puntajes                # tensor([3., 0., 3.])
pesos = puntajes.softmax(dim=0)
pesos                   # tensor([0.4879, 0.0243, 0.4879])
```

1. **Puntaje**: producto punto entre la consulta y cada clave. Mide cuánto se parecen.
2. **Pesos**: softmax los vuelve positivos y hace que sumen 1.
3. **Resultado**: promedio de los valores con esos pesos.

```python
round((pesos @ valores).item(), 1)    # 128.8
```

La camisa y el saco se reparten casi todo; el buzo apenas aporta. Una consulta más grande concentra más los pesos:

```python
(claves @ torch.tensor([1.0, 3.0])).softmax(dim=0)    # tensor([0.0351, 0.2595, 0.7054])
```

## ¿Por qué no elegir solo el mejor?

Porque `argmax` no tiene gradiente útil. Una mezcla suave sí: la red aprende **qué buscar** ajustando los pesos con retropropagación, como cualquier capa.

## Resumir una secuencia

El uso más simple es reemplazar "el último estado" por una mezcla de todos. La consulta es un vector que se aprende:

```python
class ResumenAtencion(nn.Module):
    """Mezcla los pasos de una secuencia. [N, T, D] -> [N, D] y pesos [N, T]."""

    def __init__(self, dim: int):
        super().__init__()
        self.consulta = nn.Linear(dim, 1)

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
        pesos = self.consulta(x)[..., 0].softmax(dim=1)
        return (pesos[..., None] * x).sum(dim=1), pesos

resumen, pesos = ResumenAtencion(16)(torch.rand(4, 100, 16))
resumen.shape, pesos.shape    # (torch.Size([4, 16]), torch.Size([4, 100]))
```

El primer paso queda a **un salto** del resultado, no a 100. Por eso el gradiente no se desvanece en el camino.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Nombrar qué hacen consulta, clave y valor
- [ ] Calcular puntajes, pesos y resultado a mano
- [ ] Explicar por qué se usa softmax y no el máximo
- [ ] Decir por qué la atención no olvida el primer paso

---

[➡️ Siguiente: Producto Escalado](02-producto-escalado.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-18](../README.md)
