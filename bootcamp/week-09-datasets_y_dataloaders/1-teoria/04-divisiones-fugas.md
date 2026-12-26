# Dividir sin Fugas

> Entrenamiento, validación y prueba.

---

## Tres conjuntos

| Conjunto | Uso | Proporción común |
|---|---|:---:|
| Entrenamiento | Ajustar los pesos | 70-80% |
| Validación | Elegir modelo, tasa y cuándo parar | 10-15% |
| Prueba | Medir una vez, al final | 10-15% |

```python
datos = TensorDataset(torch.randn(100, 2), torch.randint(0, 2, (100,)))
semilla = torch.Generator().manual_seed(42)
train, val, test = random_split(datos, [0.7, 0.15, 0.15], generator=semilla)
len(train), len(val), len(test)    # (70, 15, 15)
```

`random_split` no copia los datos: devuelve `Subset`, una lista de índices sobre el original (`train.indices`).

## Mantener la proporción de clases

Si una clase tiene pocos ejemplos, el azar puede dejarla fuera de validación. Una división **estratificada** conserva las proporciones:

```python
from sklearn.model_selection import train_test_split

y = torch.tensor([0] * 90 + [1] * 10)
train_idx, resto = train_test_split(range(100), test_size=0.3, stratify=y, random_state=42)
y[resto].bincount()    # tensor([27,  3])
```

## Fuga de datos

Hay fuga cuando el entrenamiento recibe información que no tendría al predecir de verdad. El resultado parece excelente y falla al usarlo.

![Las estadísticas salen solo de entrenamiento](../0-assets/04-division-datos.svg)

| Fuga | Cómo evitarla |
|---|---|
| Media, mediana o vocabulario calculados con todo | Divide **primero**; calcula solo con entrenamiento |
| La misma persona, producto o foto en dos conjuntos | Divide por grupo, no por fila |
| Datos del futuro para predecir el pasado | Divide por fecha |
| Una columna que se conoce después del resultado | Quítala: por ejemplo, "motivo de devolución" para predecir devoluciones |
| Filas duplicadas | Elimínalas antes de dividir |

## El orden correcto

1. Elimina duplicados.
2. Divide.
3. Calcula estadísticas y vocabularios **con entrenamiento**.
4. Aplica esos mismos valores a los tres conjuntos.

```python
X = torch.randn(100, 2) * 5 + 20
indices = torch.randperm(100, generator=torch.Generator().manual_seed(42))
train, test = indices[:80], indices[80:]
media, desviacion = X[train].mean(dim=0), X[train].std(dim=0)
Z = (X - media) / desviacion
torch.allclose(Z[train].mean(dim=0), torch.zeros(2), atol=1e-5)    # True
torch.allclose(Z[test].mean(dim=0), torch.zeros(2), atol=1e-5)     # False
```

Que la media de prueba no sea exactamente 0 es lo correcto.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar para qué sirve cada conjunto
- [ ] Dividir con una semilla
- [ ] Mantener la proporción de clases
- [ ] Detectar fugas de datos

---

[➡️ Siguiente: Transformar, Cargar y Repetir](05-transformaciones-rendimiento.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-09](../README.md)
