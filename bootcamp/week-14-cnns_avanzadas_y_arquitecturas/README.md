# 📅 Semana 14: CNNs Avanzadas y Arquitecturas Modernas

> Apilar más capas no siempre mejora una red: pasado un punto, la empeora. Las arquitecturas modernas resuelven ese problema con atajos y con convoluciones más baratas.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Explicar** qué aportó cada arquitectura, de LeNet a ConvNeXt
2. **Implementar** un bloque residual con y sin cambio de tamaño
3. **Usar** convoluciones de 1x1 para cambiar canales
4. **Reducir** el costo con convoluciones separables en profundidad
5. **Medir** parámetros, operaciones y latencia
6. **Elegir** una arquitectura según tus límites

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - De LeNet a ConvNeXt](1-teoria/01-historia.md)
- [02 - Bloques Residuales](1-teoria/02-bloques-residuales.md)
- [03 - Convolución 1x1 y Cuello de Botella](1-teoria/03-convolucion-1x1.md)
- [04 - Convoluciones Separables](1-teoria/04-separables.md)
- [05 - Comparar Arquitecturas](1-teoria/05-comparar.md)
- [Notebook interactivo](1-teoria/notebooks/14_arquitecturas_modernas.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Contar el Costo](2-practicas/practica-01-contar-costo/README.md)
- [Práctica 2: El Bloque Residual](2-practicas/practica-02-bloque-residual/README.md)
- [Práctica 3: Convoluciones Separables](2-practicas/practica-03-separables/README.md)
- [Práctica 4: Comparar Redes](2-practicas/practica-04-comparar-redes/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Comparador de Arquitecturas](3-proyecto/README.md)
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

- [Week 13: Convolutional Neural Networks (CNNs)](../week-13-convolutional_neural_networks/README.md)
- Tu conjunto de imágenes de la semana 13
- `BatchNorm` ([Week 12](../week-12-regularizacion_y_normalizacion/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-14-cnns_avanzadas_y_arquitecturas
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU. Los modelos de torchvision se crean **sin** pesos entrenados: no hay descargas.

---

## ⚠️ Errores Comunes

```python
# ❌ Sumar formas distintas: el bloque cambió los canales y el atajo no
return self.cuerpo(x) + x
# ✅ Proyecta el atajo con una convolución de 1x1
return self.cuerpo(x) + self.atajo(x)

# ❌ ReLU antes de sumar: la rama solo puede agregar, nunca restar
return torch.relu(self.cuerpo(x)) + x
# ✅ La activación va después de la suma
return torch.relu(self.cuerpo(x) + x)

# ❌ groups que no divide a los canales: ValueError
nn.Conv2d(30, 30, 3, groups=16)
# ✅ Separable en profundidad: un grupo por canal
nn.Conv2d(30, 30, 3, padding=1, groups=30)

# ❌ Medir latencia una sola vez, con gradientes y en modo entrenamiento
inicio = time.perf_counter(); modelo(x); print(time.perf_counter() - inicio)
# ✅ eval(), inference_mode(), calentamiento y mediana de varias pasadas
```

---

## ❓ Preguntas Frecuentes

### ¿Debo escribir mi propia ResNet en un proyecto real?

Casi nunca. Usa la de torchvision, con pesos entrenados (semana 15). Escribirla una vez sirve para entender qué modificas y por qué falla.

### ¿Menos operaciones significa más rápido?

No siempre. Las convoluciones separables hacen menos cuentas, pero aprovechan peor el hardware. Mide en el equipo donde correrá el modelo.

### ¿La red más grande es la mejor?

Con pocos datos, no. Una red pequeña suele igualarla y entrena en menos tiempo.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 13](../week-13-convolutional_neural_networks/README.md) | [Bootcamp](../README.md) | [Week 15](../week-15-transfer_learning/README.md) |

---

_Week 14 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
