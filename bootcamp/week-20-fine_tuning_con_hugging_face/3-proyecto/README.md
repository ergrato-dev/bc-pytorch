# 🚀 Proyecto Semana 20: Fine-tuning sobre tu Corpus

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Adaptar un modelo preentrenado a los textos de tu dominio y decidir, con números, si vale la pena frente a opciones más baratas.

## 🧭 Tu dominio

Los ejemplos usan comentarios de una tienda, que no se asigna a nadie. Usa el **corpus de la semana 18**, con la misma división. Si lo generaste con plantillas, agrega 60 textos o más escritos con libertad: un modelo preentrenado no puede lucirse con frases de molde. No uses textos que identifiquen a personas.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Elección del modelo (10 pts)

- [ ] Compara 2 modelos del Hub: idioma, tamaño, licencia, formato y quién lo publica
- [ ] Usa uno con licencia que lo permita, pesos `safetensors` y **revisión fija**
- [ ] Sin `trust_remote_code`

#### R2: Preparación (10 pts)

- [ ] Distribución del largo en tokens y `max_length` justificado
- [ ] Porcentaje de textos que se cortan
- [ ] Prueba: el vector de un texto no cambia si el lote agrega relleno

#### R3: Sonda (15 pts)

- [ ] Media con máscara y regresión logística
- [ ] Curva de F1 con 3 cantidades de textos de entrenamiento

#### R4: Fine-tuning (20 pts)

- [ ] Capas congeladas, dos tasas de aprendizaje, calentamiento y recorte
- [ ] 3 semillas: F1 macro en validación, media y desviación
- [ ] Prueba: los pesos congelados no cambiaron

#### R5: Decisión y entrega (15 pts)

- [ ] Tabla con clase más frecuente, TF-IDF, tu modelo de la semana 18, sonda y fine-tuning: F1, tiempo y tamaño
- [ ] Resultado en prueba del elegido, medido una sola vez
- [ ] Carga sin conexión con `local_files_only=True`
- [ ] Ficha: modelo base y revisión, licencia, datos, resultados por clase y para qué **no** sirve

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: buscador: dada una frase, retorna los 5 textos más parecidos. Evalúa 10 consultas.
- **O2 (10 pts)**: compara congelar 0, 6 y 12 bloques.
- **O3 (10 pts)**: agrega la respuesta "no sé" con un umbral, y mide cuántos errores evita y cuántos aciertos pierde.

## 🚀 Plan de Trabajo (3 horas)

1. Elección y descarga (25 min)
2. Preparación y sonda (40 min)
3. Fine-tuning con 3 semillas (60 min)
4. Decisión y prueba (30 min)
5. Ficha y README (25 min)

## 💡 Tips

- Descarga el modelo antes de sentarte a trabajar.
- Si no tienes GPU, usa un modelo de menos de 500 MB y congela la mitad.
- Si el fine-tuning queda por debajo de la sonda, revisa las tasas y el resumen que espera el modelo. Si aun así pierde, elegir la sonda es una respuesta correcta.
- No subas los pesos al repositorio: entrega el código que los produce.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-20/
├── README.md            # Dominio, tabla de resultados y decisión
├── FICHA.md             # Ficha del modelo entregado
├── textos.csv           # Corpus de la semana 18, ampliado si hizo falta
└── fine_tuning.ipynb    # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 20](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 20 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 27/12/2026
