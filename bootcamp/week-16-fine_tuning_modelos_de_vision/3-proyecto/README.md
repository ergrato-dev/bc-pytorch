# 🚀 Proyecto Semana 16: Fine-tuning para tu Dominio

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Ajustar el cuerpo del modelo de la semana 15, demostrar si mejora la línea base y entregar un paquete listo para usar.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor**, las mismas imágenes y la misma división de la semana 15. Si no tienes GPU, trabaja con 128x128 y descongela una sola etapa.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Línea base (10 pts)

- [ ] Sonda lineal de la semana 15, medida de nuevo con el mismo tamaño de imagen
- [ ] 3 semillas: F1 macro, media y desviación

#### R2: Ajuste por etapas (25 pts)

```
red = descongelar(crear_modelo(clases), etapas=1)
optimizador = torch.optim.AdamW(grupos_por_etapa(red, tasa=1e-3, factor=0.3))
```

- [ ] Al menos dos estrategias: última etapa y una más
- [ ] Tasas por etapa, calentamiento, descenso y recorte del gradiente
- [ ] Decisión justificada sobre BatchNorm
- [ ] Pruebas: ningún parámetro falta ni se repite en los grupos, y las etapas congeladas no cambian

#### R3: Aumento (10 pts)

- [ ] Dos transformaciones o más, válidas para tu dominio, solo en entrenamiento
- [ ] Cuadrícula con 16 variaciones de una foto
- [ ] Comparación con y sin aumento

#### R4: Evaluación (15 pts)

- [ ] Tabla con todas las estrategias, 3 semillas y tiempo de entrenamiento
- [ ] ECE antes y después de ajustar la temperatura
- [ ] Prueba, medida una sola vez, con matriz de confusión

#### R5: Paquete (10 pts)

- [ ] Un archivo con pesos, clases, tamaño, normalización y temperatura
- [ ] Se carga con `weights_only=True` y sin descargar nada
- [ ] Una prueba comprueba que da las mismas predicciones

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: mide su efecto en F1 y en ECE con 3 semillas.
- **O2 (10 pts)**: repite tu mejor estrategia con ConvNeXt-Tiny o EfficientNet-B0 y compara calidad y latencia.
- **O3 (10 pts)**: elige una confianza mínima para responder y grafica exactitud contra porcentaje de imágenes respondidas.

## 🚀 Plan de Trabajo (3 horas)

1. Línea base (20 min)
2. Ajuste por etapas y pruebas (55 min)
3. Aumento (25 min)
4. Evaluación y calibración (45 min)
5. Paquete y README (35 min)

## 💡 Tips

- Prueba todo el recorrido con una época antes de lanzar las corridas largas.
- Registra la pérdida cada pocos pasos: si sube al inicio, detén y baja la tasa.
- Que la sonda gane es un resultado válido. Explica por qué pasó en tus datos.
- Usa la mitad de validación para la temperatura y la otra mitad para medir el ECE.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-16/
├── README.md            # Dominio, resultados y cómo cargar el modelo
├── fine_tuning.ipynb    # Tu solución, ejecutada de inicio a fin
└── modelo.pt            # Paquete completo, o su enlace si pesa demasiado
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 16](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 16 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
