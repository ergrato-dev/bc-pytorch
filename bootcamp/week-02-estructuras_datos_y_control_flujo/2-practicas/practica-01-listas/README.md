# 🏋️ Práctica 01: Listas

> Practica indexing, slicing y métodos de listas en Python.

---

## 🎯 Objetivo

Aplicar creación, indexing, slicing y métodos de listas mediante ejercicios prácticos.

## 📋 Conceptos Clave

- Creación de listas y acceso por índice
- Slicing (rebanado)
- Métodos: `append`, `insert`, `remove`, `sort`, `pop`
- Listas anidadas

## ⏱️ Duración Estimada

**30-40 minutos**

---

## 📝 Instrucciones

### Paso 1: Configuración

1. Navega a la carpeta `starter/`
2. Abre el notebook `practica_01_listas.ipynb`

### Paso 2: Implementación

Completa los ejercicios descomentando y completando el código marcado.

### Paso 3: Verificación

Ejecuta todas las celdas y verifica que los resultados coincidan con los esperados.

---

## 📚 Ejercicios

### Ejercicio 1: Gestión de una Lista de Tareas
Crea una lista de tareas y practica agregar, eliminar y marcar como completadas.

### Ejercicio 2: Slicing de Calificaciones
Dada una lista de calificaciones, extrae las primeras 3, las últimas 3 y la lista invertida.

### Ejercicio 3: Ordenar y Buscar
Ordena una lista de nombres y busca elementos con `index()` e `in`.

### Ejercicio 4: Matriz como Lista Anidada
Recorre una matriz (lista de listas) y calcula la suma de todos sus elementos.

---

## ✅ Criterios de Éxito

- [ ] Listas creadas y modificadas con métodos apropiados
- [ ] Slicing usado correctamente (positivo y negativo)
- [ ] Ordenamiento aplicado sin mutar cuando no corresponde
- [ ] Matriz anidada recorrida correctamente
- [ ] Código ejecuta sin errores

---

## 💡 Tips

1. **`sort()` muta, `sorted()` no**: usa `sorted()` si necesitas conservar el original
2. **Índices negativos**: `lista[-1]` es más claro que `lista[len(lista)-1]`
3. **`.copy()` antes de mutar**: si necesitas conservar la lista original

---

## 🔗 Recursos

- [Teoría: Listas](../../1-teoria/01-listas.md)
- [Python Docs - Lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)

---

[🏠 Volver a Prácticas](../README.md) | [➡️ Siguiente Práctica](../practica-02-tuplas-sets/)
