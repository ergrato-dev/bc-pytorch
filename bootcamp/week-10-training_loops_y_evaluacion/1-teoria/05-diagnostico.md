# Diagnosticar y Reproducir

> Qué revisar cuando no aprende y cuánto confiar en un resultado.

---

## Los errores son silenciosos

Una red con un error suele correr sin quejarse y aprender mal. Sigue un orden:

![Qué revisar, en orden, si el modelo no aprende](../0-assets/05-diagnostico.svg)

## 1. La pérdida inicial

Con C clases debe estar cerca de `ln(C)`. Si vale 15, revisa la escala de las entradas o la inicialización.

## 2. Sobreajustar un lote

La mejor prueba que existe. Toma **un** lote pequeño y entrena solo con él. Una red debe poder memorizar 16 ejemplos:

```python
torch.manual_seed(42)
x, y = torch.randn(16, 10), torch.randint(0, 3, (16,))
modelo = nn.Sequential(nn.Linear(10, 64), nn.ReLU(), nn.Linear(64, 3))
optimizador = torch.optim.AdamW(modelo.parameters(), lr=0.01)

for _ in range(200):
    perdida = nn.CrossEntropyLoss()(modelo(x), y)
    optimizador.zero_grad()
    perdida.backward()
    optimizador.step()

perdida.item() < 0.01    # True
```

Las etiquetas son al azar: no hay nada que aprender, solo memorizar. Si la pérdida **no** llega casi a cero, hay un error en el código, no en los datos.

## 3. Los gradientes

```python
all(p.grad is not None for p in modelo.parameters())    # True
```

Un `None` indica una capa que no participa en `forward` o un grafo cortado con `.detach()` o `.item()`.

## 4. La tasa

Prueba tres valores separados por un factor de 10.

## 5. Los datos

Mira ejemplos **después** de transformarlos, con su etiqueta. Muchos errores están ahí.

## Reproducir

```python
def fijar_semilla(semilla: int) -> None:
    """Fija el azar de PyTorch. Agrega random y NumPy si los usas."""
    torch.manual_seed(semilla)

fijar_semilla(1)
a = nn.Linear(3, 1).weight.detach().clone()
fijar_semilla(1)
torch.equal(a, nn.Linear(3, 1).weight)    # True
```

La misma semilla no garantiza resultados idénticos entre versiones de PyTorch, ni entre CPU y GPU.

## Una corrida no basta

Cambiar la semilla puede mover la exactitud uno o dos puntos. Si el modelo A da 0.91 y el B da 0.92 con una sola semilla, **no sabes cuál es mejor**. Repite con 3 a 5 semillas e informa media y desviación: "0.915 ± 0.008".

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Sobreajustar un lote a propósito
- [ ] Seguir un orden al buscar errores
- [ ] Fijar semillas
- [ ] Informar media y desviación de varias corridas

---

[➡️ Siguiente: Notebook interactivo](notebooks/10_entrenamiento_evaluacion.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-10](../README.md)
