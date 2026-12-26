# Dropout

> Apagar neuronas al azar mientras se entrena.

---

## Cómo funciona

Al **entrenar**, cada neurona se apaga con probabilidad `p`, y se sortea de nuevo en cada paso. Al **evaluar**, no hace nada.

![La red en entrenamiento y en evaluación](../0-assets/03-dropout.svg)

Como una neurona no puede contar con que otra esté presente, el conocimiento se reparte. Es parecido a entrenar muchas redes pequeñas y promediarlas.

```python
torch.manual_seed(42)
dropout = nn.Dropout(p=0.5)
x = torch.ones(10_000)

dropout.train()
salida = dropout(x)
salida.unique()                    # tensor([0., 2.])
round(salida.mean().item(), 1)     # 1.0

dropout.eval()
torch.equal(dropout(x), x)         # True
```

## ¿Por qué 2 y no 1?

Si apagas la mitad de las neuronas, la suma que recibe la capa siguiente baja a la mitad. Para compensarlo, las que quedan se multiplican por `1 / (1 - p)`. Así el **promedio** es el mismo al entrenar y al evaluar, y no hay que cambiar nada después.

## Dónde ponerlo

```python
modelo = nn.Sequential(
    nn.Linear(20, 128), nn.ReLU(), nn.Dropout(0.3),
    nn.Linear(128, 64), nn.ReLU(), nn.Dropout(0.3),
    nn.Linear(64, 3),              # sin Dropout después de la salida
)
```

Después de la activación, entre capas ocultas. **Nunca** después de la última capa.

| Valor de `p` | Uso |
|:---:|---|
| 0.1 a 0.2 | Transformers y redes que ya regularizan de otra forma |
| 0.2 a 0.5 | Capas lineales anchas |
| Más de 0.5 | Casi nunca: suele causar subajuste |

## Lo que verás en las curvas

La pérdida de entrenamiento puede quedar **por encima** de la de validación: una se mide con neuronas apagadas y la otra con la red completa. No es un error. Para comparar de verdad, mide entrenamiento también en `eval()`.

## El error clásico

Olvidar `modelo.eval()` al predecir. La señal: la misma entrada da resultados distintos cada vez.

```python
x = torch.randn(1, 20)
modelo.train()
torch.equal(modelo(x), modelo(x))    # False
modelo.eval()
torch.equal(modelo(x), modelo(x))    # True
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Describir qué hace Dropout en cada modo
- [ ] Explicar el factor `1 / (1 - p)`
- [ ] Ubicarlo en la red
- [ ] Reconocer cuándo sobra

---

[➡️ Siguiente: BatchNorm y LayerNorm](04-normalizacion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-12](../README.md)
