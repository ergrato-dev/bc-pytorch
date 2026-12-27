# 🚀 Proyecto Semana 13: Clasificador de Imágenes

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Reunir un conjunto de imágenes de tu dominio, entrenar una CNN desde cero y demostrar que aprende algo que una red lineal no puede.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y elige entre 3 y 5 clases que se distingan a la vista. Las imágenes pueden ser:

- Fotos tomadas por ti
- Imágenes con licencia abierta, anotando la fuente y la licencia
- Dibujos generados con código (Pillow), con posición, tamaño y colores al azar

No uses fotos donde se reconozca a personas, ni documentos con datos personales. **Guarda este conjunto**: lo usarás en las semanas 14, 15 y 16.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Conjunto de imágenes (15 pts)

- [ ] 3 clases o más y 60 imágenes o más por clase, una carpeta por clase
- [ ] División 70/15/15 estratificada, sin imágenes repetidas ni casi iguales entre partes
- [ ] Tabla con clase, cantidad, origen y licencia
- [ ] Cuadrícula con ejemplos de cada clase, dibujada **después** de las transformaciones

#### R2: CNN propia (20 pts)

```
modelo = crear_cnn(clases=4, canales=(16, 32, 64))
modelo(torch.rand(8, 3, 64, 64)).shape    # [8, 4]
```

- [ ] La cantidad de bloques depende de `canales`
- [ ] BatchNorm y promedio global
- [ ] Tabla con la forma después de cada bloque y el campo receptivo final
- [ ] Pruebas: forma de salida, dos tamaños de imagen distintos y memorizar un lote

#### R3: Entrenamiento (15 pts)

- [ ] Entrenador de la semana 10 con parada temprana y restauración del mejor modelo
- [ ] Un aumento de datos válido para tu dominio, solo en entrenamiento
- [ ] Curvas de pérdida de entrenamiento y validación

#### R4: Comparación con una red lineal (10 pts)

- [ ] Mismos datos, épocas y semillas
- [ ] Parámetros y F1 macro de ambas, con 3 semillas

#### R5: Análisis de errores (10 pts)

- [ ] Matriz de confusión en prueba, medida una sola vez
- [ ] Al menos 6 imágenes mal clasificadas y qué tienen en común
- [ ] Una mejora concreta que propones a partir de ellas

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: dibuja los mapas de la primera y la última convolución para una imagen de cada clase y explica la diferencia.
- **O2 (10 pts)**: mueve las imágenes de prueba entre 0 y 12 píxeles y grafica la exactitud de ambos modelos.
- **O3 (10 pts)**: entrena con 32, 64 y 96 píxeles. Compara F1 y tiempo por época.

## 🚀 Plan de Trabajo (3 horas)

1. Reunir, dividir y dibujar las imágenes (60 min)
2. CNN y pruebas (35 min)
3. Entrenamiento y curvas (35 min)
4. Comparación con la red lineal (20 min)
5. Errores y README (30 min)

## 💡 Tips

- Si fotografías el mismo objeto varias veces, todas esas fotos van en la misma partición.
- Cuida que el fondo no delate la clase: el modelo aprendería el fondo.
- Trabaja con 64x64. Imágenes más grandes tardan mucho más en CPU.
- Guarda los índices de la división en un archivo: la semana 14 los necesita.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-13/
├── README.md                     # Dominio, origen de las imágenes y conclusiones
├── datos/                        # Una carpeta por clase, o el código que las genera
├── division.json                 # Archivos de cada partición
└── clasificador_imagenes.ipynb   # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 13](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 13 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
