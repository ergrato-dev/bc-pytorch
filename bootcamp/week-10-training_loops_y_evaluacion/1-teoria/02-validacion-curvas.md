# Validar y Leer Curvas

> Medir con datos que el modelo no vio.

---

## La función de evaluación

```python
@torch.no_grad()
def evaluar(modelo: nn.Module, cargador: DataLoader, criterio: nn.Module) -> tuple[float, float]:
    """Retorna pérdida y exactitud, sin cambiar el modelo."""
    modelo.eval()
    suma, aciertos, cantidad = 0.0, 0, 0
    for x, y in cargador:
        logits = modelo(x)
        suma += criterio(logits, y).item() * len(y)
        aciertos += (logits.argmax(dim=1) == y).sum().item()
        cantidad += len(y)
    return suma / cantidad, aciertos / cantidad
```

Comparada con `entrenar_epoca`: no hay `backward` ni `step`, el modelo está en `eval()` y `@torch.no_grad()` evita guardar el grafo.

> Suma los **aciertos** y divide al final. Promediar la exactitud de cada lote tiene el mismo problema del último lote pequeño.

## El ciclo

```python
for epoca in range(epocas):
    perdida_train = entrenar_epoca(modelo, train, criterio, optimizador)
    perdida_val, exactitud_val = evaluar(modelo, val, criterio)
    historial.append((perdida_train, perdida_val, exactitud_val))
```

Guarda el historial: sin él no puedes graficar las curvas.

## Qué dicen las curvas

![Subajuste, buen ajuste y sobreajuste](../0-assets/02-curvas.svg)

| Lo que ves | Diagnóstico | Qué probar |
|---|---|---|
| Ambas altas | **Subajuste**: el modelo no alcanza a aprender | Más neuronas, más épocas, otra tasa, mejores entradas |
| Ambas bajas y cercanas | Buen ajuste | Medir en prueba |
| Entrenamiento baja, validación sube | **Sobreajuste**: memoriza | Parar antes, más datos, regularizar (semana 12) |
| Validación salta mucho | Validación pequeña o tasa alta | Más datos de validación, menor tasa |

## La pérdida sube y la exactitud no baja

Es normal con sobreajuste. La exactitud solo mira si la clase más probable es la correcta. La pérdida también mira **la seguridad**: el modelo se equivoca en los mismos ejemplos, pero cada vez más convencido.

```python
criterio = nn.CrossEntropyLoss()
y = torch.tensor([1])
criterio(torch.tensor([[1.0, 0.0]]), y)    # tensor(1.3133)
criterio(torch.tensor([[8.0, 0.0]]), y)    # tensor(8.0003)
```

Ambas predicciones están mal por igual para la exactitud.

## Y la prueba

Cada decisión que tomas mirando validación ajusta un poco el modelo a esos datos. Por eso existe la prueba: se mide **una vez**, cuando ya no vas a cambiar nada.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir `evaluar` sin gradientes
- [ ] Reconocer sobreajuste y subajuste en una gráfica
- [ ] Decir qué hacer en cada caso
- [ ] Explicar el uso de validación y prueba

---

[➡️ Siguiente: Métricas de Clasificación](03-metricas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-10](../README.md)
