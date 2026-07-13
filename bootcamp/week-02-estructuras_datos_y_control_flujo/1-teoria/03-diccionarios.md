# 🗂️ Diccionarios

> Pares clave-valor con acceso casi instantáneo. La estructura para modelar información estructurada.

---

## 📋 Contenido

- [¿Qué es un Diccionario?](#qué-es-un-diccionario)
- [Creación de Diccionarios](#creación-de-diccionarios)
- [Acceso y Modificación](#acceso-y-modificación)
- [Iteración sobre Diccionarios](#iteración-sobre-diccionarios)
- [Diccionarios Anidados](#diccionarios-anidados)
- [Métodos Útiles](#métodos-útiles)

---

## ¿Qué es un Diccionario?

Un **diccionario** (`dict`) almacena pares **clave: valor**. Las claves deben ser únicas e inmutables (str, int, tuple); los valores pueden ser de cualquier tipo.

```python
persona = {
    "nombre": "Ana",
    "edad": 25,
    "ciudad": "Bogotá",
}
```

![Estructura de un diccionario](../0-assets/03-dict-structure.svg)

### Características

- **Clave única**: no puede haber dos claves iguales (la última asignación gana)
- **Acceso O(1)**: buscar por clave es casi instantáneo, sin importar el tamaño
- **Desordenado por historia, ordenado por inserción desde Python 3.7+**: mantiene el orden en que se insertaron las claves

---

## Creación de Diccionarios

```python
# Literal
d1 = {"a": 1, "b": 2}

# Constructor dict()
d2 = dict(a=1, b=2)
d3 = dict([("a", 1), ("b", 2)])   # desde lista de tuplas

# Diccionario vacío
vacio = {}          # ¡esto es un dict vacío, no un set!
vacio2 = dict()

# dict comprehension (ver 05-comprehensions-control-flujo.md)
cuadrados = {x: x**2 for x in range(5)}  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

---

## Acceso y Modificación

```python
persona = {"nombre": "Ana", "edad": 25}

# Acceso directo — lanza KeyError si la clave no existe
persona["nombre"]        # "Ana"

# Acceso seguro con .get() — retorna None (o un default) si no existe
persona.get("ciudad")             # None
persona.get("ciudad", "N/A")      # "N/A"

# Agregar o modificar
persona["ciudad"] = "Bogotá"      # agrega la clave si no existe
persona["edad"] = 26              # modifica el valor existente

# Eliminar
del persona["ciudad"]             # elimina la clave (KeyError si no existe)
persona.pop("edad")               # elimina y retorna el valor
persona.pop("inexistente", None)  # con default, no lanza error

# Verificar existencia
"nombre" in persona    # True — verifica sobre las CLAVES
```

---

## Iteración sobre Diccionarios

```python
persona = {"nombre": "Ana", "edad": 25, "ciudad": "Bogotá"}

# Iterar claves (por defecto)
for clave in persona:
    print(clave)

# Iterar claves explícitamente
for clave in persona.keys():
    print(clave)

# Iterar valores
for valor in persona.values():
    print(valor)

# Iterar pares clave-valor (la forma más común)
for clave, valor in persona.items():
    print(f"{clave}: {valor}")
```

---

## Diccionarios Anidados

Estructura muy común para representar datos del mundo real (ej. respuestas de una API):

```python
estudiantes = {
    "ana": {"edad": 25, "cursos": ["Python", "PyTorch"]},
    "carlos": {"edad": 30, "cursos": ["Python"]},
}

estudiantes["ana"]["edad"]           # 25
estudiantes["ana"]["cursos"][0]      # "Python"

# Agregar un curso a Carlos
estudiantes["carlos"]["cursos"].append("NumPy")
```

Lista de diccionarios (patrón muy usado, lo verás en el proyecto de esta semana):

```python
inventario = [
    {"nombre": "Laptop", "precio": 1200.0, "cantidad": 5},
    {"nombre": "Mouse", "precio": 25.0, "cantidad": 50},
]

for producto in inventario:
    print(f"{producto['nombre']}: ${producto['precio']}")
```

---

## Métodos Útiles

```python
persona = {"nombre": "Ana", "edad": 25}

persona.update({"ciudad": "Bogotá", "edad": 26})  # actualiza/agrega varias claves
persona.setdefault("pais", "Colombia")             # agrega solo si NO existe la clave

len(persona)          # cantidad de pares clave-valor
list(persona.keys())  # ["nombre", "edad", "ciudad", "pais"]
persona.clear()       # elimina todos los elementos
```

> 💡 **Contar frecuencias** es uno de los usos más comunes de diccionarios — lo aplicarás en la Práctica 3 y en el proyecto.

```python
palabras = ["python", "es", "genial", "python", "es", "python"]
frecuencia = {}
for palabra in palabras:
    frecuencia[palabra] = frecuencia.get(palabra, 0) + 1
# {"python": 3, "es": 2, "genial": 1}
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Crear diccionarios con literales, `dict()` y comprehensions
- [ ] Acceder de forma segura con `.get()` para evitar `KeyError`
- [ ] Iterar con `.items()`, `.keys()`, `.values()`
- [ ] Modelar datos anidados (dict de dicts, lista de dicts)
- [ ] Implementar un contador de frecuencias con diccionario

---

## 🎯 Próximo Paso

Ahora veremos la estructura para garantizar **unicidad**: **Conjuntos**.

[➡️ Siguiente: Conjuntos](04-conjuntos.md)

---

[⬅️ Anterior: Tuplas](02-tuplas.md) | [⬅️ Volver al Índice](README.md) | [🏠 Week-02](../README.md)
