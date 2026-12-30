# Línea Base y Experimentos

> Sin una comparación, un número no dice nada.

---

## La línea base

Es lo más simple que funciona: una regla, la clase frecuente o una regresión logística. Responde dos preguntas:

- ¿El problema se puede aprender?
- ¿La red vale el esfuerzo?

En el ejemplo, la logística cuesta 1.44 por pedido. La red tiene que bajar de ahí. Si no lo logra, entrega la línea base: es un resultado honesto y más fácil de mantener.

## El recorrido

![Entrenar y elegir muchas veces; examinar una](../0-assets/03-recorrido.svg)

Con validación puedes equivocarte y volver. Con la prueba, no.

## Un experimento, una fila

```python
experimentos.shape    # (9, 3)
resumen["mean"].round(3).tolist()    # [1.395, 1.395, 1.383]
resumen["std"].round(3).tolist()    # [0.01, 0.024, 0.011]
```

| Neuronas | Costo en validación (3 semillas) |
|:---:|:---:|
| 8 | 1.395 ± 0.010 |
| 32 | 1.395 ± 0.024 |
| 128 | 1.383 ± 0.011 |

La de 128 parece mejor por 0.012. Es lo mismo que cambia al usar otra semilla: **es un empate**.

## Elegir con una regla

Escríbela antes de mirar la tabla. La del ejemplo: la red más pequeña a menos de 0.03 de la mejor. Gana la de 8 neuronas: 49 parámetros en lugar de 769.

## Reglas de orden

- Cambia **una cosa** por experimento.
- Guarda la configuración, la semilla y el resultado en un archivo, no en tu memoria.
- Un comando repite todo: `uv run python entrenar.py`.
- Decide cuántos experimentos harás y detente ahí.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Defender tu línea base
- [ ] Comparar una diferencia con el ruido entre semillas
- [ ] Elegir con una regla escrita antes
- [ ] Repetir tus experimentos con un comando

---

[➡️ Siguiente: Evaluar y Decidir](04-evaluar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-24](../README.md)
