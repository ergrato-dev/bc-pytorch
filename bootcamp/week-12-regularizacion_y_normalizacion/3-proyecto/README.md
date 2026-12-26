# 🚀 Proyecto Semana 12: Estudio de Regularización

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Llevar tu clasificador de la semana 11 al sobreajuste, corregirlo y demostrar con una ablación qué técnicas sirven para tus datos.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor**, el pipeline de la semana 09 y el modelo de la semana 11. Entrena con una parte pequeña de tus datos, entre 150 y 300 filas, para que el sobreajuste sea claro. Validación y prueba quedan completas.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Un modelo que sobreajusta (10 pts)

- [ ] Red grande, sin ninguna regularización ni parada temprana
- [ ] Brecha entre entrenamiento y validación, ambas medidas en `eval()`
- [ ] Curvas que muestran dónde empieza a empeorar

#### R2: Modelo con opciones (20 pts)

```
modelo = crear_modelo(ocultas=[256, 256], dropout=0.3, norma="batch")
```

- [ ] `dropout` y `norma` (`None`, `"batch"` o `"layer"`) configurables, en el lugar correcto
- [ ] Weight decay sin sesgos ni capas de normalización
- [ ] Pruebas: la misma entrada da lo mismo en `eval()`, y funciona con un solo ejemplo

#### R3: Aumento de datos (10 pts)

- [ ] Una transformación válida para tu dominio, por ejemplo ruido pequeño en columnas numéricas
- [ ] Explicación de por qué conserva la etiqueta
- [ ] Solo en entrenamiento, con sorteo nuevo en cada época

#### R4: Ablación (20 pts)

- [ ] Modelo completo y una fila por cada técnica retirada, al menos 5 filas en total
- [ ] 3 semillas o más: media y desviación en validación
- [ ] Gráfico de barras con la desviación
- [ ] Una frase por técnica: aporta, no aporta o sin evidencia

#### R5: Recomendación (10 pts)

- [ ] Modelo final con solo lo que aporta, medido una vez en prueba
- [ ] Comparación con el modelo de R1 en la misma prueba
- [ ] ¿Mejoraría más con más datos? Respalda la respuesta con una corrida

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: grafica validación contra cantidad de datos, con y sin regularización. ¿Desde cuántas filas deja de importar?
- **O2 (10 pts)**: cambia el 15% de las etiquetas de entrenamiento y compara con y sin `label_smoothing`.
- **O3 (10 pts)**: compara BatchNorm y LayerNorm con lotes de 4, 16 y 64.

## 🚀 Plan de Trabajo (3 horas)

1. Sobreajuste y curvas (30 min)
2. Modelo con opciones y pruebas (45 min)
3. Aumento de datos (25 min)
4. Ablación (50 min)
5. Recomendación y README (30 min)

## 💡 Tips

- Escribe `experimento(semilla, **config)` y recorre una lista de configuraciones.
- Usa `drop_last=True` si aparece un último lote de un solo ejemplo con BatchNorm.
- Con 3 semillas la desviación es aproximada: desconfía de diferencias pequeñas.
- Que una técnica no ayude es un resultado válido. Explícalo.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-12/
├── README.md                     # Dominio, cómo ejecutar y conclusiones
└── estudio_regularizacion.ipynb  # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 12](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 12 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
