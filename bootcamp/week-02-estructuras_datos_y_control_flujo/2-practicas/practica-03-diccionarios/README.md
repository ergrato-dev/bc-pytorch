# 🏋️ Práctica 03: Diccionarios

> Practica creación, acceso seguro e iteración sobre diccionarios.

---

## 🎯 Objetivo

Aplicar diccionarios para modelar información estructurada y contar frecuencias.

## 📋 Conceptos Clave

- Acceso seguro con `.get()`
- Iteración con `.items()`, `.keys()`, `.values()`
- Diccionarios anidados
- Contador de frecuencias

## ⏱️ Duración Estimada

**40-50 minutos**

---

## 📝 Instrucciones

### Paso 1: Configuración

1. Navega a la carpeta `starter/`
2. Abre el notebook `practica_03_diccionarios.ipynb`

### Paso 2: Implementación

Completa los ejercicios descomentando y completando el código marcado.

### Paso 3: Verificación

Ejecuta todas las celdas y verifica que los resultados coincidan con los esperados.

---

## 📚 Ejercicios

### Ejercicio 1: Agenda de Contactos
Crea un diccionario de contactos (nombre → teléfono) y practica agregar, buscar y actualizar.

### Ejercicio 2: Contador de Frecuencias
Cuenta cuántas veces aparece cada palabra en un texto.

### Ejercicio 3: Diccionario Anidado
Modela un catálogo de estudiantes con sus cursos usando un dict de dicts.

### Ejercicio 4: Invertir un Diccionario
Invierte un diccionario clave↔valor (clave-valor → valor-clave).

---

## ✅ Criterios de Éxito

- [ ] Diccionarios creados y accedidos de forma segura (`.get()`)
- [ ] Iteración correcta con `.items()`
- [ ] Estructura anidada (dict de dicts) modelada correctamente
- [ ] Contador de frecuencias implementado sin librerías externas

---

## 💡 Tips

1. **`.get(clave, default)`**: evita `KeyError` en accesos inciertos
2. **`.setdefault()`**: útil para inicializar valores solo si la clave no existe
3. **Las claves deben ser inmutables**: strings, números o tuplas — nunca listas

---

## 🔗 Recursos

- [Teoría: Diccionarios](../../1-teoria/03-diccionarios.md)
- [Python Docs - Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)

---

[⬅️ Práctica Anterior](../practica-02-tuplas-sets/) | [🏠 Volver a Prácticas](../README.md) | [➡️ Siguiente Práctica](../practica-04-comprehensions/)
