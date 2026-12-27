# Evaluar, Calibrar y Entregar

> Que un 90% de confianza signifique 90%.

---

## La comparación

El fine-tuning se compara con la **sonda lineal**, no con el azar. Mismas particiones, 3 semillas y todas las épocas elegidas con validación. Si la mejora es menor que la desviación, quédate con la sonda: es más simple y más barata de mantener.

## Confianza creíble

Un modelo está **calibrado** si, de las veces que dice 80%, acierta el 80%. Las redes ajustadas con pocos datos suelen confiar demasiado. Importa cuando la confianza decide algo: "si pasa de 90%, aprobar sin revisar".

El **ECE** agrupa las predicciones por confianza y promedia la diferencia con la exactitud de cada grupo:

```python
def ece(logits: torch.Tensor, y: torch.Tensor, grupos: int = 10) -> float:
    """Error de calibración esperado, entre 0 y 1."""
    confianza, clase = logits.softmax(dim=1).max(dim=1)
    acierto = (clase == y).float()
    indice = (confianza * grupos).long().clamp(max=grupos - 1)
    total = 0.0
    for g in range(grupos):
        dentro = indice == g
        if dentro.any():
            total += dentro.float().mean() * (acierto[dentro].mean() - confianza[dentro].mean()).abs()
    return float(total)

logits = torch.tensor([[4.0, 0.0]]).repeat(10, 1)    # siempre 98% seguro
y = torch.tensor([0] * 6 + [1] * 4)                  # acierta 6 de 10
round(ece(logits, y), 2)    # 0.38
```

![Un modelo que confía demasiado](../0-assets/05-calibracion.svg)

## Temperatura

Divide los logits por un número `T` aprendido **en validación**. Con `T > 1` la confianza baja. No cambia qué clase gana, así que la exactitud queda igual:

```python
def ajustar_temperatura(logits: torch.Tensor, y: torch.Tensor) -> float:
    """Temperatura que minimiza la pérdida en validación."""
    log_t = torch.zeros(1, requires_grad=True)
    optimizador = torch.optim.LBFGS([log_t], lr=0.1, max_iter=100)

    def cierre():
        optimizador.zero_grad()
        perdida = nn.functional.cross_entropy(logits / log_t.exp(), y)
        perdida.backward()
        return perdida

    optimizador.step(cierre)
    return log_t.exp().item()

t = ajustar_temperatura(logits, y)
t > 5                              # True
round(ece(logits / t, y), 2)       # 0.0
```

## Entregar

Un archivo de pesos solo no sirve: hay que saber qué arquitectura es, qué clases predice y cómo preparar la imagen.

```python
paquete = {
    "arquitectura": "resnet18",
    "clases": ["a", "b", "c"],
    "lado": 224,
    "media": [0.485, 0.456, 0.406],
    "desviacion": [0.229, 0.224, 0.225],
    "temperatura": 1.7,
    "pesos": {},    # red.state_dict()
}
```

Solo textos, números, listas y tensores: así se puede cargar con `weights_only=True`. Al terminar, carga el paquete en un proceso nuevo y comprueba que da las **mismas** predicciones.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Comparar con la línea base correcta
- [ ] Calcular el error de calibración
- [ ] Ajustar una temperatura
- [ ] Guardar todo lo que hace falta para predecir

---

[➡️ Siguiente: Notebook interactivo](notebooks/16_fine_tuning.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-16](../README.md)
