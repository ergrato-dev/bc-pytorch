# Regla de la Cadena y Acumulación

> Qué hace `backward` por dentro y por qué los gradientes se suman.

---

## Regla de la cadena

Si `x` afecta a `u` y `u` afecta a `y`, las sensibilidades se **multiplican**:

```
dy/dx = dy/du * du/dx
```

En el ejemplo anterior:

```
perdida = error²              d perdida / d error      = 2 * error = -6
error = prediccion - real     d error / d prediccion   = 1
prediccion = w * entrada + b  d prediccion / d w       = entrada = 3
                              d prediccion / d b       = 1

d perdida / d w = -6 * 1 * 3 = -18
d perdida / d b = -6 * 1 * 1 = -6
```

Ir desde la pérdida hacia atrás permite reutilizar el `-6` para `w` y para `b`. Eso es la **retropropagación** (backpropagation).

![Regla de la cadena](../0-assets/03-regla-cadena.svg)

## Varios caminos se suman

```python
x = torch.tensor(2.0, requires_grad=True)
y = x * 3 + x ** 2       # x participa dos veces
y.backward()
x.grad                   # 3 + 2*2 = 7
```

## Los gradientes se acumulan

`backward()` **suma** a lo que ya hay en `.grad`, no lo reemplaza:

```python
w = torch.tensor(1.0, requires_grad=True)
(w * 2).backward()
w.grad           # tensor(2.)
(w * 2).backward()
w.grad           # tensor(4.): 2 + 2

w.grad = None    # reinicio
```

Por eso todo ciclo de entrenamiento limpia los gradientes en cada paso. Olvidarlo no da error: el modelo aprende mal.

## La salida debe ser un escalar

```python
v = torch.tensor([1.0, 2.0, 3.0], requires_grad=True)
(v ** 2).backward()
# RuntimeError: grad can be implicitly created only for scalar outputs
(v ** 2).sum().backward()
v.grad           # tensor([2., 4., 6.])
```

Una función de pérdida resume el error de todos los ejemplos en un número: por eso se usa `mean()` o `sum()` antes de `backward()`.

## Forma del gradiente

`p.grad` tiene **siempre** la misma forma que `p`: hay una derivada por número. Si `W` es `(3, 5)`, su gradiente también.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Aplicar la regla de la cadena en dos pasos
- [ ] Predecir `.grad` después de dos `backward()`
- [ ] Reducir a escalar antes de `backward()`
- [ ] Decir qué forma tiene un gradiente

---

[➡️ Siguiente: Controlar el Registro de Gradientes](04-control-gradientes.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-06](../README.md)
