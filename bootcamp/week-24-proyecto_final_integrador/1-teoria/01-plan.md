# Del Problema al Plan

> Un proyecto empieza con una decisión, no con un modelo.

---

## Primero, la decisión

Completa esta frase antes de abrir un notebook:

> Con esta predicción, **alguien** hará **algo distinto**.

En el ejemplo de la semana: la tienda **llama al cliente** antes de enviar los pedidos con riesgo de devolución. Si nadie hará nada distinto, cambia de pregunta.

## Después, el costo de cada error

Llamar cuesta 2 mil pesos. Una devolución cuesta 12 mil. Suponemos que la llamada la evita.

![Costo por pedido de cinco formas de decidir](../0-assets/01-decision.svg)

```python
round((real == nadie).mean(), 2)    # 0.7
round((real == todos).mean(), 2)    # 0.3
round(costo(real, nadie), 2)    # 3.62
round(costo(real, todos), 2)    # 2.0
```

No llamar a nadie acierta más y cuesta casi el doble. La exactitud no sabe que un error es seis veces más caro que el otro. Por eso la métrica sale de la decisión.

Si no conoces los costos, pregúntalos o escribe tu supuesto. Un supuesto escrito se puede discutir; uno escondido, no.

## El criterio de éxito

Escríbelo **antes** de entrenar:

| Pregunta | En el ejemplo |
|---|---|
| ¿Qué mido? | Costo medio por pedido |
| ¿Contra qué comparo? | Regresión logística |
| ¿Cuánto debe mejorar? | Al menos 0.05 (50 pesos por pedido) |
| ¿Dónde se mide? | En clientes que nadie ha visto, una sola vez |

Si lo escribes después, es muy fácil elegir el criterio que ya cumples.

## Recorta

Tienes 4 horas de proyecto. Divide lo que imaginas en tres listas:

- **Imprescindible**: sin esto no hay decisión.
- **Si sobra tiempo**: los opcionales.
- **No esta vez**: escríbelo, para dejar de pensar en ello.

Un proyecto pequeño y terminado enseña más que uno grande a medias.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Decir qué decisión cambia con tu modelo
- [ ] Explicar por qué la exactitud puede engañar
- [ ] Escribir un criterio de éxito antes de entrenar
- [ ] Nombrar algo que dejas fuera

---

[➡️ Siguiente: Datos sin Fugas](02-datos.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-24](../README.md)
