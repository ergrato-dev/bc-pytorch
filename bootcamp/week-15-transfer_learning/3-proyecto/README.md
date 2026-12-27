# 🚀 Proyecto Semana 15: Clasificador con Transfer Learning

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Construir un clasificador con un modelo entrenado, y demostrar con números cuánto aporta frente a entrenar desde cero.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor**, las imágenes de la semana 13 y la misma división. Si las generaste con código, agrega al menos 20 **fotos reales** por clase: los dibujos simples no muestran la ventaja de estos modelos. Vuelve a dividir solo si agregas fotos.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Modelo base (10 pts)

- [ ] Modelo de torchvision con una versión de pesos **fija**
- [ ] Transformaciones que corresponden a esos pesos, aplicadas a una foto y dibujadas
- [ ] Nota con la licencia, los datos con que se entrenó y si tus clases existen en ImageNet

#### R2: Características y sonda (20 pts)

```
x, y = extraer(extractor, cargador)    # [N, 512], [N]
```

- [ ] Una sola pasada por imagen; características guardadas en un archivo
- [ ] Sonda lineal con weight decay elegido en validación
- [ ] Pruebas: el orden se conserva y extraer dos veces da lo mismo

#### R3: Modelo completo (15 pts)

- [ ] Cuerpo congelado y cabeza propia en un solo `nn.Module`
- [ ] BatchNorm quieta: una prueba compara el cuerpo antes y después de entrenar
- [ ] `predecir(ruta)` recibe una imagen y retorna clase y probabilidad

#### R4: Comparación (15 pts)

- [ ] Clase mayoritaria, tu CNN de la semana 13 y el modelo nuevo, en la misma validación
- [ ] Curva de datos con 4 tamaños o más y 3 muestras por tamaño
- [ ] F1 macro: media y desviación

#### R5: Conclusión (10 pts)

- [ ] Resultado en prueba, medido una sola vez, con matriz de confusión
- [ ] Búsqueda de fotos casi iguales entre particiones
- [ ] Un riesgo de sesgo o de fondo en tus datos, con un ejemplo

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: compara ResNet-18 con otro modelo en F1, tamaño y latencia.
- **O2 (10 pts)**: dada una foto, muestra las 5 más parecidas de tu conjunto con su similitud.
- **O3 (10 pts)**: extrae características de una etapa anterior y explica si sirven más o menos en tu dominio.

## 🚀 Plan de Trabajo (3 horas)

1. Modelo base y transformaciones (25 min)
2. Características y sonda (40 min)
3. Modelo completo y pruebas (40 min)
4. Comparación y curva (45 min)
5. Conclusión y README (30 min)

## 💡 Tips

- Guarda las características con `torch.save`: todo lo demás corre en segundos.
- Mira qué pierde el recorte central en tus fotos.
- Si tu CNN desde cero empata, dilo y explica por qué.
- No subas los pesos descargados al repositorio.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-15/
├── README.md                # Dominio, modelo base, licencia y conclusiones
├── transfer_learning.ipynb  # Tu solución, ejecutada de inicio a fin
└── cabeza.pt                # Cabeza entrenada y nombres de las clases
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 15](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 15 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
