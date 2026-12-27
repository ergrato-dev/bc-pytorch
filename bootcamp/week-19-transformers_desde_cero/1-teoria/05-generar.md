# Generar Texto

> Un símbolo a la vez, y qué tan arriesgado ser.

---

## El ciclo

1. Pasa el contexto por el modelo.
2. Toma los puntajes de la **última** posición.
3. Elige un símbolo y agrégalo al contexto.
4. Repite.

![Cada símbolo elegido vuelve a entrar](../0-assets/05-generar.svg)

## Cómo elegir

Tomar siempre el más probable da textos repetidos. Lo normal es **sortear** según las probabilidades, y ajustar el riesgo con la **temperatura**:

```python
puntajes = torch.tensor([2.0, 1.0, 0.0])
(puntajes / 0.5).softmax(dim=0)    # tensor([0.8668, 0.1173, 0.0159])
(puntajes / 1.0).softmax(dim=0)    # tensor([0.6652, 0.2447, 0.0900])
(puntajes / 2.0).softmax(dim=0)    # tensor([0.5065, 0.3072, 0.1863])
```

- **Baja** (0.5): apuesta por lo seguro. Texto correcto y poco variado.
- **1.0**: las probabilidades que aprendió.
- **Alta** (1.5): más variedad y más errores.

Otra opción es **top-k**: se sortea solo entre los `k` mejores, para que nunca salga algo absurdo.

```python
def filtrar_top_k(puntajes: torch.Tensor, k: int) -> torch.Tensor:
    """Deja en -inf todo lo que no esté entre los k mejores."""
    minimo = puntajes.topk(k).values[..., -1:]
    return puntajes.masked_fill(puntajes < minimo, -torch.inf)

filtrar_top_k(puntajes, 2).softmax(dim=0)    # tensor([0.7311, 0.2689, 0.0000])
```

## El código

```python
@torch.no_grad()
def generar(modelo: nn.Module, ids: torch.Tensor, pasos: int, temperatura: float = 1.0) -> torch.Tensor:
    """Agrega pasos símbolos a cada fila de ids [N, T]."""
    for _ in range(pasos):
        puntajes = modelo(ids[:, -modelo.contexto :])[:, -1] / temperatura
        siguiente = torch.multinomial(puntajes.softmax(dim=-1), 1)
        ids = torch.cat([ids, siguiente], dim=1)
    return ids

generar(Transformer(30), torch.zeros(2, 1, dtype=torch.long), pasos=80).shape    # torch.Size([2, 81])
```

El corte `-modelo.contexto` es obligatorio: el modelo no conoce posiciones más allá. Todo lo que quede fuera, para él **no existe**.

## ¿Es bueno lo que genera?

Leer dos frases y decir "se ve bien" no es evaluar. Mide tres cosas sobre 100 textos o más:

| Medida | Pregunta |
|---|---|
| Válidos | ¿Cuántos cumplen las reglas del dominio? |
| Copiados | ¿Cuántos están textuales en entrenamiento? |
| Distintos | ¿Cuántos son diferentes entre sí? |

Un modelo que copia todo tiene 100% de válidos y no aprendió a escribir. Reporta siempre las tres.

## Lo que no hace

El modelo completa patrones: no consulta hechos ni sabe si algo es cierto. Un comentario generado **no** es la opinión de un cliente, y publicarlo como si lo fuera es engañar.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir el ciclo de generación
- [ ] Explicar qué hace la temperatura
- [ ] Medir válidos, copiados y distintos
- [ ] Decir por qué un texto generado no es un hecho

---

[➡️ Siguiente: Notebook interactivo](notebooks/19_transformer.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-19](../README.md)
