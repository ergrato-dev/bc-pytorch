# El Ciclo Completo

> Una función para entrenar una época y un promedio bien hecho.

---

## Tres bloques

Todo entrenamiento repite lo mismo en cada época:

![Cada época entrena, evalúa y decide](../0-assets/01-ciclo-completo.svg)

Separar cada bloque en una función permite reutilizarlo con cualquier modelo y cualquier dato.

## Entrenar una época

```python
def entrenar_epoca(
    modelo: nn.Module, cargador: DataLoader, criterio: nn.Module, optimizador: torch.optim.Optimizer
) -> float:
    """Recorre los datos una vez. Retorna la pérdida promedio por ejemplo."""
    modelo.train()
    suma, cantidad = 0.0, 0
    for x, y in cargador:
        perdida = criterio(modelo(x), y)
        optimizador.zero_grad()
        perdida.backward()
        optimizador.step()
        suma += perdida.item() * len(y)
        cantidad += len(y)
    return suma / cantidad
```

Tres detalles importan:

1. **`modelo.train()`** al inicio. Después de evaluar, el modelo queda en modo evaluación.
2. **`.item()`** extrae un número de Python. Si acumulas el tensor, guardas también su grafo.
3. **Ponderar por `len(y)`**. `criterio` devuelve el promedio del lote, y el último lote suele ser más pequeño:

```python
perdidas, tamanos = [1.0, 1.0, 4.0], [32, 32, 4]
sum(perdidas) / 3                                              # 2.0
sum(p * n for p, n in zip(perdidas, tamanos)) / sum(tamanos)   # 1.1764...
```

El promedio simple da demasiado peso a los 4 ejemplos del último lote.

## Usarla

```python
torch.manual_seed(42)
X = torch.randn(500, 2)
y = (X[:, 0] * X[:, 1] > 0).long()
cargador = DataLoader(TensorDataset(X, y), batch_size=32, shuffle=True)

modelo = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 2))
criterio = nn.CrossEntropyLoss()
optimizador = torch.optim.AdamW(modelo.parameters(), lr=0.01)

historial = [entrenar_epoca(modelo, cargador, criterio, optimizador) for _ in range(20)]
historial[-1] < 0.15 < historial[0]    # True
```

La función no sabe qué modelo entrena ni de dónde vienen los datos. Esa es la idea.

## ¿Pérdida por paso o por época?

La pérdida de cada lote salta mucho, porque cada lote es distinto. Para decidir, mira el promedio de la época. La pérdida por paso sirve para detectar problemas temprano: un `nan` o una subida brusca.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir `entrenar_epoca`
- [ ] Explicar por qué se llama a `modelo.train()`
- [ ] Promediar la pérdida ponderando por lote
- [ ] Decir para qué sirve `.item()`

---

[➡️ Siguiente: Validar y Leer Curvas](02-validacion-curvas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-10](../README.md)
