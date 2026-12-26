# Diseñar un MLP

> Ancho, profundidad y capa de salida.

---

## Las decisiones

En una red **feedforward** los datos avanzan sin ciclos: cada capa solo recibe lo que produjo la anterior. Un MLP es una feedforward hecha con capas lineales y activaciones.

![Ancho, profundidad y salida de un MLP](../0-assets/01-arquitectura-mlp.svg)

Dos tamaños ya están decididos: la **entrada** es la cantidad de características y la **salida** depende de la tarea. Tú eliges lo de en medio.

## La salida

| Tarea | Salidas | Activación final | Pérdida |
|---|:---:|---|---|
| Predecir una cantidad | 1 | Ninguna | `MSELoss` o `HuberLoss` |
| Una clase entre C | C | Ninguna (logits) | `CrossEntropyLoss` |
| Sí o no | 1 | Ninguna (logit) | `BCEWithLogitsLoss` |
| Varias etiquetas a la vez | una por etiqueta | Ninguna (logits) | `BCEWithLogitsLoss` |

Un error frecuente es terminar con ReLU: el modelo no podrá predecir valores negativos.

## Ancho y profundidad

- **Ancho**: neuronas por capa. Más ancho permite combinar más patrones a la vez.
- **Profundidad**: cantidad de capas. Cada capa construye sobre la anterior.

Los parámetros crecen con el **producto** de anchos vecinos. Duplicar todos los anchos casi cuadruplica los parámetros:

```python
def crear_mlp(entradas: int, ocultas: list[int], salidas: int) -> nn.Sequential:
    """MLP con ReLU entre capas y sin activación final."""
    capas: list[nn.Module] = []
    for ancho in ocultas:
        capas += [nn.Linear(entradas, ancho), nn.ReLU()]
        entradas = ancho
    return nn.Sequential(*capas, nn.Linear(entradas, salidas))

def contar(modelo: nn.Module) -> int:
    """Cantidad de parámetros."""
    return sum(p.numel() for p in modelo.parameters())

contar(crear_mlp(20, [64, 64], 3))      # 5699
contar(crear_mlp(20, [128, 128], 3))    # 19587
```

## Un punto de partida

1. Dos capas ocultas del mismo ancho: 64 o 128.
2. ReLU, AdamW con `1e-3`.
3. Entrena. Si hay **subajuste**, agranda. Si hay **sobreajuste**, primero regulariza (semana 12) y después reduce.

Muchas redes van reduciendo el ancho (128, 64, 32). Es una costumbre razonable, no una regla.

## Capacidad y datos

Una red con más parámetros que ejemplos puede memorizarlos todos. No significa que siempre lo haga ni que esté mal, pero obliga a vigilar la validación.

> No busques "la arquitectura perfecta". Entre anchos de 64 y 128 la diferencia suele ser menor que cambiar la semilla o limpiar mejor los datos.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Elegir salida y pérdida para cada tarea
- [ ] Distinguir ancho y profundidad
- [ ] Escribir un modelo configurable
- [ ] Decidir un punto de partida razonable

---

[➡️ Siguiente: Profundidad y Gradientes](02-profundidad-gradientes.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-11](../README.md)
