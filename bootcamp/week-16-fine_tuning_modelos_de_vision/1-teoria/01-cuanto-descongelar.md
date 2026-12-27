# Cuánto Descongelar

> De la cabeza hacia atrás, y solo si hace falta.

---

## Más que la cabeza

En la semana 15 el cuerpo quedó fijo. En el **fine-tuning** algunas capas del cuerpo siguen aprendiendo, a partir de lo que ya saben.

Las últimas etapas son las más específicas de ImageNet. Por eso se descongela **de atrás hacia adelante**:

![Se descongela desde la cabeza hacia la entrada](../0-assets/01-descongelar.svg)

```python
ETAPAS = ["layer1", "layer2", "layer3", "layer4"]

def descongelar(red: nn.Module, etapas: int) -> nn.Module:
    """Deja entrenables la cabeza y las últimas etapas de una ResNet."""
    activas = ("fc", *ETAPAS[len(ETAPAS) - etapas :])
    for nombre, p in red.named_parameters():
        p.requires_grad = nombre.startswith(activas)
    return red

def entrenables(red: nn.Module) -> int:
    return sum(p.numel() for p in red.parameters() if p.requires_grad)

red = models.resnet18(weights=None)
red.fc = nn.Linear(512, 3)
entrenables(descongelar(red, 0))    # 1539
entrenables(descongelar(red, 1))    # 8395267
entrenables(descongelar(red, 4))    # 11168515
```

Una sola etapa pasa de mil parámetros a más de 8 millones. Con pocas imágenes el riesgo de sobreajuste crece igual de rápido.

## Cuándo ayuda

| Situación | Qué esperar |
|---|---|
| Imágenes parecidas a ImageNet, pocas | La sonda lineal empata o gana |
| Imágenes distintas, pocas | Ajustar 1 o 2 etapas suele ayudar |
| Muchas imágenes | Ajustar todo suele ganar |

En el notebook de esta semana, con 200 dígitos ampliados, la sonda queda cerca de 85% y el fine-tuning la supera por varios puntos. Con las fotos de la semana 15 esa ventaja no aparece: los insectos ya estaban en ImageNet.

## Olvido

Si das pasos muy grandes, el cuerpo pierde lo que sabía antes de aprender lo nuevo. Se llama **olvido catastrófico**. Las señales: la pérdida sube en los primeros pasos y la validación queda por debajo de la sonda.

Se evita con tasas bajas (lección 2), calentamiento (lección 3) y entrenando **primero la cabeza**. Una cabeza al azar envía gradientes ruidosos al cuerpo; si ya aprendió algo, el daño es menor.

## Receta en dos fases

1. Cuerpo congelado: entrena la cabeza unas épocas.
2. Descongela la última etapa, con una tasa 10 veces menor, y sigue.
3. Si la validación mejora, prueba una etapa más. Si no, quédate donde estabas.

Al descongelar, **crea un optimizador nuevo** o agrega el grupo con `add_param_group`.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Nombrar las etapas de una ResNet
- [ ] Descongelar las últimas n etapas
- [ ] Elegir según parecido y cantidad de datos
- [ ] Explicar el olvido

---

[➡️ Siguiente: Tasas por Etapa](02-tasas-por-etapa.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-16](../README.md)
