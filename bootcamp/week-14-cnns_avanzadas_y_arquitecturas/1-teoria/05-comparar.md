# Comparar Arquitecturas

> Parámetros, operaciones, latencia y calidad.

---

## Cuatro medidas distintas

| Medida | Qué limita |
|---|---|
| Parámetros | Tamaño del archivo y memoria de los pesos |
| MACs (multiplicar y sumar) | Cálculo teórico |
| Latencia | Lo que espera el usuario |
| Métrica en validación | Si sirve |

## Parámetros

```python
from torchvision import models

for nombre in ("resnet18", "resnet50", "mobilenet_v3_small", "efficientnet_b0"):
    modelo = models.get_model(nombre, weights=None)
    print(f"{nombre:20} {sum(p.numel() for p in modelo.parameters()) / 1e6:5.1f} M")
```

```
resnet18              11.7 M
resnet50              25.6 M
mobilenet_v3_small     2.5 M
efficientnet_b0        5.3 M
```

`weights=None` crea la red con pesos al azar, sin descargar nada.

## Operaciones

Una convolución aplica todos sus pesos en **cada posición** de la salida. Un *hook* permite ver esa salida sin tocar el modelo:

```python
def contar_macs(modelo: nn.Module, x: torch.Tensor) -> int:
    """MACs de las capas convolucionales y lineales para un lote de 1."""
    total = 0

    def sumar(capa, _entrada, salida):
        nonlocal total
        posiciones = salida[0, 0].numel() if isinstance(capa, nn.Conv2d) else 1
        total += capa.weight.numel() * posiciones

    ganchos = [m.register_forward_hook(sumar) for m in modelo.modules() if isinstance(m, (nn.Conv2d, nn.Linear))]
    with torch.no_grad():
        modelo.eval()(x)
    for gancho in ganchos:
        gancho.remove()
    return total

contar_macs(models.resnet18(), torch.rand(1, 3, 224, 224))    # 1814073344
```

1.8 mil millones por imagen. Con 112x112 píxeles sería cerca de la cuarta parte, con los **mismos** parámetros.

## Latencia

```python
import statistics
import time

def medir_latencia(modelo: nn.Module, x: torch.Tensor, repeticiones: int = 20) -> float:
    """Mediana en milisegundos."""
    modelo.eval()
    tiempos = []
    with torch.inference_mode():
        for _ in range(3):
            modelo(x)    # calentamiento
        for _ in range(repeticiones):
            inicio = time.perf_counter()
            modelo(x)
            tiempos.append((time.perf_counter() - inicio) * 1000)
    return statistics.median(tiempos)
```

- **Calentamiento**: las primeras pasadas son más lentas.
- **Mediana**: una pausa del sistema no arruina la medida.
- En GPU hay que esperar a que termine: `torch.cuda.synchronize()` antes de leer el reloj.

## Elegir

![Calidad contra latencia: solo interesan los del borde](../0-assets/05-comparar.svg)

Dibuja calidad contra latencia. Un modelo que es peor **y** más lento que otro se descarta. Entre los que quedan decide tu límite: "el más preciso que responda en menos de 50 ms".

Con pocos datos y entrenando desde cero, las redes grandes no lucen: una pequeña suele empatar. La semana 15 cambia eso con pesos ya entrenados.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Contar operaciones con hooks
- [ ] Medir latencia correctamente
- [ ] Elegir un modelo con más de un criterio
- [ ] Explicar por qué FLOPs y tiempo no coinciden

---

[➡️ Siguiente: Notebook interactivo](notebooks/14_arquitecturas_modernas.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-14](../README.md)
