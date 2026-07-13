# ⚡ Comprehensions y Control de Flujo

> El estilo idiomático de Python para transformar y filtrar estructuras de datos en una sola línea legible.

---

## 📋 Contenido

- [¿Qué es una Comprehension?](#qué-es-una-comprehension)
- [List Comprehensions](#list-comprehensions)
- [Dict Comprehensions](#dict-comprehensions)
- [Set Comprehensions](#set-comprehensions)
- [Comprehensions Anidadas](#comprehensions-anidadas)
- [`enumerate()` y `zip()`](#enumerate-y-zip)
- [¿Cuándo NO Usar Comprehensions?](#cuándo-no-usar-comprehensions)

---

## ¿Qué es una Comprehension?

Una **comprehension** es una forma compacta de crear una lista, diccionario o conjunto a partir de una secuencia, aplicando una transformación y/o un filtro — en una sola expresión.

```python
# Bucle tradicional
cuadrados = []
for x in range(10):
    cuadrados.append(x ** 2)

# List comprehension equivalente — más corto y pythónico
cuadrados = [x ** 2 for x in range(10)]
```

![Anatomía de una comprehension](../0-assets/05-comprehension-anatomy.svg)

---

## List Comprehensions

### Sintaxis básica

```python
[expresion for elemento in iterable]
```

```python
numeros = [1, 2, 3, 4, 5]

dobles = [n * 2 for n in numeros]           # [2, 4, 6, 8, 10]
strings = [str(n) for n in numeros]         # ["1", "2", "3", "4", "5"]
```

### Con filtro (`if`)

```python
pares = [n for n in numeros if n % 2 == 0]           # [2, 4]
pares_al_cuadrado = [n**2 for n in numeros if n % 2 == 0]  # [4, 16]
```

### Con `if/else` (expresión condicional, no filtro)

```python
# Nota el orden distinto: la condición va ANTES del for
etiquetas = ["par" if n % 2 == 0 else "impar" for n in numeros]
# ["impar", "par", "impar", "par", "impar"]
```

---

## Dict Comprehensions

```python
{clave: valor for elemento in iterable}
```

```python
nombres = ["ana", "carlos", "luis"]

longitudes = {nombre: len(nombre) for nombre in nombres}
# {"ana": 3, "carlos": 6, "luis": 4}

# Invertir un diccionario (clave <-> valor)
original = {"a": 1, "b": 2, "c": 3}
invertido = {v: k for k, v in original.items()}
# {1: "a", 2: "b", 3: "c"}

# Filtrar un diccionario
precios = {"laptop": 1200, "mouse": 25, "monitor": 300}
caros = {producto: precio for producto, precio in precios.items() if precio > 100}
# {"laptop": 1200, "monitor": 300}
```

---

## Set Comprehensions

```python
{expresion for elemento in iterable}
```

```python
palabras = ["python", "es", "genial", "PYTHON", "ES"]

longitudes_unicas = {len(p) for p in palabras}          # {6, 2}
minusculas_unicas = {p.lower() for p in palabras}        # {"python", "es", "genial"}
```

---

## Comprehensions Anidadas

Útiles para trabajar con listas de listas (matrices) — precursor directo de las operaciones con tensores de PyTorch:

```python
matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Aplanar una matriz a una sola lista
aplanada = [numero for fila in matriz for numero in fila]
# [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Transponer una matriz
transpuesta = [[fila[i] for fila in matriz] for i in range(3)]
# [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
```

> ⚠️ Más de 2 niveles de anidamiento suelen ser difíciles de leer — en ese caso, un bucle explícito es más claro.

---

## `enumerate()` y `zip()`

### `enumerate()` — iterar con índice

```python
frutas = ["manzana", "banana", "cereza"]

for indice, fruta in enumerate(frutas):
    print(f"{indice}: {fruta}")
# 0: manzana
# 1: banana
# 2: cereza

# Con comprehension
indexadas = {i: fruta for i, fruta in enumerate(frutas)}
```

### `zip()` — iterar varias secuencias en paralelo

```python
nombres = ["Ana", "Carlos", "Luis"]
edades = [25, 30, 22]

for nombre, edad in zip(nombres, edades):
    print(f"{nombre} tiene {edad} años")

# Crear un diccionario combinando dos listas
personas = dict(zip(nombres, edades))
# {"Ana": 25, "Carlos": 30, "Luis": 22}
```

---

## ¿Cuándo NO Usar Comprehensions?

```python
# ❌ Comprehension ilegible — demasiada lógica en una línea
resultado = [x**2 if x % 2 == 0 else x**3 if x % 3 == 0 else x for x in range(20) if x > 5]

# ✅ Bucle explícito — más claro para lógica compleja
resultado = []
for x in range(20):
    if x <= 5:
        continue
    if x % 2 == 0:
        resultado.append(x ** 2)
    elif x % 3 == 0:
        resultado.append(x ** 3)
    else:
        resultado.append(x)
```

**Regla práctica**: si la comprehension no cabe en una línea razonable (~80 caracteres) o necesitas más de un `if`/`for` para entenderla, usa un bucle tradicional. La legibilidad es más importante que la brevedad.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir list, dict y set comprehensions con filtro
- [ ] Distinguir la sintaxis de filtro (`if` al final) de la expresión condicional (`if/else` al inicio)
- [ ] Aplanar y transponer una matriz con comprehensions anidadas
- [ ] Usar `enumerate()` y `zip()` para iteración avanzada
- [ ] Reconocer cuándo una comprehension deja de ser legible

---

## 🎯 Próximo Paso

Con teoría completa, es hora de practicar. Ve a las [Prácticas Guiadas](../2-practicas/).

---

[⬅️ Anterior: Conjuntos](04-conjuntos.md) | [⬅️ Volver al Índice](README.md) | [🏠 Week-02](../README.md)
