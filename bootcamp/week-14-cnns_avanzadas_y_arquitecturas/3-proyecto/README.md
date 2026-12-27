# 🚀 Proyecto Semana 14: Comparador de Arquitecturas

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Implementar tres arquitecturas, compararlas sobre tus imágenes y recomendar una según un límite real de uso.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor**, las imágenes de la semana 13 y la misma división. Define desde el inicio **dónde correría** tu modelo (un teléfono, un servidor, un equipo sin GPU) y un límite de latencia o de tamaño.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Bloque residual (20 pts)

```
bloque = BloqueResidual(entrada=32, salida=64, stride=2)
bloque(torch.rand(4, 32, 16, 16)).shape    # [4, 64, 8, 8]
```

- [ ] Dos convoluciones de 3x3 con BatchNorm y atajo
- [ ] Proyección de 1x1 solo cuando cambian las formas
- [ ] Pruebas: con y sin cambio de tamaño, y gradiente distinto de cero en la primera capa

#### R2: Tres arquitecturas (15 pts)

- [ ] Tu CNN de la semana 13, una residual y una con convoluciones separables
- [ ] Un solo constructor recibe el tipo de bloque
- [ ] Parámetros en el mismo rango: la mayor no supera 10 veces a la menor

#### R3: Medición de costo (15 pts)

- [ ] Parámetros, MACs y tamaño del archivo de pesos
- [ ] Latencia para una imagen: calentamiento, mediana de 20 pasadas y `inference_mode`
- [ ] Equipo donde se midió

#### R4: Comparación (10 pts)

- [ ] Mismos datos, épocas y 3 semillas
- [ ] F1 macro en validación: media y desviación
- [ ] Gráfico de calidad contra latencia

#### R5: Recomendación (10 pts)

- [ ] Una arquitectura elegida según tu límite
- [ ] Resultado en prueba, medido una sola vez
- [ ] Qué cambiarías si el límite fuera el doble

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: entrena una red de 40 capas o más con y sin atajos, y grafica la pérdida de entrenamiento.
- **O2 (10 pts)**: agrega Squeeze-and-Excitation al bloque residual y mide si aporta más de lo que cuesta.
- **O3 (10 pts)**: entrena `mobilenet_v3_small(weights=None)` con tus datos y ubícala en el gráfico.

## 🚀 Plan de Trabajo (3 horas)

1. Bloque residual y pruebas (40 min)
2. Constructor con tres arquitecturas (35 min)
3. Medición de costo (30 min)
4. Entrenamientos (45 min)
5. Recomendación y README (30 min)

## 💡 Tips

- Empieza con pocas épocas para probar todo el recorrido; después lanza la corrida larga.
- Cierra otros programas al medir la latencia.
- Si las tres empatan, dilo: gana la más barata.
- No compares con números de artículos: usan otros datos y otro hardware.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-14/
├── README.md                        # Dominio, límite de uso y recomendación
└── comparador_arquitecturas.ipynb   # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 14](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 14 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
