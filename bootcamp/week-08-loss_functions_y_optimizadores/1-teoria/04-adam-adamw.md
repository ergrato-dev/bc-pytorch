# Adam y AdamW

> Un paso adaptado a cada parámetro.

---

## El problema de una sola tasa

Si un parámetro recibe gradientes de 100 y otro de 0.01, ninguna tasa sirve para ambos. Adam ajusta el paso **de cada parámetro**.

Guarda dos promedios móviles por parámetro:

```
m = promedio de los gradientes             (dirección, como momentum)
v = promedio de los gradientes al cuadrado (tamaño típico)
peso = peso - tasa * m / (raíz(v) + eps)
```

Al dividir por el tamaño típico, el paso queda cerca de `tasa` sin importar la escala del gradiente:

```python
pesos = nn.Parameter(torch.zeros(2))
adam = torch.optim.Adam([pesos], lr=0.1)
pesos.grad = torch.tensor([100.0, 0.01])
adam.step()
pesos.data    # tensor([-0.1000, -0.1000])
```

![Trayectorias de SGD, momentum y Adam en un valle alargado](../0-assets/04-trayectorias.svg)

## AdamW

*Weight decay* empuja los pesos hacia cero en cada paso para reducir el sobreajuste (semana 12). En `Adam` ese empuje se mezcla con el gradiente y queda reescalado; `AdamW` lo aplica **aparte**, y funciona mejor. Si usas weight decay, elige AdamW:

```python
modelo = nn.Sequential(nn.Linear(3, 16), nn.ReLU(), nn.Linear(16, 1))
optimizador = torch.optim.AdamW(modelo.parameters(), lr=1e-3, weight_decay=0.01)
```

## ¿Cuál uso?

| Optimizador | Tasa inicial | Comentario |
|---|:---:|---|
| `AdamW` | `1e-3` | Opción por defecto; tolera tasas imperfectas |
| `SGD` con momentum | `1e-2` a `1e-1` | Muy usado en visión; pide ajustar la tasa y un scheduler |
| `SGD` | `1e-1` | Para entender y para problemas simples |

## Grupos de parámetros

Cada parte del modelo puede tener su propia tasa. Lo usarás en transfer learning:

```python
optimizador = torch.optim.AdamW([
    {"params": modelo[0].parameters(), "lr": 1e-4},
    {"params": modelo[2].parameters()},
], lr=1e-3)
[g["lr"] for g in optimizador.param_groups]    # [0.0001, 0.001]
```

## Comparar con justicia

1. **Misma inicialización**: repite `torch.manual_seed` antes de crear cada modelo.
2. **Mismos datos** y misma cantidad de pasos.
3. **Tasa buscada para cada uno**. Comparar Adam y SGD con la misma tasa no dice nada: 0.001 es normal para Adam y muy poco para SGD.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar qué guarda Adam por parámetro
- [ ] Decir por qué se prefiere AdamW si hay weight decay
- [ ] Usar grupos de parámetros
- [ ] Comparar optimizadores de forma justa

---

[➡️ Siguiente: Schedulers y Recorte de Gradiente](05-schedulers.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-08](../README.md)
