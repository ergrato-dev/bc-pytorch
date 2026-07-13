# 📖 Glosario - Semana 02: Estructuras de Datos y Control de Flujo

> Definiciones de términos clave de la semana para referencia rápida.

---

## Índice Alfabético

[C](#c) | [D](#d) | [E](#e) | [F](#f) | [H](#h) | [I](#i) | [L](#l) | [M](#m) | [S](#s) | [T](#t) | [U](#u) | [Z](#z)

---

## C

### Comprehension
Sintaxis compacta para crear una lista, diccionario o conjunto a partir de un iterable.

```python
cuadrados = [x**2 for x in range(5)]
```

---

## D

### Desempaquetado (unpacking)
Asignar los elementos de una tupla/lista a múltiples variables en una sola línea.

```python
x, y = (10, 20)
```

### Diccionario (dict)
Colección de pares clave-valor, con acceso por clave en tiempo casi constante.

```python
persona = {"nombre": "Ana", "edad": 25}
```

---

## E

### Empaquetado (packing)
Agrupar varios valores en una tupla automáticamente.

```python
punto = 10, 20   # empaquetado implícito
```

### `enumerate()`
Función que retorna pares (índice, elemento) al iterar una secuencia.

```python
for i, valor in enumerate(["a", "b"]):
    print(i, valor)
```

---

## F

### `.get()`
Método de diccionario para acceso seguro que retorna un valor por defecto si la clave no existe.

```python
persona.get("ciudad", "N/A")
```

---

## H

### Hashable
Un objeto es hashable si su valor no cambia (inmutable) y puede usarse como clave de diccionario o elemento de un set. Ejemplos: `int`, `str`, `tuple`. Las listas NO son hashables.

---

## I

### Inmutable
Que no puede modificarse después de creado. Las tuplas y strings son inmutables; las listas y diccionarios son mutables.

### Indexing
Acceso a un elemento de una secuencia por su posición numérica.

```python
lista[0]    # primer elemento
lista[-1]   # último elemento
```

### `.items()`
Método de diccionario que retorna pares (clave, valor) para iterar.

```python
for clave, valor in persona.items():
    print(clave, valor)
```

---

## L

### Lista (list)
Colección ordenada y mutable de elementos, que permite duplicados.

```python
numeros = [1, 2, 3]
```

---

## M

### Mutable
Que puede modificarse después de creado. Listas, diccionarios y sets son mutables.

---

## S

### Set (conjunto)
Colección no ordenada de elementos únicos, con operaciones de teoría de conjuntos (unión, intersección, diferencia).

```python
numeros = {1, 2, 3}
```

### Slicing
Extraer una sub-secuencia de una lista/tupla/string usando `[inicio:fin:paso]`.

```python
lista[1:3]    # elementos en índice 1 y 2
lista[::-1]   # invertida
```

---

## T

### Tupla (tuple)
Colección ordenada e inmutable de elementos.

```python
coordenadas = (10, 20)
```

---

## U

### Unión, Intersección, Diferencia
Operaciones de conjuntos: `|` (unión, todos los elementos), `&` (intersección, en ambos), `-` (diferencia, en el primero pero no el segundo).

---

## Z

### `zip()`
Función que combina varios iterables en paralelo, elemento por elemento.

```python
list(zip([1, 2], ["a", "b"]))   # [(1, "a"), (2, "b")]
```

---

## Referencias Cruzadas

- **Listas** → Ver [01-listas.md](../1-teoria/01-listas.md)
- **Tuplas** → Ver [02-tuplas.md](../1-teoria/02-tuplas.md)
- **Diccionarios** → Ver [03-diccionarios.md](../1-teoria/03-diccionarios.md)
- **Conjuntos** → Ver [04-conjuntos.md](../1-teoria/04-conjuntos.md)
- **Comprehensions** → Ver [05-comprehensions-control-flujo.md](../1-teoria/05-comprehensions-control-flujo.md)
- **Cheat Sheet** → Ver [cheat-sheet.md](cheat-sheet.md)

---

<p align="center">
  <strong>📖 Glosario Week 02</strong><br>
  <em>"Bad programmers worry about the code. Good programmers worry about data structures." - Linus Torvalds</em>
</p>

---

[⬅️ Volver a Week-02](../README.md) | [📋 Cheat Sheet](cheat-sheet.md)
