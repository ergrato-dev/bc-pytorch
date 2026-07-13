# 📦 Tuplas

> Colecciones ordenadas e **inmutables**. Ideales para datos que no deben cambiar.

---

## 📋 Contenido

- [¿Qué es una Tupla?](#qué-es-una-tupla)
- [Creación de Tuplas](#creación-de-tuplas)
- [Empaquetado y Desempaquetado](#empaquetado-y-desempaquetado)
- [¿Por Qué Usar Tuplas?](#por-qué-usar-tuplas)
- [Tuplas vs Listas](#tuplas-vs-listas)

---

## ¿Qué es una Tupla?

Una **tupla** (`tuple`) es una colección **ordenada** e **inmutable**. Una vez creada, no se puede modificar (ni agregar, ni eliminar, ni cambiar elementos).

```python
coordenadas = (10, 20)
punto_3d = (1.0, 2.5, -3.0)
persona = ("Ana", 25, "Bogotá")
```

![Inmutabilidad de tuplas](../0-assets/02-tuples-immutability.svg)

---

## Creación de Tuplas

```python
# Literal con paréntesis
tupla1 = (1, 2, 3)

# Los paréntesis son opcionales (pero recomendados para claridad)
tupla2 = 1, 2, 3

# Tupla de un solo elemento — la coma es OBLIGATORIA
tupla_unica = (5,)   # tuple
no_es_tupla = (5)    # int, no es tupla — falta la coma

# Constructor tuple()
tupla3 = tuple([1, 2, 3])   # desde una lista
tupla4 = tuple("abc")        # ('a', 'b', 'c')

# Tupla vacía
vacia = ()
```

---

## Empaquetado y Desempaquetado

### Empaquetado (packing)

```python
punto = 10, 20, 30   # Python empaqueta automáticamente en una tupla
```

### Desempaquetado (unpacking)

```python
punto = (10, 20, 30)
x, y, z = punto
print(x, y, z)  # 10 20 30

# Desempaquetado con *  (resto de elementos)
primero, *resto = (1, 2, 3, 4, 5)
print(primero)  # 1
print(resto)    # [2, 3, 4, 5]

*inicio, ultimo = (1, 2, 3, 4, 5)
print(inicio)   # [1, 2, 3, 4]
print(ultimo)   # 5
```

### Intercambio de variables (swap)

```python
a, b = 1, 2
a, b = b, a   # swap sin variable temporal, usando tuplas
print(a, b)   # 2 1
```

### Retorno múltiple de funciones

```python
def dividir(a, b):
    cociente = a // b
    resto = a % b
    return cociente, resto   # empaqueta en tupla

c, r = dividir(17, 5)   # desempaqueta
print(f"Cociente: {c}, Resto: {r}")  # Cociente: 3, Resto: 2
```

---

## ¿Por Qué Usar Tuplas?

1. **Inmutabilidad = seguridad**: garantiza que los datos no cambien accidentalmente
2. **Rendimiento**: las tuplas son ligeramente más rápidas y ocupan menos memoria que las listas
3. **Claves de diccionario**: solo objetos inmutables pueden ser claves de un `dict` — las tuplas sí, las listas no
4. **Datos heterogéneos fijos**: coordenadas `(x, y)`, registros `(nombre, edad, ciudad)`

```python
# Tupla como clave de diccionario (válido)
distancias = {
    (0, 0): 0,
    (1, 1): 1.41,
}

# Lista como clave (inválido — TypeError: unhashable type)
# distancias = {[0, 0]: 0}  # ❌ Error
```

---

## Tuplas vs Listas

| Característica | Lista (`list`) | Tupla (`tuple`) |
|---|---|---|
| Mutable | ✅ Sí | ❌ No |
| Sintaxis | `[1, 2, 3]` | `(1, 2, 3)` |
| Uso típico | Colección que crece/cambia | Datos fijos, registros |
| Como clave de dict | ❌ No (unhashable) | ✅ Sí (hashable) |
| Rendimiento | Ligeramente más lento | Ligeramente más rápido |

```python
# ❌ Las tuplas no se pueden modificar
punto = (1, 2)
# punto[0] = 99  # TypeError: 'tuple' object does not support item assignment

# ✅ Si necesitas cambiarla, crea una nueva tupla
punto = (99, punto[1])
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Crear tuplas y explicar por qué son inmutables
- [ ] Empaquetar y desempaquetar tuplas, incluyendo con `*`
- [ ] Usar tuplas para retornar múltiples valores de una función
- [ ] Explicar por qué una tupla puede ser clave de diccionario y una lista no
- [ ] Decidir cuándo usar lista vs tupla en un problema dado

---

## 🎯 Próximo Paso

Ahora veremos la estructura clave-valor más usada de Python: **Diccionarios**.

[➡️ Siguiente: Diccionarios](03-diccionarios.md)

---

[⬅️ Anterior: Listas](01-listas.md) | [⬅️ Volver al Índice](README.md) | [🏠 Week-02](../README.md)
