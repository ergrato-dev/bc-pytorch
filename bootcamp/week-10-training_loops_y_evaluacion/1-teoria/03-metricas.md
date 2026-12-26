# Métricas de Clasificación

> Matriz de confusión, precisión, recall y F1.

---

## La exactitud engaña

De 100 compras, 10 son fraude. Un "modelo" que siempre responde "no es fraude" acierta el 90%. No sirve para nada.

Compara siempre con una **línea base**: responder siempre la clase más frecuente.

## Matriz de confusión

Cuenta cada combinación de clase real y clase predicha:

```python
def matriz_confusion(real: torch.Tensor, predicha: torch.Tensor, clases: int) -> torch.Tensor:
    """Filas: clase real. Columnas: clase predicha."""
    return torch.bincount(real * clases + predicha, minlength=clases**2).reshape(clases, clases)

real = torch.tensor([0] * 90 + [1] * 10)
predicha = torch.tensor([0] * 88 + [1] * 2 + [0] * 4 + [1] * 6)
matriz = matriz_confusion(real, predicha, 2)
matriz.tolist()    # [[88, 2], [4, 6]]
```

![Matriz de confusión del ejemplo de fraudes](../0-assets/03-matriz-confusion.svg)

La diagonal son los aciertos. Todo lo demás son errores, y cada casilla es un error distinto.

## Precisión y recall

- **Precisión**: de lo que marqué como fraude, ¿cuánto lo era? Baja si hay falsas alarmas.
- **Recall**: de los fraudes reales, ¿cuántos encontré? Baja si se escapan.

```python
aciertos = matriz.diag().float()
precision = aciertos / matriz.sum(dim=0)
recall = aciertos / matriz.sum(dim=1)
f1 = 2 * precision * recall / (precision + recall)

precision    # tensor([0.9565, 0.7500])
recall       # tensor([0.9778, 0.6000])
f1           # tensor([0.9670, 0.6667])
aciertos.sum() / matriz.sum()    # tensor(0.9400)
```

La exactitud es 94%, pero se escapa el 40% de los fraudes. **F1** resume ambas en un número y es baja si cualquiera de las dos lo es.

> Si una clase nunca se predice, la precisión divide entre cero y da `nan`. Usa `.clamp(min=1)` en el denominador.

## ¿Cuál importa más?

| Situación | Prioriza | Por qué |
|---|---|---|
| Detectar una enfermedad grave | Recall | No encontrarla es mucho peor que repetir un examen |
| Filtrar correo no deseado | Precisión | Perder un correo importante molesta más que ver un anuncio |
| Clases parecidas en costo | F1 macro | Todas las clases cuentan igual |

**Macro** promedia la métrica de cada clase. Una clase rara pesa lo mismo que una común.

## Mover el umbral

Con dos clases puedes cambiar el corte de 0.5. Bajarlo encuentra más positivos (sube el recall) y trae más falsas alarmas (suele bajar la precisión). Elige el umbral con **validación**.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Comparar con una línea base
- [ ] Leer una matriz de confusión
- [ ] Calcular precisión, recall y F1
- [ ] Elegir la métrica según el costo del error

---

[➡️ Siguiente: Parada Temprana y Checkpoints](04-parada-checkpoints.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-10](../README.md)
