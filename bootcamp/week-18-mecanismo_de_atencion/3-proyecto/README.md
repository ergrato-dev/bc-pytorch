# 🚀 Proyecto Semana 18: Clasificador de Textos con Atención

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Clasificar textos de tu dominio con un modelo que use atención, y comprobar si aporta algo frente a contar palabras.

## 🧭 Tu dominio

Los ejemplos usan comentarios de una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y reúne textos cortos: notas, reseñas, reportes o descripciones. Sirven datos abiertos (anota fuente y licencia), textos escritos por ti o generados con plantillas en código. No uses textos que identifiquen a personas.

Guarda el archivo: **lo reutilizas en las semanas 19, 20 y 22**.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Corpus (15 pts)

- [ ] 400 textos o más, de 2 a 5 clases, en un CSV con columnas `texto` y `clase`
- [ ] Explicas cómo se obtuvieron los textos y las clases
- [ ] Conteo por clase, distribución del largo y revisión de duplicados
- [ ] División 70/15/15 fija y estratificada, sin el mismo texto en dos partes

#### R2: Preparación (10 pts)

```
ids = codificar(["texto uno", "texto dos"])    # [N, T], relleno 0
```

- [ ] Vocabulario construido solo con entrenamiento, con un id para palabras desconocidas
- [ ] Porcentaje de palabras desconocidas en validación

#### R3: Modelo con atención (20 pts)

```
puntajes, pesos = modelo(ids)    # [N, clases], [N, T]
```

- [ ] Autoatención con posición, o GRU con resumen por atención
- [ ] Prueba: agregar relleno a un texto no cambia su resultado
- [ ] Prueba: los pesos suman 1 y son 0 en el relleno

#### R4: Comparación (15 pts)

- [ ] Clase más frecuente, TF-IDF con regresión logística y media de embeddings
- [ ] 3 semillas en las redes: F1 macro en validación, media y desviación

#### R5: Análisis (10 pts)

- [ ] Resultado en prueba, medido una sola vez
- [ ] Mapa de pesos de 4 textos: 2 aciertos y 2 errores
- [ ] Una hipótesis sobre qué mira el modelo, comprobada cambiando palabras

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: programa tú la atención con varias cabezas y comprueba que coincide con `nn.MultiheadAttention`.
- **O2 (10 pts)**: compara con y sin posición. ¿Importa el orden en tus textos?
- **O3 (10 pts)**: grafica el resultado contra la cantidad de textos de entrenamiento, para TF-IDF y para tu modelo.

## 🚀 Plan de Trabajo (3 horas)

1. Corpus y división (50 min)
2. Vocabulario y líneas base (30 min)
3. Modelo y pruebas (40 min)
4. Comparación (30 min)
5. Análisis y README (30 min)

## 💡 Tips

- Mide TF-IDF primero. En textos cortos con palabras clave es muy difícil de superar, y ese es un resultado válido.
- Si generas textos con plantillas, casi todo modelo acertará. Agrega frases ambiguas, dos temas en un texto o errores de escritura.
- Un modelo que no pasa del azar suele tener la máscara al revés.
- Con 300 textos usa dimensiones pequeñas, Dropout y parada temprana.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-18/
├── README.md                    # Dominio, origen de los textos y conclusiones
├── textos.csv                   # Corpus, o el código que lo genera
└── clasificador_atencion.ipynb  # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 18](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 18 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
