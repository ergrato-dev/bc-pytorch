# Parámetros e Inicialización

> Ver qué hay dentro de un modelo y desde dónde empieza.

---

## Inspeccionar

```python
print(modelo)     # estructura

for nombre, p in modelo.named_parameters():
    print(nombre, tuple(p.shape), p.requires_grad)
# 0.weight (32, 3) True
# 0.bias (32,) True
# ...

def contar_parametros(modelo: nn.Module) -> int:
    """Cantidad de parámetros entrenables."""
    return sum(p.numel() for p in modelo.parameters() if p.requires_grad)
```

Para la red `3 -> 32 -> 32 -> 1`:

| Capa | Cuenta | Parámetros |
|---|---|---:|
| `Linear(3, 32)` | 3 × 32 + 32 | 128 |
| `Linear(32, 32)` | 32 × 32 + 32 | 1056 |
| `Linear(32, 1)` | 32 × 1 + 1 | 33 |
| **Total** | | **1217** |

![Conteo de parámetros](../0-assets/04-conteo-parametros.svg)

Con 1217 parámetros y 60 ejemplos, la red puede memorizar en vez de aprender (**sobreajuste**). Compara siempre la pérdida de entrenamiento con la de prueba.

## Por qué no empezar en cero

En la regresión lineal funcionó. En una red con capas ocultas, si todas las neuronas empiezan iguales reciben el mismo gradiente y siguen iguales. Con todos los pesos en cero y ReLU, los pesos ni siquiera reciben gradiente. El azar **rompe la simetría**.

## Inicialización

`nn.Linear` ya se inicializa con valores aleatorios de una escala razonable. Para la mayoría de redes pequeñas no hay que tocarlo. Si lo necesitas:

```python
def inicializar(m: nn.Module) -> None:
    """Inicialización de He para capas seguidas de ReLU."""
    if isinstance(m, nn.Linear):
        nn.init.kaiming_normal_(m.weight, nonlinearity="relu")
        nn.init.zeros_(m.bias)

modelo.apply(inicializar)     # recorre todos los submódulos
```

Si la escala es muy grande, las activaciones explotan capa tras capa; si es muy pequeña, se apagan.

## Reproducibilidad

Los pesos se crean al construir el modelo. Fija la semilla **antes**:

```python
torch.manual_seed(42)
modelo = RedPequena(3, 32, 1)
```

## Congelar

```python
for p in modelo[0].parameters():
    p.requires_grad_(False)
```

Esas capas conservan sus valores. En el ciclo, recorre solo los parámetros con `requires_grad`: los congelados tienen `.grad` en `None`.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Contar los parámetros de una red en papel
- [ ] Explicar por qué los pesos no empiezan iguales
- [ ] Aplicar una inicialización con `apply`
- [ ] Reconocer una señal de sobreajuste

---

[➡️ Siguiente: Modos, Guardar y Cargar](05-guardar-modos.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-07](../README.md)
