# 🚀 Proyecto Semana 11: Clasificador Tabular del Dominio

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Diseñar una red feedforward con embeddings para tu dominio, demostrar si supera a modelos más simples y explicar en qué se equivoca.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor**, el pipeline de la semana 09 y el entrenador de la semana 10. Si tu única columna categórica tiene pocas opciones, agrega otra con 8 o más para que el embedding tenga sentido.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Líneas base (10 pts)

- [ ] Clase más frecuente
- [ ] Regresión logística con las mismas columnas (one-hot para categorías)
- [ ] Ambas medidas en validación con la métrica de la semana 10

#### R2: Modelo con embeddings (20 pts)

```
modelo = ModeloTabular(numericas=3, categorias=[6, 5], dimension=4, ocultas=[64, 32], clases=3)
modelo(x_num, x_cat).shape
torch.Size([32, 3])
```

- [ ] Un embedding por columna, con lugar para la categoría desconocida
- [ ] Cualquier cantidad de capas ocultas
- [ ] Formas anotadas en `forward` y salida en logits
- [ ] Corre en CPU o GPU sin cambiar el código

#### R3: Comparación de arquitecturas (20 pts)

- [ ] Al menos 4 configuraciones: cambia ancho, profundidad y dimensión del embedding
- [ ] 3 semillas para cada una: media y desviación en validación
- [ ] Tabla con parámetros y resultados
- [ ] Elección justificada: si hay empate, gana la más pequeña

#### R4: Análisis de errores (10 pts)

- [ ] Los 5 errores con más seguridad, con sus columnas originales y una hipótesis para cada uno
- [ ] Métrica por grupo de una columna categórica
- [ ] Una mejora concreta que propones a partir de los errores

#### R5: Modelo final (10 pts)

- [ ] Resultado en prueba, medido una vez, junto a las líneas base
- [ ] Checkpoint con configuración, pesos y ajuste de los datos
- [ ] `predecir(ruta, fila)` recibe una fila original y retorna clase y probabilidad, también con una categoría nueva

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: agrega bloques residuales y compara 2, 6 y 12 bloques con y sin atajo.
- **O2 (10 pts)**: grafica los vectores de una columna en 2D (dimensión 2 o PCA) e interpreta los grupos.
- **O3 (10 pts)**: compara con `HistGradientBoostingClassifier` y recomienda uno de los dos según resultado, tiempo y facilidad de explicar.

## 🚀 Plan de Trabajo (3 horas)

1. Líneas base (25 min)
2. Modelo y prueba de formas (40 min)
3. Comparación de arquitecturas (55 min)
4. Análisis de errores (30 min)
5. Modelo final, conclusiones y README (30 min)

## 💡 Tips

- Haz primero la prueba de memorizar un lote con el modelo nuevo.
- Guarda los resultados de cada corrida en una lista de diccionarios y arma la tabla con pandas.
- Si nada supera a la regresión logística, dilo: puede que la relación sea casi lineal.
- Para revisar errores necesitas la tabla original: conserva sus índices.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-11/
├── README.md                   # Dominio, cómo ejecutar y conclusiones
└── clasificador_tabular.ipynb  # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 11](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 11 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
