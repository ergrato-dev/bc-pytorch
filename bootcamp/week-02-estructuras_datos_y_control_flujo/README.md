# 📅 Semana 02: Estructuras de Datos y Control de Flujo

> Listas, tuplas, diccionarios y conjuntos: las estructuras que vas a usar todos los días en ciencia de datos y deep learning. Además, comprehensions para escribir código Python idiomático.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Crear y manipular** listas: indexing, slicing, métodos y ordenamiento
2. **Distinguir** cuándo usar tuplas (inmutables) vs listas (mutables)
3. **Modelar información estructurada** con diccionarios
4. **Aplicar** operaciones de conjuntos (unión, intersección, diferencia) para resolver problemas de datos
5. **Escribir** list/dict/set comprehensions idiomáticas en vez de bucles verbosos
6. **Combinar** estructuras de datos con control de flujo para resolver problemas reales

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Listas](1-teoria/01-listas.md)
- [02 - Tuplas](1-teoria/02-tuplas.md)
- [03 - Diccionarios](1-teoria/03-diccionarios.md)
- [04 - Conjuntos](1-teoria/04-conjuntos.md)
- [05 - Comprehensions y Control de Flujo](1-teoria/05-comprehensions-control-flujo.md)
- [Notebook Interactivo: Estructuras de Datos](1-teoria/notebooks/02_estructuras_datos.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Listas](2-practicas/practica-01-listas/)
- [Práctica 2: Tuplas y Conjuntos](2-practicas/practica-02-tuplas-sets/)
- [Práctica 3: Diccionarios](2-practicas/practica-03-diccionarios/)
- [Práctica 4: Comprehensions](2-practicas/practica-04-comprehensions/)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Sistema de Gestión de Inventario](3-proyecto/README.md)
- **Duración estimada**: 3-4 horas
- **Único entregable obligatorio**
- Aplicación de consola que gestiona un inventario de productos usando listas de diccionarios, sets de categorías y comprehensions para reportes

---

## ⏱️ Distribución del Tiempo (7 horas)

| Actividad | Tiempo | Descripción |
|-----------|--------|-------------|
| 📖 **Teoría** | 2h | Lectura de material y notebook interactivo |
| 💻 **Prácticas** | 2h | 4 ejercicios guiados progresivos |
| 🚀 **Proyecto** | 3h | Sistema de inventario con reportes |

---

## 📋 Requisitos Previos

### Conocimientos

- ✅ Contenido de [Week 01](../week-01-introduccion_python/README.md): variables, tipos, operadores, control de flujo básico, funciones
- ✅ Disposición para practicar con ejercicios progresivos

### Software

- ✅ Docker 27+ instalado ([Guía de instalación](../../docs/setup/con-docker.md)) — o Python 3.13 + `uv` ([sin Docker](../../docs/setup/sin-docker.md))
- ✅ VS Code (recomendado) o editor de texto
- ✅ Git para control de versiones

---

## 🚀 Inicio Rápido

### 1. Preparar el Entorno

```bash
cd bootcamp/week-02-estructuras_datos_y_control_flujo/
docker compose build
docker compose up
```

### 2. Acceder a Jupyter Lab

Abre tu navegador en: `http://localhost:8888`

**Token**: `bootcamp`

### 3. Ruta de Aprendizaje

```
1️⃣ Leer teoría (1-teoria/)
2️⃣ Ejecutar notebook interactivo
3️⃣ Completar prácticas guiadas (2-practicas/)
4️⃣ Desarrollar proyecto (3-proyecto/)
5️⃣ Consultar recursos adicionales (4-recursos/)
6️⃣ Usar glosario como referencia (5-glosario/)
```

---

## 🗂️ Estructura de Archivos

```
week-02-estructuras_datos_y_control_flujo/
├── README.md                    # Este archivo
├── rubrica-evaluacion.md        # Criterios de evaluación
├── Dockerfile                   # Imagen Docker Python 3.13
├── docker-compose.yml           # Configuración de servicios
├── pyproject.toml               # Dependencias Python (uv)
├── uv.lock                      # Lockfile reproducible
├── 0-assets/                    # Diagramas y recursos visuales
├── 1-teoria/                    # Material teórico
│   ├── 01-listas.md
│   ├── 02-tuplas.md
│   ├── 03-diccionarios.md
│   ├── 04-conjuntos.md
│   ├── 05-comprehensions-control-flujo.md
│   ├── notebooks/
│   │   └── 02_estructuras_datos.ipynb
│   └── README.md
├── 2-practicas/                 # Ejercicios guiados
│   ├── practica-01-listas/
│   ├── practica-02-tuplas-sets/
│   ├── practica-03-diccionarios/
│   └── practica-04-comprehensions/
├── 3-proyecto/                  # Proyecto integrador
│   ├── README.md
│   └── starter/
│       └── inventario.ipynb
├── 4-recursos/                  # Recursos adicionales
│   ├── ebooks-free/
│   ├── videografia/
│   └── webgrafia/
└── 5-glosario/                  # Términos clave
    ├── glosario.md
    └── cheat-sheet.md
```

---

## 🎓 Conceptos Clave

Esta semana aprenderás:

### Estructuras de Datos

