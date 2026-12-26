# 📊 Rúbrica de Evaluación - Semana 07

> nn.Module y Construcción de Modelos

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Red Neuronal Configurable |

**Mínimo para aprobar**: 70% en cada evidencia.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 1. 🧠 Conocimiento (30%)

| Nivel | Rango | Criterios |
|---|:---:|---|
| **Excelente** | 90-100% | Diseña módulos propios, justifica la arquitectura y explica registro, activaciones e inicialización |
| **Bueno** | 80-89% | Construye y entrena un MLP, sigue las formas y guarda el modelo correctamente |
| **Suficiente** | 70-79% | Escribe un módulo simple y usa `nn.Sequential` |
| **Insuficiente** | <70% | No distingue `__init__` de `forward` o no sabe qué son los parámetros |

### Preguntas de sustentación

1. ¿Qué pasa si guardas capas en una lista de Python?
2. ¿Por qué dos capas lineales sin activación equivalen a una?
3. ¿Cuántos parámetros tiene `nn.Linear(10, 5)`?
4. ¿Qué diferencia hay entre `modelo.eval()` y `torch.no_grad()`?
5. ¿Qué necesitas, además de los pesos, para predecir con un modelo guardado?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Tu Primer Módulo

- [ ] Módulo con parámetros propios
- [ ] Diferenciar parámetro, buffer y tensor
- [ ] Comparar con `nn.Linear`
- [ ] Un paso de entrenamiento genérico

### Práctica 2: Capas, Formas y Activaciones

- [ ] Red de dos capas con formas anotadas
- [ ] Dos lineales equivalen a una
- [ ] Aprender XOR con ReLU
- [ ] Encontrar un error de formas

### Práctica 3: Composición y Parámetros

- [ ] Red con `nn.Sequential`
- [ ] Contar parámetros
- [ ] Red con lista de tamaños
- [ ] Inicialización con `apply`

### Práctica 4: Evaluar, Guardar y Cargar

- [ ] Efecto del modo de evaluación
- [ ] Guardar y cargar pesos
- [ ] Checkpoint con configuración y estadísticas
- [ ] Error por arquitectura distinta

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Datos con relación no lineal | 10 |
| R2: Modelo configurable | 20 |
| R3: Entrenamiento genérico | 15 |
| R4: Comparación con la recta | 15 |
| R5: Guardar y cargar | 10 |
| O1: Experimento de tamaños | 10 |
| O2: Conexión residual | 10 |
| O3: Predicción desde un script | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El modelo aprende, se guarda y se carga |
| **Diseño del modelo** | 30% | Módulos bien registrados y configurables, formas anotadas |
| **Análisis** | 15% | Comparación honesta en datos de prueba |
| **Documentación** | 15% | README, tabla de parámetros y conclusiones |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 07 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
