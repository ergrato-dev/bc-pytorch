# 📋 Cheat Sheet - Semana 02: Estructuras de Datos y Control de Flujo

> Referencia rápida de sintaxis. Copy-paste ready!

---

## 📋 Listas

```python
lista = [1, 2, 3]

lista[0]        # primer elemento
lista[-1]       # último elemento
lista[1:3]      # slicing
lista[::-1]     # invertida

lista.append(4)         # agrega al final
lista.insert(0, 99)     # inserta en posición
lista.remove(2)         # elimina primera ocurrencia del valor
lista.pop()              # elimina y retorna el último
lista.sort()              # ordena in-place
sorted(lista)              # nueva lista ordenada
len(lista)                  # cantidad de elementos
3 in lista                  # pertenencia
```

---

## 📦 Tuplas

```python
tupla = (1, 2, 3)
unica = (5,)              # coma obligatoria para 1 elemento

x, y, z = tupla            # desempaquetado
primero, *resto = tupla    # desempaquetado con resto

a, b = 1, 2
a, b = b, a                 # swap
```

---

## 🗂️ Diccionarios

```python
d = {"a": 1, "b": 2}

d["a"]                # acceso directo (KeyError si no existe)
d.get("c", "default")  # acceso seguro
d["c"] = 3              # agregar/modificar
del d["a"]               # eliminar
d.pop("b")                # eliminar y retornar

for clave, valor in d.items():
    print(clave, valor)

d.keys()      # vista de claves
d.values()    # vista de valores
d.update({"x": 1})   # agregar/actualizar varias claves
```

---

## 🔀 Conjuntos

```python
s = {1, 2, 3}
vacio = set()        # {} crea un dict, no un set

s.add(4)
s.remove(2)
s.discard(99)         # no lanza error si no existe

a = {1, 2, 3}
b = {2, 3, 4}
a | b     # unión: {1, 2, 3, 4}
a & b     # intersección: {2, 3}
a - b     # diferencia: {1}
a ^ b     # diferencia simétrica: {1, 4}
```

---

## ⚡ Comprehensions

```python
# List comprehension
[x**2 for x in range(5)]
[x for x in range(10) if x % 2 == 0]        # con filtro
["par" if x % 2 == 0 else "impar" for x in range(5)]  # if/else

# Dict comprehension
{x: x**2 for x in range(5)}

# Set comprehension
{x % 3 for x in range(10)}

# Anidada (aplanar matriz)
[n for fila in matriz for n in fila]
```

---

## 🔁 Iteración Avanzada

```python
# enumerate — con índice
for i, valor in enumerate(lista):
    print(i, valor)

for i, valor in enumerate(lista, start=1):   # empezar en 1
    print(i, valor)

# zip — en paralelo
for a, b in zip(lista1, lista2):
    print(a, b)

dict(zip(claves, valores))   # combinar dos listas en dict
```

---

## 🐛 Errores Comunes

### Error 1: Mutar una lista mientras se itera

```python
# ❌ Incorrecto
for n in numeros:
    if n % 2 == 0:
        numeros.remove(n)  # salta elementos

# ✅ Correcto
numeros = [n for n in numeros if n % 2 != 0]
```

### Error 2: Alias en vez de copia

```python
# ❌ Incorrecto
copia = original       # apunta al mismo objeto
copia.append(4)         # también muta 'original'

# ✅ Correcto
copia = original.copy()
```

### Error 3: `{}` para set vacío

```python
# ❌ Incorrecto
vacio = {}    # esto es un dict, no un set

# ✅ Correcto
vacio = set()
```

### Error 4: `KeyError` por acceso directo

```python
# ❌ Incorrecto
valor = d["clave_que_no_existe"]  # KeyError

# ✅ Correcto
valor = d.get("clave_que_no_existe", "default")
```

---

## 🔗 Quick Links

- [Python Docs - Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Glosario Completo](glosario.md)
- [Teoría Week 02](../1-teoria/)

---

_Cheat Sheet Week 02 | Bootcamp PyTorch Zero to Hero_
