# Funciones y Argumentos

> Cómo recibe datos una función y qué errores evitar.

---

## Parámetros y argumentos

Un **parámetro** es el nombre en la definición. Un **argumento** es el valor que pasas al llamar.

```python
def precio_final(precio, descuento=0.0, *, impuesto=0.19):
    return precio * (1 - descuento) * (1 + impuesto)

precio_final(100)                       # 119.0
precio_final(100, 0.1)                  # 107.1
precio_final(100, impuesto=0.0)         # 100.0
```

- `descuento` tiene valor por defecto: es opcional.
- Todo lo que va después de `*` se pasa **solo por nombre**. `precio_final(100, 0.1, 0.19)` da `TypeError`.

Los argumentos solo por nombre hacen legible la llamada: `impuesto=0.0` se entiende, un `0.0` suelto no.

![Partes de una firma](../0-assets/01-firma-funcion.svg)

## `*args` y `**kwargs`

Reciben una cantidad variable de argumentos. `args` es una tupla y `kwargs` un diccionario.

```python
def resumen(*valores, **opciones):
    decimales = opciones.get("decimales", 2)
    return round(sum(valores) / len(valores), decimales)

resumen(4, 5, 7)                # 5.33
resumen(4, 5, 7, decimales=1)   # 5.3
```

Los mismos símbolos **desempaquetan** al llamar:

```python
notas = [4, 5, 7]
config = {"decimales": 0}
resumen(*notas, **config)       # 5.0
```

En PyTorch verás este patrón en `nn.Sequential(*capas)`.

## Retornar varios valores

```python
def rango(valores):
    return min(valores), max(valores)

minimo, maximo = rango([3, 9, 1])   # 1, 9
```

La función retorna una tupla y la llamada la desempaqueta.

## El valor por defecto mutable

Los valores por defecto se crean **una sola vez**, al definir la función.

```python
# ❌ Todas las llamadas comparten la misma lista
def agregar(item, lista=[]):
    lista.append(item)
    return lista

agregar("a")   # ['a']
agregar("b")   # ['a', 'b']

# ✅ None como señal, y una lista nueva en cada llamada
def agregar(item, lista=None):
    if lista is None:
        lista = []
    lista.append(item)
    return lista
```

## Alcance de las variables

Python busca un nombre en este orden: función local, función que la contiene, módulo y nombres internos (**LEGB**: Local, Enclosing, Global, Built-in). Una asignación dentro de la función crea una variable local.

```python
tasa = 0.1

def cambiar():
    tasa = 0.5      # variable local, no toca la global
    return tasa

cambiar()           # 0.5
tasa                # 0.1
```

Prefiere recibir datos por parámetro y devolverlos con `return`. Una función que no depende de variables globales es más fácil de probar.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Definir parámetros opcionales y solo por nombre
- [ ] Explicar qué contienen `args` y `kwargs`
- [ ] Evitar valores por defecto mutables
- [ ] Predecir qué variable usa una función

---

[➡️ Siguiente: Type Hints, Docstrings y Funciones como Valores](02-type-hints-funciones-valor.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-03](../README.md)
