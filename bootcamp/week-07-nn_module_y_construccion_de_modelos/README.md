# 📅 Semana 07: nn.Module y Construcción de Modelos

> `nn.Module` es la clase base de todo modelo en PyTorch. Une lo que ya sabes: clases, tensores y autograd. Al final de la semana tendrás una red neuronal propia, entrenada y guardada.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Escribir** modelos como subclases de `nn.Module`
2. **Calcular** la forma de cada capa y la cantidad de parámetros
3. **Explicar** por qué hacen falta funciones de activación
4. **Componer** modelos con `nn.Sequential` y `nn.ModuleList`
5. **Inspeccionar** e inicializar parámetros
6. **Guardar y cargar** un modelo con `state_dict`

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Anatomía de `nn.Module`](1-teoria/01-anatomia-nn-module.md)
- [02 - Capas y Activaciones](1-teoria/02-capas-activaciones.md)
- [03 - Componer Módulos](1-teoria/03-sequential-composicion.md)
- [04 - Parámetros e Inicialización](1-teoria/04-parametros-inicializacion.md)
- [05 - Modos, Guardar y Cargar](1-teoria/05-guardar-modos.md)
- [Notebook interactivo](1-teoria/notebooks/07_nn_module.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Tu Primer Módulo](2-practicas/practica-01-primer-modulo/README.md)
- [Práctica 2: Capas, Formas y Activaciones](2-practicas/practica-02-capas-activaciones/README.md)
- [Práctica 3: Composición y Parámetros](2-practicas/practica-03-composicion-parametros/README.md)
- [Práctica 4: Evaluar, Guardar y Cargar](2-practicas/practica-04-guardar-cargar/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Red Neuronal Configurable](3-proyecto/README.md)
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

- [Week 06: Autograd y Diferenciación Automática](../week-06-autograd_y_diferenciacion_automatica/README.md)
- Clases, herencia y `super()` ([Week 03](../week-03-funciones_modulos_y_clases/README.md))
- El ciclo de entrenamiento de cinco pasos
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-07-nn_module_y_construccion_de_modelos
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: no necesitas GPU.

---

## ⚠️ Errores Comunes

```python
# ❌ Falta super().__init__(): AttributeError al asignar capas
class Red(nn.Module):
    def __init__(self):
        self.capa = nn.Linear(3, 1)

# ❌ Una lista no registra las capas: la red no aprende y no hay error
self.capas = [nn.Linear(3, 3)]
# ✅
self.capas = nn.ModuleList([nn.Linear(3, 3)])

# ❌ Salida (n, 1) contra objetivo (n,): la resta es (n, n)
((modelo(X) - y) ** 2).mean()
# ✅
((modelo(X) - y.unsqueeze(1)) ** 2).mean()

# ❌ Crear capas dentro de forward: pesos nuevos en cada llamada
def forward(self, x):
    return nn.Linear(3, 1)(x)
```

---

## ❓ Preguntas Frecuentes

### ¿`nn.Sequential` o una clase?

`Sequential` si los datos pasan en línea recta. Una clase si hay ramas, varias entradas o lógica propia.

### ¿Cuántas capas y neuronas pongo?

Empieza pequeño, por ejemplo una capa de 16 o 32. Crece solo si la pérdida de entrenamiento sigue alta, y vigila la de prueba.

### ¿Por qué no usamos `torch.optim` todavía?

Llega en la semana 08. Escribir la actualización a mano te muestra qué hace.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 06](../week-06-autograd_y_diferenciacion_automatica/README.md) | [Bootcamp](../README.md) | [Week 08](../week-08-loss_functions_y_optimizadores/README.md) |

---

_Week 07 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
