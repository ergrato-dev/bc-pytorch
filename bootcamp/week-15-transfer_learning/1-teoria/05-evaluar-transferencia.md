# ¿Valió la Pena?

> Líneas base, curva de datos y límites.

---

## Compara contra algo

Un 92% no dice nada solo. Mide en la misma validación:

1. **Clase mayoritaria**: el mínimo que hay que superar.
2. **Red desde cero**: tu CNN de la semana 13.
3. **Misma red con pesos al azar**: cuerpo congelado sin entrenar. Muestra cuánto aporta el conocimiento previo y cuánto la arquitectura.

## Curva de datos

Entrena con 5, 10, 20 y 50 imágenes por clase y mide siempre en la misma validación.

![Con pocos datos la ventaja es grande](../0-assets/05-curva-datos.svg)

- Si la curva **sigue subiendo** al final, más imágenes ayudarán.
- Si ya es **plana**, más imágenes no bastan: prueba fine-tuning u otro modelo.
- La red desde cero suele acercarse cuando hay muchos datos.

Con 5 imágenes por clase el resultado depende de **cuáles** te tocaron. Repite con varias muestras y reporta media y desviación.

## Comparaciones tramposas

- **Tus clases ya están en ImageNet.** Las hormigas y las abejas de las prácticas lo están. El resultado será mejor que con un tema nuevo.
- **Tus fotos salieron de internet.** Podrían ser parte del entrenamiento original.
- **Fotos casi iguales** en entrenamiento y validación. Búscalas con similitud coseno.
- **El fondo delata la clase.** Si todas las abejas están sobre flores, quizá aprendió flores.

## Siguiente paso

| Qué ves | Qué probar |
|---|---|
| Entrenamiento y validación bajos | Otro modelo o fine-tuning |
| Entrenamiento alto, validación baja | Más datos, más weight decay |
| Falla siempre en la misma clase | Revisar sus fotos y etiquetas |
| Bien, pero lento | Un modelo más pequeño |

El fine-tuning de la semana 16 parte de este modelo. Guarda tus resultados: serán la línea base.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Comparar contra tres líneas base
- [ ] Dibujar una curva de datos
- [ ] Detectar una comparación tramposa
- [ ] Decidir el siguiente paso

---

[➡️ Siguiente: Notebook interactivo](notebooks/15_transfer_learning.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-15](../README.md)
