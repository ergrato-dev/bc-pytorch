# 📅 Semana 06: Autograd y Diferenciación Automática

> Entrenar un modelo es ajustar números para reducir un error. El gradiente dice en qué dirección moverlos y autograd lo calcula por ti. Aquí entrenas tu primer modelo, sin capas ni optimizadores.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Interpretar** la derivada y el gradiente como sensibilidad
2. **Explicar** el grafo de cómputo y la regla de la cadena
3. **Calcular** gradientes con `requires_grad` y `backward()`
4. **Evitar** la acumulación de gradientes y otros errores comunes
5. **Controlar** qué se registra con `no_grad` y `detach`
6. **Entrenar** una regresión lineal con descenso de gradiente escrito a mano

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Derivadas y Gradientes](1-teoria/01-derivadas-gradientes.md)
- [02 - El Grafo de Cómputo y `backward`](1-teoria/02-grafo-backward.md)
- [03 - Regla de la Cadena y Acumulación](1-teoria/03-cadena-acumulacion.md)
- [04 - Controlar el Registro de Gradientes](1-teoria/04-control-gradientes.md)
- [05 - Descenso de Gradiente](1-teoria/05-descenso-gradiente.md)
- [Notebook interactivo](1-teoria/notebooks/06_autograd.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Primeros Gradientes](2-practicas/practica-01-gradientes/README.md)
- [Práctica 2: Grafo y Regla de la Cadena](2-practicas/practica-02-grafo-cadena/README.md)
- [Práctica 3: Controlar los Gradientes](2-practicas/practica-03-control-gradientes/README.md)
- [Práctica 4: Descenso de Gradiente](2-practicas/practica-04-descenso-gradiente/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Regresión Lineal desde Cero](3-proyecto/README.md)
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

- [Week 05: Introducción a PyTorch y Tensores](../week-05-tensores_pytorch/README.md)
- Tensores: formas, broadcasting y `@`
- No necesitas cálculo previo: la lección 1 explica lo necesario
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-06-autograd_y_diferenciacion_automatica
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ Gradientes sin limpiar: se suman paso a paso
perdida.backward()
# ✅ Después de actualizar
w.grad = None

# ❌ Crea un tensor nuevo: w deja de ser hoja
w = w - tasa * w.grad
# ✅
with torch.no_grad():
    w -= tasa * w.grad

# ❌ Retiene el grafo de cada paso
historial.append(perdida)
# ✅
historial.append(perdida.item())
```

---

## ❓ Preguntas Frecuentes

### ¿Tengo que saber cálculo?

Necesitas entender qué significa una derivada. Las reglas las aplica autograd.

### ¿Por qué `backward()` acumula en vez de reemplazar?

Porque un parámetro puede influir por varios caminos y sus aportes se suman. También permite juntar gradientes de varios lotes.

### ¿Escribiré siempre el ciclo a mano?

Desde la semana 08 un optimizador actualiza y limpia. El ciclo se sigue escribiendo, y saber qué pasa dentro te permite depurarlo.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 05](../week-05-tensores_pytorch/README.md) | [Bootcamp](../README.md) | [Week 07](../week-07-nn_module_y_construccion_de_modelos/README.md) |

---

_Week 06 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
