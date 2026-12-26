# Derivadas y Gradientes

> Medir cuánto cambia un resultado al mover una entrada.

---

## La derivada como sensibilidad

La derivada de `f` en `x` responde: si muevo `x` un poquito, ¿cuánto y hacia dónde cambia `f`?

Se puede aproximar moviendo `x` de verdad:

```python
def f(x):
    return x ** 2

h = 1e-3
x = 3.0
(f(x + h) - f(x - h)) / (2 * h)    # 6.0 aproximadamente
```

Cerca de `x = 3`, si `x` sube 0.01, `f` sube cerca de 0.06. La derivada exacta de `x²` es `2x`, que en 3 vale 6.

| Función | Derivada |
|---|---|
| `c` (constante) | `0` |
| `a * x` | `a` |
| `x ** 2` | `2 * x` |
| `exp(x)` | `exp(x)` |
| `log(x)` | `1 / x` |

- Derivada **positiva**: si `x` sube, `f` sube.
- Derivada **negativa**: si `x` sube, `f` baja.
- Derivada **cero**: `f` está plana ahí, por ejemplo en un mínimo.

## Varias entradas: el gradiente

Con más de una entrada hay una derivada por cada una, dejando fijas las demás. Son las **derivadas parciales**.

```python
def g(w, b):
    return (w * 2 + b - 7) ** 2
```

El **gradiente** es el vector con todas las parciales. Apunta hacia donde `g` **sube** más rápido. Para reducir un error se camina en sentido contrario:

```
parámetro nuevo = parámetro - tasa * gradiente
```

![Derivada como pendiente](../0-assets/01-derivada-pendiente.svg)

## Por qué no usar diferencias finitas

El método de mover cada entrada exige evaluar la función dos veces **por parámetro**. Un modelo con un millón de parámetros necesitaría dos millones de evaluaciones por paso. Autograd obtiene todas las derivadas con un recorrido hacia adelante y uno hacia atrás.

Las diferencias finitas siguen siendo útiles para **comprobar** un gradiente.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Interpretar el signo de una derivada
- [ ] Aproximar una derivada con diferencias finitas
- [ ] Decir hacia dónde apunta el gradiente
- [ ] Explicar por qué se resta el gradiente

---

[➡️ Siguiente: El Grafo de Cómputo y `backward`](02-grafo-backward.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-06](../README.md)
