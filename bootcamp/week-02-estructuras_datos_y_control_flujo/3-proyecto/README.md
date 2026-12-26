# 🚀 Proyecto Semana 02: Sistema de Gestión de Inventario

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: Este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 📋 Tabla de Contenidos

- [Objetivos](#-objetivos)
- [Descripción](#-descripción)
- [Requisitos](#-requisitos)
- [Instrucciones](#-instrucciones)
- [Evaluación](#-evaluación)
- [Entrega](#-entrega)
- [Tips](#-tips)

---

## 🎯 Objetivos

Al completar este proyecto serás capaz de:

1. **Modelar información estructurada** usando una lista de diccionarios
2. **Implementar operaciones CRUD** (crear, leer, actualizar, eliminar) sobre esa estructura
3. **Aplicar comprehensions** para generar reportes y agregaciones
4. **Usar sets** para obtener valores únicos (categorías)
5. **Combinar estructuras de datos con control de flujo** para resolver un problema real

---

## 📄 Descripción

Crearás un **sistema de inventario** de consola que permite gestionar productos (nombre, precio, cantidad, categoría) mediante un menú interactivo.

### Problema a Resolver

Una tienda pequeña necesita una herramienta simple para llevar el control de su inventario: qué productos tiene, cuántos, a qué precio, y detectar cuándo un producto se está agotando.

### Solución Propuesta

Una aplicación de consola con:
- Inventario representado como **lista de diccionarios**
- Menú de opciones (agregar, buscar, actualizar, eliminar, reportes)
- Reportes generados con **comprehensions** (valor total, por categoría)
- Categorías únicas obtenidas con un **set**

---

## 🧭 Tu dominio

Los ejemplos de este documento usan una tienda, que no se asigna a nadie. Tu entrega usa el **dominio que te asignó el instructor** en la semana 01: al menos 8 elementos y 3 categorías propios de ese dominio, y un menú que hable de él. Las claves del diccionario (`nombre`, `precio`, `cantidad`, `categoria`) no cambian. Ejemplo para una biblioteca: libros, costo de reposición, ejemplares y género.

---

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Alta de Productos (15 pts)

Implementa `agregar_producto(inventario, nombre, precio, cantidad, categoria)`. Agrega el producto a la lista y lo retorna:

```
{'nombre': 'Laptop', 'precio': 1200.0, 'cantidad': 5, 'categoria': 'Electrónica'}
```

**Criterios**:
- [ ] Cada producto se representa como diccionario con las 4 claves
- [ ] Se agrega correctamente a la lista `inventario`
- [ ] Valida que precio y cantidad sean números no negativos
- [ ] Los datos son de tu dominio: 8 elementos y 3 categorías como mínimo

#### R2: Consulta y Búsqueda (15 pts)

| Función | Retorna |
|---|---|
| `buscar_por_nombre(inventario, nombre)` | El producto encontrado, o `None` |
| `filtrar_por_categoria(inventario, categoria)` | La lista de productos de esa categoría |

Buscar `"LAPTOP"` y `"laptop"` da el mismo resultado.

**Criterios**:
- [ ] Búsqueda por nombre funciona (insensible a mayúsculas)
- [ ] Filtro por categoría usa **list comprehension**
- [ ] Maneja el caso de producto no encontrado

#### R3: Actualización y Baja (15 pts)

| Función | Retorna |
|---|---|
| `actualizar_cantidad(inventario, nombre, nueva_cantidad)` | `True` si actualizó, `False` si el producto no existe |
| `eliminar_producto(inventario, nombre)` | `True` si eliminó, `False` si el producto no existe |

Pista: ya tienes una función que encuentra un producto por su nombre.

**Criterios**:
- [ ] Actualización de cantidad y/o precio funciona
- [ ] Eliminación funciona correctamente
- [ ] Retorna indicación de éxito/fracaso, sin crashear si el producto no existe

#### R4: Reporte con Comprehensions (15 pts)

| Función | Retorna |
|---|---|
| `valor_total_inventario(inventario)` | La suma de precio × cantidad de todos los productos |
| `totales_por_categoria(inventario)` | Un diccionario de categoría a valor total |

Con una laptop (1200.0 × 5), un mouse (25.0 × 50) y un cuaderno (3.5 × 200):

```
Valor total: 7950.0
{'Electrónica': 7250.0, 'Papelería': 700.0}
```

**Criterios**:
- [ ] Valor total del inventario calculado con comprehension/generator expression
- [ ] Categorías únicas obtenidas con **set comprehension**
- [ ] Totales por categoría usando **dict comprehension**

#### R5: Menú Interactivo con Bucle Principal (10 pts)

El programa muestra este menú, ejecuta la opción y vuelve a mostrarlo hasta que el usuario sale:

```
================================
   GESTIÓN DE INVENTARIO
================================
1. Agregar producto
2. Buscar producto
3. Actualizar cantidad
4. Eliminar producto
5. Ver reporte
6. Salir
================================
Elige una opción (1-6):
```

**Criterios**:
- [ ] Menú claro con las 6 opciones
- [ ] Bucle permite múltiples operaciones sin reiniciar
- [ ] Opción de salir funciona correctamente

### Opcionales (30 puntos) 🌟

#### O1: Categorías con Sets (10 pts)

`categorias_unicas(inventario)` retorna el conjunto de categorías presentes, sin repetidos.

#### O2: Alertas de Stock Bajo (10 pts)

`productos_stock_bajo(inventario, umbral=5)` retorna los nombres de los productos con cantidad menor al umbral.

#### O3: Extras (10 pts)

- Guardar/cargar inventario desde un archivo JSON
- Ordenar productos por precio o cantidad
- Tests automatizados con `assert`

---

## 🚀 Instrucciones de Desarrollo

### Fase 1: Modelo de Datos (20 min)

1. Define la estructura de un producto (diccionario)
2. Crea el inventario inicial (lista vacía o con datos de ejemplo)

### Fase 2: Funciones CRUD (60 min)

1. Implementa `agregar_producto()`
2. Implementa `buscar_por_nombre()` y `filtrar_por_categoria()`
3. Implementa `actualizar_cantidad()` y `eliminar_producto()`
4. Prueba cada función individualmente

### Fase 3: Reportes con Comprehensions (40 min)

1. Implementa `valor_total_inventario()`
2. Implementa `totales_por_categoria()` con set + dict comprehension
3. Implementa `categorias_unicas()`

### Fase 4: Menú y Bucle Principal (40 min)

1. Crea `mostrar_menu()`
2. Conecta cada opción del menú con su función correspondiente
3. Implementa el bucle principal con opción de salida

### Fase 5: Testing y Documentación (30 min)

1. Prueba todas las operaciones con datos de ejemplo
2. Prueba casos edge (inventario vacío, producto inexistente)
3. Documenta con docstrings y crea README.md de entrega

---

## 📊 Evaluación

Ver [rubrica-evaluacion.md](../rubrica-evaluacion.md#3--producto-sistema-de-gestión-de-inventario-30) para detalles completos.

### Distribución de Puntos

| Criterio | Peso | Puntos |
|----------|------|--------|
| **Funcionalidad** | 40% | 40 pts |
| **Código Limpio** | 25% | 25 pts |
| **Interfaz Usuario** | 20% | 20 pts |
| **Documentación** | 15% | 15 pts |
| **Total** | 100% | **100 pts** |

---

## 📦 Entrega

### Estructura de Archivos

```
apellido-nombre-week-02/
├── README.md                 # Descripción y reflexión
├── inventario.ipynb          # Notebook o inventario.py
└── capturas/                 # Screenshots (opcional)
```

### Plataforma y Fecha

- **Formato**: ZIP o repositorio Git
- **Nombre**: `apellido-nombre-week-02.zip`
- **Fecha límite**: Domingo 23:59

---

## 💡 Tips y Consejos

### Estrategia de Desarrollo

1. **Empieza con datos de ejemplo**: crea 3-4 productos hardcodeados para probar tus funciones antes de construir el menú
2. **Una función a la vez**: prueba `agregar_producto()` antes de pasar a `buscar_por_nombre()`
3. **Comprehensions al final**: primero haz que funcione con bucles, luego refactoriza a comprehension si mejora la legibilidad

### Errores Comunes

```python
# ❌ Modificar la lista mientras se itera (bug sutil)
for producto in inventario:
    if producto["cantidad"] == 0:
        inventario.remove(producto)  # puede saltar elementos

# ✅ Filtrar con comprehension (crea lista nueva)
inventario = [p for p in inventario if p["cantidad"] > 0]
```

```python
# ❌ Comparación de strings sensible a mayúsculas
if producto["categoria"] == categoria:  # "Ropa" != "ropa"

# ✅ Normalizar antes de comparar
if producto["categoria"].lower() == categoria.lower():
```

---

## 🔗 Recursos de Apoyo

### Material del Curso

- [Teoría: Listas](../1-teoria/01-listas.md)
- [Teoría: Diccionarios](../1-teoria/03-diccionarios.md)
- [Teoría: Conjuntos](../1-teoria/04-conjuntos.md)
- [Teoría: Comprehensions](../1-teoria/05-comprehensions-control-flujo.md)

### Documentación Python

- [Data Structures Tutorial](https://docs.python.org/3/tutorial/datastructures.html)

---

## ❓ FAQ

### ¿Puedo usar librerías externas?

Para este proyecto, usa solo Python estándar. Si quieres persistir a archivo, el módulo `json` (estándar) está permitido.

### ¿Debo usar notebook o script `.py`?

Cualquiera de los dos es válido. El starter incluye un notebook (`inventario.ipynb`) porque es el formato que usamos en el bootcamp, pero si prefieres un script `.py` también se acepta.

### Si termino antes, ¿qué hago?

1. Implementa los opcionales
2. Agrega más validaciones
3. Escribe tests con `assert`

---

## 🎓 Criterios de Éxito

Antes de entregar, verifica:

- [ ] El programa ejecuta sin errores
- [ ] Las 5 operaciones CRUD funcionan
- [ ] El reporte usa comprehensions (no solo bucles)
- [ ] El menú es claro y permite múltiples operaciones
- [ ] Has probado casos edge (inventario vacío, producto inexistente, cantidad negativa)

---

<p align="center">
  <strong>🚀 ¡Éxito con tu Proyecto!</strong><br>
  <em>"Bad programmers worry about the code. Good programmers worry about data structures." - Linus Torvalds</em>
</p>

---

_Proyecto Week 02 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 12/07/2026
