# 📅 Semana 19: Transformers desde Cero

> Un Transformer es la atención de la semana 18, repetida en bloques. Esta semana escribes uno completo y lo haces redactar.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Convertir** texto en ids por caracteres, palabras y pares frecuentes
2. **Escribir** un bloque Transformer con atención causal, red, norma y atajos
3. **Armar** un modelo de lenguaje completo y contar sus parámetros
4. **Entrenar** para predecir el símbolo siguiente y medir la perplejidad
5. **Generar** texto controlando la temperatura
6. **Distinguir** entre aprender un patrón y copiar el corpus

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Del Texto a los Ids](1-teoria/01-tokenizacion.md)
- [02 - El Bloque Transformer](1-teoria/02-bloque.md)
- [03 - El Modelo Completo](1-teoria/03-modelo-completo.md)
- [04 - Entrenar un Modelo de Lenguaje](1-teoria/04-entrenar.md)
- [05 - Generar Texto](1-teoria/05-generar.md)
- [Notebook interactivo](1-teoria/notebooks/19_transformer.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Un Tokenizador de Pares](2-practicas/practica-01-tokenizador/README.md)
- [Práctica 2: El Bloque](2-practicas/practica-02-bloque/README.md)
- [Práctica 3: Entrenar el Modelo](2-practicas/practica-03-entrenar-modelo/README.md)
- [Práctica 4: Generar y Medir](2-practicas/practica-04-generar-texto/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Un Modelo de Lenguaje Pequeño](3-proyecto/README.md)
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

- [Week 18: Mecanismo de Atención](../week-18-mecanismo_de_atencion/README.md): varias cabezas, máscara causal y posición
- Atajos ([Week 11](../week-11-redes_neuronales_feedforward/README.md)) y LayerNorm ([Week 12](../week-12-regularizacion_y_normalizacion/README.md))
- Calentamiento de la tasa de aprendizaje ([Week 08](../week-08-loss_functions_y_optimizadores/README.md))
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-19-transformers_desde_cero
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU: el modelo tiene unos 100 mil parámetros y entrena en menos de un minuto. No hay descargas de datos ni de pesos.

---

## ⚠️ Errores Comunes

```python
# ❌ Sin máscara causal: la pérdida baja casi a 0 y el modelo genera basura
F.scaled_dot_product_attention(q, k, v)
# ✅
F.scaled_dot_product_attention(q, k, v, is_causal=True)

# ❌ Objetivo sin correr: aprende a copiar la entrada
perdida = F.cross_entropy(modelo(ids).flatten(0, 1), ids.flatten())
# ✅ Cada posición predice la siguiente
perdida = F.cross_entropy(modelo(ids[:, :-1]).flatten(0, 1), ids[:, 1:].flatten())

# ❌ Generar con más símbolos que el contexto: error en el embedding de posición
modelo(ids)
# ✅
modelo(ids[:, -contexto:])

# ❌ Lista de Python: los parámetros no se registran ni se entrenan
self.bloques = [Bloque(dim, cabezas) for _ in range(6)]
# ✅
self.bloques = nn.Sequential(*[Bloque(dim, cabezas) for _ in range(6)])
```

---

## ❓ Preguntas Frecuentes

### ¿Es lo mismo que un modelo de lenguaje comercial?

La estructura es la misma familia: símbolos, bloques con atención causal y predicción del siguiente. Cambian el tamaño (miles de millones de parámetros), los datos y varias etapas de ajuste posteriores.

### ¿Por qué trabajamos con caracteres?

El vocabulario es pequeño, no hay palabras desconocidas y el modelo cabe en tu CPU. A cambio necesita más pasos para formar cada palabra. Los modelos grandes usan subpalabras.

### Mi modelo repite frases del corpus. ¿Está mal?

Con pocos textos es lo esperado. Mide qué fracción copia y repórtala. Más datos o un modelo más pequeño la reducen.

### ¿Lo que genera es cierto?

No. El modelo aprende qué texto es **probable**, no qué es verdad. Nunca presentes un texto generado como un dato real.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 18](../week-18-mecanismo_de_atencion/README.md) | [Bootcamp](../README.md) | [Week 20](../week-20-fine_tuning_con_hugging_face/README.md) |

---

_Week 19 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
