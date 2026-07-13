# 🔀 Conjuntos

> Colecciones no ordenadas de elementos **únicos**. La herramienta ideal para deduplicar y comparar datos.

---

## 📋 Contenido

- [¿Qué es un Conjunto?](#qué-es-un-conjunto)
- [Creación de Conjuntos](#creación-de-conjuntos)
- [Operaciones de Conjuntos](#operaciones-de-conjuntos)
- [Métodos de Conjuntos](#métodos-de-conjuntos)
- [Casos de Uso](#casos-de-uso)

---

## ¿Qué es un Conjunto?

Un **conjunto** (`set`) es una colección **no ordenada** de elementos **únicos** y **hashables** (inmutables: números, strings, tuplas).

```python
numeros = {1, 2, 3, 3, 2, 1}
print(numeros)  # {1, 2, 3} — los duplicados desaparecen automáticamente
```

![Operaciones de conjuntos](../0-assets/04-set-operations.svg)

### Características

- **Sin duplicados**: agregar un elemento repetido no tiene efecto
- **No ordenado**: no hay indexing (`numeros[0]` no funciona)
- **Rápido para pertenencia**: `x in mi_set` es casi instantáneo, igual que en diccionarios

---

## Creación de Conjuntos

```python
# Literal
s1 = {1, 2, 3}

# Constructor set() — necesario para crear un set vacío
vacio = set()    # ¡{} crea un dict vacío, NO un set!

# Desde otras estructuras (elimina duplicados automáticamente)
s2 = set([1, 2, 2, 3, 3, 3])   # {1, 2, 3}
s3 = set("mississippi")         # {'m', 'i', 's', 'p'}

# set comprehension (ver 05-comprehensions-control-flujo.md)
s4 = {x % 3 for x in range(10)}  # {0, 1, 2}
```

---

## Operaciones de Conjuntos

Las operaciones matemáticas de teoría de conjuntos, disponibles como métodos y operadores:

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Unión — todos los elementos de ambos
a | b               # {1, 2, 3, 4, 5, 6}
a.union(b)

# Intersección — elementos en ambos
a & b               # {3, 4}
a.intersection(b)

# Diferencia — en a pero no en b
a - b               # {1, 2}
a.difference(b)

# Diferencia simétrica — en uno u otro, pero no en ambos
a ^ b               # {1, 2, 5, 6}
a.symmetric_difference(b)

# Subconjunto / superconjunto
{1, 2}.issubset(a)      # True
a.issuperset({1, 2})    # True

# Conjuntos disjuntos (sin elementos en común)
a.isdisjoint({100, 200})  # True
```

---

## Métodos de Conjuntos

```python
frutas = {"manzana", "banana"}

frutas.add("cereza")           # agrega un elemento
frutas.remove("banana")        # elimina — KeyError si no existe
frutas.discard("kiwi")         # elimina si existe, sin error si no existe
frutas.pop()                   # elimina y retorna un elemento arbitrario

len(frutas)                    # cantidad de elementos
"manzana" in frutas             # True — pertenencia (muy rápida)
```

---

## Casos de Uso

### 1. Eliminar duplicados de una lista

```python
numeros = [1, 2, 2, 3, 3, 3, 4]
unicos = list(set(numeros))   # [1, 2, 3, 4] (orden no garantizado)
```

### 2. Verificar elementos en común

```python
estudiantes_python = {"ana", "carlos", "luis"}
estudiantes_pytorch = {"carlos", "luis", "maria"}

en_ambos = estudiantes_python & estudiantes_pytorch   # {"carlos", "luis"}
solo_python = estudiantes_python - estudiantes_pytorch  # {"ana"}
```

### 3. Verificación de pertenencia rápida

```python
palabras_prohibidas = {"password", "admin", "root"}

def es_valido(palabra):
    return palabra.lower() not in palabras_prohibidas
```

> ⚠️ **Set vs Diccionario**: `{}` crea un **dict** vacío. Para un set vacío usa siempre `set()`. `{1, 2, 3}` sí es un set (no hay `:`).

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Crear conjuntos y explicar por qué eliminan duplicados
- [ ] Aplicar unión, intersección, diferencia y diferencia simétrica
- [ ] Usar un set para deduplicar una lista
- [ ] Explicar por qué `{}` no crea un set vacío

---

## 🎯 Próximo Paso

Con las 4 estructuras de datos dominadas, aprenderás a combinarlas con control de flujo de forma idiomática: **Comprehensions**.

[➡️ Siguiente: Comprehensions y Control de Flujo](05-comprehensions-control-flujo.md)

---

[⬅️ Anterior: Diccionarios](03-diccionarios.md) | [⬅️ Volver al Índice](README.md) | [🏠 Week-02](../README.md)
