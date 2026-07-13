# 🏋️ Práctica 04: Comprehensions

> Practica list, dict y set comprehensions, además de `enumerate()` y `zip()`.

---

## 🎯 Objetivo

Escribir comprehensions idiomáticas para transformar y filtrar estructuras de datos.

## 📋 Conceptos Clave

- List comprehensions con filtro
- Dict y set comprehensions
- Comprehensions anidadas
- `enumerate()` y `zip()`

## ⏱️ Duración Estimada

**40-50 minutos**

---

## 📝 Instrucciones

### Paso 1: Configuración

1. Navega a la carpeta `starter/`
2. Abre el notebook `practica_04_comprehensions.ipynb`

### Paso 2: Implementación

Completa los ejercicios descomentando y completando el código marcado.

### Paso 3: Verificación

Ejecuta todas las celdas y verifica que los resultados coincidan con los esperados.

---

## 📚 Ejercicios

### Ejercicio 1: Filtrar y Transformar
Usa list comprehension para filtrar números pares y elevarlos al cuadrado.

### Ejercicio 2: Dict Comprehension
Crea un diccionario de longitudes de palabras a partir de una lista.

### Ejercicio 3: Aplanar una Matriz
Usa comprehension anidada para aplanar una lista de listas.

### Ejercicio 4: `zip()` y `enumerate()`
Combina dos listas en un diccionario y numera los elementos de una lista.

---

## ✅ Criterios de Éxito

- [ ] List comprehension con filtro (`if`) implementada correctamente
- [ ] Dict comprehension implementada correctamente
- [ ] Matriz aplanada con comprehension anidada
- [ ] `zip()` y `enumerate()` usados apropiadamente

---

## 💡 Tips

1. **Legibilidad primero**: si la comprehension no cabe en una línea razonable, usa un bucle
2. **El orden importa**: `[x for x in y if condicion]` (filtro) vs `[x if condicion else z for x in y]` (expresión condicional)
3. **`zip()` se detiene en el iterable más corto**: ten cuidado si las listas tienen longitudes distintas

---

## 🔗 Recursos

- [Teoría: Comprehensions y Control de Flujo](../../1-teoria/05-comprehensions-control-flujo.md)
- [Python Docs - List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)

---

[⬅️ Práctica Anterior](../practica-03-diccionarios/) | [🏠 Volver a Prácticas](../README.md) | [➡️ Ir al Proyecto](../../3-proyecto/)
