# Medir, Versionar y Vigilar

> Desplegar no es el final: ahora el modelo trabaja sin ti.

---

## ¿Cuánto tarda?

El **promedio** esconde los casos lentos. Usa percentiles: el **p50** es el caso típico, y 95 de cada 100 respuestas tardan el **p95** o menos.

![Dónde se va el tiempo](../0-assets/05-latencia.svg)

Medido en el notebook, con el modelo de esta semana:

| Qué se mide | p50 aproximado |
|---|:---:|
| Solo el modelo, un pedido | 0.01 ms |
| Solo el modelo, 1000 pedidos juntos | 0.05 ms |
| Cargar el modelo y predecir | 1 ms |
| Petición completa con `TestClient` | 3 ms |

En tu equipo los números serán otros; las proporciones, parecidas. Tres conclusiones:

- Mide **desde fuera**. El modelo es una parte mínima de lo que espera el cliente.
- Cargar el modelo en cada petición cuesta unas 100 veces más que usarlo. Con una red grande serían segundos.
- Si puedes juntar pedidos, hazlo: 1000 juntos cuestan mucho menos que 1000 por separado.

Descarta las primeras llamadas: siempre son más lentas.

## Versiones

Cada respuesta dice qué versión la produjo. Sin eso, no puedes investigar una queja de la semana pasada.

La imagen lleva la misma versión en su etiqueta: `devoluciones:1.0.0`. No reutilices una etiqueta ni uses `latest`: no sabrías qué está corriendo. Para **volver atrás**, arranca la etiqueta anterior. Funciona solo si no la borraste.

## Qué registrar

- Hora, versión, código de respuesta y duración.
- Un resumen de las entradas, para vigilarlas.
- **Nunca** datos personales ni contraseñas. Un registro lo lee mucha gente y se guarda por años.

## El mundo cambia

En producción no sabes de inmediato si acertaste: la devolución ocurre días después. Las entradas sí las tienes. Compáralas con las del entrenamiento:

```python
retrasados = X_val.clone()
retrasados[:, 0] = (retrasados[:, 0] + 4).clamp(max=15)
cambio = (retrasados.mean(dim=0) - modelo.media) / modelo.desviacion
round(cambio[0].item(), 1)    # 0.7
```

La media de `dias_envio` se movió 0.7 desviaciones. El modelo pasó de prever un 50% de devoluciones a un 76%. ¿Está mal? No necesariamente: quizá de verdad habrá más. Es una **señal para revisar**, no una prueba.

## Antes de reentrenar

1. ¿Cambió el mundo, o alguien cambió las unidades?
2. Consigue respuestas reales recientes y mide.
3. Reentrena y compara con la versión actual, en los mismos datos.
4. Publica con otra versión y conserva la anterior.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Leer un p95
- [ ] Explicar por qué se mide desde fuera
- [ ] Volver a una versión anterior
- [ ] Detectar que cambiaron las entradas y decir qué no demuestra

---

[➡️ Siguiente: Notebook interactivo](notebooks/23_despliegue.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-23](../README.md)
