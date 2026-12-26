# Optimizadores: SGD y Momentum

> El ciclo con `torch.optim` y la memoria del momentum.

---

## Lo que hacías a mano

```python
with torch.no_grad():
    for p in modelo.parameters():
        p -= tasa * p.grad
modelo.zero_grad()
```

Eso es **SGD**, descenso de gradiente estocástico. `torch.optim` lo trae hecho, junto con variantes mejores:

```python
torch.manual_seed(42)
X = torch.randn(64, 3)
y = X.sum(dim=1, keepdim=True)
modelo = nn.Linear(3, 1)
criterio = nn.MSELoss()
optimizador = torch.optim.SGD(modelo.parameters(), lr=0.1)

for paso in range(100):
    perdida = criterio(modelo(X), y)
    optimizador.zero_grad()
    perdida.backward()
    optimizador.step()

perdida.item() < 1e-6    # True
```

![Las cinco líneas del ciclo y qué cambia cada una](../0-assets/03-ciclo-optimizador.svg)

- `zero_grad()` borra los gradientes anteriores. Sin él se **suman**.
- `backward()` calcula los gradientes. No cambia los pesos.
- `step()` cambia los pesos. No calcula gradientes.

El optimizador guarda referencias a los parámetros. Créalo **después** del modelo, y uno nuevo por cada modelo.

## La tasa de aprendizaje

Es el ajuste más importante.

| Síntoma | Causa probable |
|---|---|
| La pérdida sube, oscila mucho o da `nan` | Tasa muy alta |
| Baja, pero muy despacio | Tasa muy baja |
| Baja rápido y se estanca pronto | Algo alta: prueba a reducirla con el tiempo |

Búscala en escala logarítmica: 1, 0.1, 0.01, 0.001.

## Momentum

SGD solo mira el gradiente actual. En un valle estrecho rebota de lado a lado. El momentum guarda una **velocidad** que acumula los gradientes anteriores:

```
velocidad = momentum * velocidad + gradiente
peso      = peso - tasa * velocidad
```

Los rebotes se cancelan y el avance constante se suma. El valor habitual es 0.9:

```python
optimizador = torch.optim.SGD(modelo.parameters(), lr=0.01, momentum=0.9)
```

Con 0.9, un gradiente constante termina avanzando hasta 10 veces más por paso. Por eso, al agregar momentum, suele hacer falta bajar la tasa.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir el ciclo con un optimizador
- [ ] Explicar qué hace cada llamada
- [ ] Describir el momentum
- [ ] Reconocer una tasa muy alta o muy baja

---

[➡️ Siguiente: Adam y AdamW](04-adam-adamw.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-08](../README.md)
