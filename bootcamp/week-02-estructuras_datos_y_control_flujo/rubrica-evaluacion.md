# 📊 Rúbrica de Evaluación - Semana 02

> Criterios específicos para evaluar el aprendizaje de estructuras de datos y control de flujo

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 🎯 Evidencias de Aprendizaje

Esta semana se evalúa mediante **3 tipos de evidencia**:

### 1. 🧠 Conocimiento (30%)

Demuestra comprensión de conceptos mediante:

- Notebook de teoría completado con celdas ejecutadas
- Explicaciones en comentarios del código
- Uso correcto de terminología (mutable/inmutable, comprehension, etc.)

#### Criterios de Evaluación

| Nivel | Rango | Criterios |
|-------|-------|-----------|
| **Excelente** | 90-100% | • Explica cuándo usar cada estructura con ejemplos propios<br>• Distingue mutabilidad de listas vs tuplas con precisión<br>• Comprende complejidad de acceso en dict/set vs lista<br>• Escribe comprehensions para casos no triviales |
| **Bueno** | 80-89% | • Comprende las 4 estructuras básicas<br>• Aplica correctamente métodos comunes<br>• Escribe comprehensions simples<br>• Identifica errores de mutabilidad |
| **Suficiente** | 70-79% | • Reconoce las 4 estructuras y su sintaxis<br>• Usa métodos básicos (append, get, add)<br>• Sigue ejemplos del material |
| **Insuficiente** | <70% | • Confunde lista con tupla o dict con set<br>• No usa métodos apropiados<br>• No ejecuta código básico |

#### Conceptos Clave a Evaluar

- [ ] **Listas**: creación, indexing, slicing, métodos (`append`, `insert`, `remove`, `sort`)
- [ ] **Tuplas**: inmutabilidad, empaquetado/desempaquetado
- [ ] **Diccionarios**: acceso, `.get()`, `.items()`, `.keys()`, `.values()`
- [ ] **Conjuntos**: unicidad, unión, intersección, diferencia
- [ ] **Comprehensions**: list, dict y set comprehensions
- [ ] **Iteración avanzada**: `enumerate()`, `zip()`

---

### 2. 💪 Desempeño (40%)

Evaluado mediante las **4 prácticas guiadas**:

#### Criterios Generales

| Nivel | Rango | Criterios |
|-------|-------|-----------|
| **Excelente** | 90-100% | • Elige la estructura de datos correcta para cada problema<br>• Usa comprehensions donde es apropiado<br>• Código limpio, PEP 8<br>• Maneja casos edge (listas vacías, claves inexistentes) |
| **Bueno** | 80-89% | • Código funcional con estructuras apropiadas<br>• Sigue convenciones básicas<br>• Comentarios presentes |
| **Suficiente** | 70-79% | • Código ejecuta sin errores<br>• Estructura básica correcta<br>• Cumple requisitos mínimos |
| **Insuficiente** | <70% | • Código con errores de sintaxis<br>• Estructura de datos incorrecta para el problema<br>• No cumple requisitos |

#### Práctica 1: Listas (25%)

- [ ] Crea y manipula listas (indexing, slicing)
- [ ] Usa métodos (`append`, `insert`, `remove`, `sort`, `reverse`)
- [ ] Aplica list comprehensions simples

#### Práctica 2: Tuplas y Conjuntos (25%)

- [ ] Empaqueta/desempaqueta tuplas correctamente
- [ ] Usa tuplas como valores inmutables
- [ ] Aplica operaciones de conjuntos (unión, intersección, diferencia)
- [ ] Elimina duplicados con sets

#### Práctica 3: Diccionarios (25%)

- [ ] Crea y accede a diccionarios de forma segura (`.get()`)
- [ ] Itera con `.items()`, `.keys()`, `.values()`
- [ ] Modifica y actualiza diccionarios (`.update()`, `del`)
- [ ] Anida estructuras (dict de listas, lista de dicts)

#### Práctica 4: Comprehensions (25%)

- [ ] Escribe list comprehensions con condición
- [ ] Escribe dict comprehensions
- [ ] Escribe set comprehensions
- [ ] Usa comprehensions anidadas cuando corresponde

---

### 3. 📦 Producto: Sistema de Gestión de Inventario (30%)

El **único entregable obligatorio** es el proyecto de inventario.

#### Distribución de Puntos

| Criterio | Peso | Descripción |
|----------|------|-------------|
| **Funcionalidad** | 40% | CRUD de productos y reportes funcionan correctamente |
| **Código Limpio** | 25% | Organización, nombres, PEP 8, uso apropiado de estructuras |
| **Interfaz Usuario** | 20% | Menú claro, manejo de errores, experiencia UX |
| **Documentación** | 15% | README, comentarios, instrucciones de uso |

#### Requisitos Funcionales

##### Obligatorios (70 puntos)

- [ ] **Alta de productos** (15 pts) — agregar producto (nombre, precio, cantidad, categoría) a la lista-inventario
- [ ] **Consulta y búsqueda** (15 pts) — buscar producto por nombre, filtrar por categoría
- [ ] **Actualización y baja** (15 pts) — modificar cantidad/precio, eliminar producto
- [ ] **Reporte con comprehensions** (15 pts) — total del inventario, productos por categoría (usando comprehensions/dict de agregación)
- [ ] **Menú interactivo con bucle principal** (10 pts) — igual que Week 01, con opción de salida

##### Opcionales (30 puntos)

- [ ] **Categorías con sets** (10 pts) — listar categorías únicas usando un set
- [ ] **Alertas de stock bajo** (10 pts) — reportar productos con cantidad menor a un umbral
- [ ] **Extras** (10 pts) — persistencia en archivo, ordenar por precio/cantidad, tests

#### Niveles de Calidad

| Nivel | Puntos | Descripción |
|-------|--------|-------------|
| **Excelente** | 90-100 | Todos los obligatorios + al menos 2 opcionales, uso ejemplar de comprehensions |
| **Bueno** | 80-89 | Todos los obligatorios + 1 opcional, código limpio |
| **Suficiente** | 70-79 | Todos los obligatorios cumplidos, código funcional |
| **Insuficiente** | <70 | Faltan requisitos obligatorios o estructura de datos inapropiada |

---

## ✅ Criterios Mínimos para Aprobar

Para aprobar la Semana 02 debes cumplir:

### Conocimiento (≥70%)

- [ ] Ejecutar el notebook de teoría
- [ ] Explicar con tus palabras la diferencia entre lista, tupla, dict y set

### Desempeño (≥70%)

- [ ] Completar las 4 prácticas guiadas
- [ ] Código ejecutable sin errores de sintaxis

### Producto (≥70%)

- [ ] Proyecto entregado y funcionando
- [ ] Al menos 70 puntos en requisitos funcionales
- [ ] README presente con instrucciones

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

## 📝 Formato de Entrega

- **Formato**: ZIP o repositorio Git
- **Nombre de archivo**: `apellido-nombre-week-02.zip`
- **Fecha límite**: Domingo 23:59 de la semana correspondiente

---

## 🎯 Próximos Pasos

Después de completar Week-02:

1. **Repasa** cuándo usar cada estructura de datos
2. **Prepárate** para Week-03: Funciones, Módulos y Clases
3. Estas estructuras son la base conceptual de los **tensores de PyTorch** (Week 05+)

---

<p align="center">
  <strong>📊 Rúbrica Week 02</strong><br>
  <em>"Bad programmers worry about the code. Good programmers worry about data structures." - Linus Torvalds</em>
</p>

---

_Rúbrica de Evaluación Week 02 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 12/07/2026
