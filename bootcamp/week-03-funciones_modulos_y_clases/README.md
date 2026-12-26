# 📅 Semana 03: Funciones, Módulos y Clases

> Organiza tu código en funciones reutilizables, módulos y clases. Es la base para leer y escribir modelos de PyTorch, donde cada red es una clase.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Diseñar** funciones con valores por defecto, `*args`, `**kwargs` y argumentos solo por nombre
2. **Documentar** funciones con type hints y docstrings
3. **Usar** funciones como valores: lambdas, closures y `sorted(key=...)`
4. **Separar** código en módulos y controlar qué se ejecuta al importarlo
5. **Crear** clases con estado, propiedades y métodos especiales
6. **Elegir** entre herencia y composición, y usar `super()` correctamente

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Funciones y Argumentos](1-teoria/01-funciones-argumentos.md)
- [02 - Type Hints, Docstrings y Funciones como Valores](1-teoria/02-type-hints-funciones-valor.md)
- [03 - Módulos y Paquetes](1-teoria/03-modulos-paquetes.md)
- [04 - Clases y Objetos](1-teoria/04-clases-objetos.md)
- [05 - Herencia y Composición](1-teoria/05-herencia-composicion.md)
- [Notebook interactivo](1-teoria/notebooks/03_funciones_modulos_clases.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Funciones y Argumentos](2-practicas/practica-01-funciones/README.md)
- [Práctica 2: Módulos y Documentación](2-practicas/practica-02-modulos/README.md)
- [Práctica 3: Clases y Métodos Especiales](2-practicas/practica-03-clases/README.md)
- [Práctica 4: Herencia y Composición](2-practicas/practica-04-herencia-composicion/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Catálogo con Clases](3-proyecto/README.md)
- **Único entregable obligatorio**, sobre el dominio que te asignó el instructor

---

## ⏱️ Distribución del Tiempo (7 horas)

| Actividad | Tiempo |
|---|:---:|
| 📖 Teoría | 2h |
| 💻 Prácticas | 2h |
| 🚀 Proyecto | 3h |

---

## 📋 Requisitos Previos

- [Week 02: Estructuras de Datos y Control de Flujo](../week-02-estructuras_datos_y_control_flujo/README.md)
- Listas, diccionarios y comprehensions
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-03-funciones_modulos_y_clases
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

---

## ⚠️ Errores Comunes

```python
# ❌ Valor por defecto mutable: se comparte entre llamadas
def agregar(x, lista=[]): ...

# ✅
def agregar(x, lista=None):
    lista = [] if lista is None else lista

# ❌ Llamar la función en vez de pasarla
sorted(datos, key=obtener_precio())

# ✅
sorted(datos, key=obtener_precio)

# ❌ Olvidar super().__init__() en una subclase: faltan los atributos de la base
```

---

## ❓ Preguntas Frecuentes

### ¿Por qué aprender clases si quiero hacer deep learning?

En PyTorch los modelos, los datasets y las capas son clases. En la semana 07 escribirás `class MiRed(nn.Module)`.

### ¿Los type hints hacen más lento el código?

No de forma apreciable. Tampoco lo validan: pasar un `str` donde dice `int` no da error por sí solo.

### ¿Todo debe ser una clase?

No. Si no hay estado que conservar entre llamadas, una función es más simple.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 02](../week-02-estructuras_datos_y_control_flujo/README.md) | [Bootcamp](../README.md) | [Week 04](../week-04-numpy_y_visualizacion/README.md) |

---

_Week 03 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