- **Listas (`list`)**: mutables, ordenadas, permiten duplicados — `append`, `sort`, slicing
- **Tuplas (`tuple`)**: inmutables, ordenadas — empaquetado/desempaquetado, uso como claves de dict
- **Diccionarios (`dict`)**: pares clave-valor, acceso O(1) — `.items()`, `.get()`, comprehensions
- **Conjuntos (`set`)**: únicos, no ordenados — unión, intersección, diferencia

### Control de Flujo Aplicado

- **Comprehensions**: `[x for x in ...]`, `{k: v for ...}`, `{x for x in ...}` en vez de bucles con `.append()`
- **Bucles anidados**: iterar estructuras dentro de estructuras
- **`enumerate()` y `zip()`**: iterar con índice o en paralelo sobre varias secuencias

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:-----------|:----------:|-------------:|
| [Week 01](../week-01-introduccion_python/README.md) | [Bootcamp](../../README.md) | [Week 03](../week-03-funciones_modulos_y_clases/README.md) |

---

## 📚 Recursos Adicionales

Ver carpeta [4-recursos/](4-recursos/) para:

- 📄 **Papers**: PEP 8 — Style Guide for Python Code
- 🎥 **Videos**: Corey Schafer — Python Data Structures
- 📝 **Artículos**: Real Python — Lists and Tuples, Dictionaries
- 📖 **Documentación**: Python 3.13 Data Structures Tutorial

---

## 💡 Tips para Esta Semana

### ✅ Mejores Prácticas

1. **Elige la estructura correcta**: ¿necesitas orden y duplicados? Lista. ¿Inmutabilidad? Tupla. ¿Búsqueda por clave? Diccionario. ¿Unicidad? Set.
2. **Prefiere comprehensions**: más pythónico y a menudo más rápido que un bucle con `.append()`
3. **No mutes mientras iteras**: modificar una lista/dict mientras la recorres genera bugs sutiles
4. **Usa `.get()` en diccionarios**: evita `KeyError` en accesos que pueden no existir
5. **Copia con cuidado**: `lista2 = lista1` no copia, apunta al mismo objeto — usa `.copy()` o `list(lista1)`

### ⚠️ Errores Comunes de Principiantes

```python
# ❌ Incorrecto: mutar una lista mientras se itera
numeros = [1, 2, 3, 4, 5]
for n in numeros:
    if n % 2 == 0:
        numeros.remove(n)  # Salta elementos, resultado incorrecto

# ✅ Correcto: iterar sobre una copia o usar comprehension
numeros = [1, 2, 3, 4, 5]
numeros = [n for n in numeros if n % 2 != 0]

# ❌ Incorrecto: asumir que la lista está copiada
original = [1, 2, 3]
copia = original
copia.append(4)
print(original)  # [1, 2, 3, 4] — ¡también cambió el original!

# ✅ Correcto: copia explícita
original = [1, 2, 3]
copia = original.copy()
copia.append(4)
print(original)  # [1, 2, 3] — sin cambios

# ❌ Incorrecto: KeyError por acceso directo
persona = {"nombre": "Ana"}
edad = persona["edad"]  # KeyError

# ✅ Correcto: .get() con valor por defecto
edad = persona.get("edad", "desconocida")
```

---

## ❓ Preguntas Frecuentes

### ¿Cuál es la diferencia entre lista y tupla si ambas son secuencias ordenadas?

Las **listas son mutables** (puedes modificarlas después de crearlas) y las **tuplas son inmutables** (una vez creadas, no cambian). Usa tuplas para datos que no deben modificarse (coordenadas, configuración fija) y listas para colecciones que crecen o cambian.

### ¿Por qué usar un set en vez de una lista?

Los **sets** garantizan elementos únicos y ofrecen operaciones de conjuntos (unión, intersección) en tiempo casi constante. Si necesitas eliminar duplicados o comparar colecciones, un set es más eficiente y expresivo que una lista.

### ¿Las comprehensions son obligatorias?

No, pero son el estilo idiomático de Python (*pythónico*) y suelen ser más legibles y rápidas que el bucle equivalente con `.append()`. Se recomiendan para transformaciones simples; para lógica compleja, un bucle explícito puede ser más claro.

### ¿Puedo adelantarme a la siguiente semana?

Sí, pero **completa el proyecto** primero. Las estructuras de datos de esta semana son la base para NumPy (Week 04), que representa datos como arrays multidimensionales.

---

## 📊 Evaluación

La evaluación se realiza mediante **3 tipos de evidencia**:

- 🧠 **Conocimiento** (30%): Comprensión de conceptos
- 💪 **Desempeño** (40%): Código en prácticas
- 📦 **Producto** (30%): Proyecto semanal

**Mínimo para aprobar**: 70% en cada categoría

Ver [rubrica-evaluacion.md](rubrica-evaluacion.md) para criterios detallados.

---

## 🎯 ¿Listo para Empezar?

```bash
# Paso 1: Iniciar Docker
cd bootcamp/week-02-estructuras_datos_y_control_flujo/
docker compose up

# Paso 2: Abrir navegador
open http://localhost:8888

# Paso 3: Empezar con la teoría
# Abre 1-teoria/01-listas.md
```

---

<p align="center">
  <strong>📦 ¡A dominar las estructuras de datos!</strong><br>
  <em>"Estructuras de datos + algoritmos = programas" - Niklaus Wirth</em>
</p>

---

_Week 02 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 12/07/2026
