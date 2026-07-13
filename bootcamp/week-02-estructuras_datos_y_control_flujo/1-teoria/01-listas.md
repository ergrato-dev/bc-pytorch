# 📋 Listas

> La estructura de datos más usada en Python: colecciones ordenadas y mutables.

---

## 📋 Contenido

- [¿Qué es una Lista?](#qué-es-una-lista)
- [Creación de Listas](#creación-de-listas)
- [Indexing y Slicing](#indexing-y-slicing)
- [Métodos de Listas](#métodos-de-listas)
- [Listas Anidadas](#listas-anidadas)
- [Copiar Listas](#copiar-listas)

---

## ¿Qué es una Lista?

Una **lista** (`list`) es una colección **ordenada** y **mutable** de elementos. Puede contener elementos de distintos tipos, y permite duplicados.

```python
numeros = [1, 2, 3, 4, 5]
nombres = ["Ana", "Carlos", "Ana"]  # Duplicados permitidos
mixta = [1, "dos", 3.0, True]        # Tipos mixtos permitidos
vacia = []
```

### Características

- **Ordenada**: mantiene el orden de inserción
- **Mutable**: se puede modificar después de crearla
- **Permite duplicados**: `[1, 1, 2]` es válido
- **Indexable**: acceso por posición con `[]`

---

## Creación de Listas

```python
# Literal
lista1 = [1, 2, 3]

# Constructor list()
lista2 = list("Python")       # ['P', 'y', 't', 'h', 'o', 'n']
lista3 = list(range(5))       # [0, 1, 2, 3, 4]

# list comprehension (ver 05-comprehensions-control-flujo.md)
lista4 = [x for x in range(5)]
```

---

## Indexing y Slicing

![Operaciones sobre listas](../0-assets/01-lists-operations.svg)

### Indexing (acceso por posición)

```python
frutas = ["manzana", "banana", "cereza", "durazno"]

frutas[0]    # "manzana" (primer elemento)
frutas[-1]   # "durazno" (último elemento)
frutas[-2]   # "cereza" (penúltimo)
```

### Slicing (rebanado)

```python
frutas[1:3]   # ["banana", "cereza"] — desde índice 1 hasta 3 (excluyente)
frutas[:2]    # ["manzana", "banana"] — desde el inicio
frutas[2:]    # ["cereza", "durazno"] — hasta el final
frutas[::2]   # ["manzana", "cereza"] — cada 2 elementos
frutas[::-1]  # ["durazno", "cereza", "banana", "manzana"] — invertida
```

---

## Métodos de Listas

```python
numeros = [3, 1, 4, 1, 5]

# Agregar elementos
numeros.append(9)          # [3, 1, 4, 1, 5, 9] — al final
numeros.insert(0, 100)     # [100, 3, 1, 4, 1, 5, 9] — en posición específica
numeros.extend([2, 6])     # agrega varios elementos al final

# Eliminar elementos
numeros.remove(1)          # elimina la PRIMERA ocurrencia del valor 1
numeros.pop()               # elimina y retorna el último elemento
numeros.pop(0)               # elimina y retorna el elemento en índice 0

# Ordenar
numeros.sort()               # ordena en el lugar (in-place), ascendente
numeros.sort(reverse=True)   # descendente
ordenada = sorted(numeros)   # retorna una NUEVA lista ordenada (no muta)

# Otros
len(numeros)                 # cantidad de elementos
numeros.count(1)             # cuántas veces aparece 1
numeros.index(4)             # índice de la primera aparición de 4
numeros.reverse()             # invierte el orden in-place
3 in numeros                  # True/False — pertenencia
```

> ⚠️ `sort()` y `reverse()` modifican la lista **in-place** y retornan `None`. `sorted()` retorna una lista nueva sin modificar la original.

---

## Listas Anidadas

Una lista puede contener otras listas — útil para representar matrices o datos tabulares (precursor de los tensores de PyTorch):

```python
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

matriz[0]      # [1, 2, 3] — primera fila
matriz[0][1]   # 2 — elemento en fila 0, columna 1
matriz[1][2]   # 6

# Recorrer una matriz
for fila in matriz:
    for elemento in fila:
        print(elemento, end=" ")
```

---

## Copiar Listas

```python
original = [1, 2, 3]

# ❌ Esto NO copia, ambas variables apuntan a la misma lista
referencia = original
referencia.append(4)
print(original)  # [1, 2, 3, 4] — ¡también cambió!

# ✅ Copia superficial (shallow copy)
copia = original.copy()
copia2 = list(original)
copia3 = original[:]

copia.append(99)
print(original)  # sin cambios
```

> Para listas anidadas, `.copy()` es una copia **superficial**: las sublistas siguen siendo compartidas. Para copia profunda usa `copy.deepcopy()`.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Crear listas con literales, `list()` y comprehensions
- [ ] Usar indexing y slicing para acceder a elementos
- [ ] Aplicar métodos comunes (`append`, `remove`, `sort`)
- [ ] Explicar la diferencia entre `sort()` y `sorted()`
- [ ] Copiar una lista correctamente evitando aliasing

---

## 🎯 Próximo Paso

Ahora que dominas las listas (mutables), es hora de conocer su contraparte inmutable: **Tuplas**.

[➡️ Siguiente: Tuplas](02-tuplas.md)

---

[⬅️ Volver al Índice](README.md) | [🏠 Week-02](../README.md)
