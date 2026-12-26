# Medir el Sobreajuste

> La brecha entre lo que memoriza y lo que aprende.

---

## Memorizar no es aprender

Una red grande puede aprender de memoria hasta etiquetas inventadas:

```python
torch.manual_seed(42)
X = torch.randn(100, 20)
y = torch.randint(0, 2, (100,))      # al azar: no hay nada que aprender
modelo = nn.Sequential(nn.Linear(20, 256), nn.ReLU(), nn.Linear(256, 2))
optimizador = torch.optim.AdamW(modelo.parameters(), lr=0.01)
for _ in range(200):
    perdida = nn.CrossEntropyLoss()(modelo(X), y)
    optimizador.zero_grad()
    perdida.backward()
    optimizador.step()

(modelo(X).argmax(1) == y).float().mean()    # tensor(1.)
```

100% en entrenamiento. Con datos nuevos acertaría la mitad, como una moneda.

## La brecha

La **brecha de generalización** es la diferencia entre validación y entrenamiento:

| | Entrenamiento | Validación | Brecha | Diagnóstico |
|---|:---:|:---:|:---:|---|
| A | 0.62 | 0.61 | 0.01 | Subajuste: ni siquiera aprende lo que ve |
| B | 0.91 | 0.89 | 0.02 | Bien |
| C | 1.00 | 0.84 | 0.16 | Sobreajuste |

![La validación mejora y luego empeora al crecer la capacidad](../0-assets/01-brecha.svg)

La brecha sola no decide. B es mejor que A aunque su brecha sea mayor. Lo que buscas es la **mejor validación**; la brecha te dice **qué probar** para lograrla.

## Qué es regularizar

Cualquier cambio que busca mejorar en datos nuevos, aunque empeore en entrenamiento:

| Técnica | Idea | Lección |
|---|---|:---:|
| Más datos | Hay más que memorizar, conviene más aprender el patrón | 1 |
| Parada temprana | No darle tiempo de memorizar | Semana 10 |
| Weight decay | Preferir pesos pequeños | 2 |
| Dropout | No depender de una sola neurona | 3 |
| Aumento de datos | Variaciones que conservan la etiqueta | 5 |
| Modelo más pequeño | Menos espacio para memorizar | Semana 11 |

La normalización (lección 4) busca sobre todo **entrenar mejor**, aunque BatchNorm también regulariza un poco.

## Más datos primero

Nada compite con datos nuevos y correctos. Si tienes un modelo que sobreajusta, entrena con 25%, 50% y 100% de tus datos. Si la validación sigue subiendo al llegar al 100%, conseguir más vale la pena.

## El orden de trabajo

1. Consigue un modelo capaz de sobreajustar. Si no puede, le falta capacidad.
2. Regulariza hasta que la validación deje de mejorar.

Regularizar un modelo que subajusta lo empeora.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Definir la brecha de generalización
- [ ] Distinguir sobreajuste de subajuste con números
- [ ] Explicar qué es regularizar
- [ ] Decir por qué más datos ayudan

---

[➡️ Siguiente: Weight Decay](02-weight-decay.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-12](../README.md)
