# Evaluar y Decidir

> La prueba se abre una vez, cuando ya no queda nada por elegir.

---

## El umbral

La red da una probabilidad. ¿Desde cuál se llama? No llamar cuesta, en promedio, `p × 12`. Llamar cuesta 2. Conviene llamar cuando `p × 12 >= 2`:

```python
round(UMBRAL, 2)    # 0.17
```

Usar 0.5 por costumbre cuesta 1.91 en validación; con 0.17 cuesta 1.41. Esta cuenta necesita probabilidades razonables: compruébala siempre en validación.

## El examen final

Con modelo, umbral y criterio decididos:

```python
round(costos_red.mean(), 2)    # 1.34
round(costos_base.mean(), 2)    # 1.46
round(ahorro.mean(), 2)    # 0.12
```

Si miras la prueba y vuelves a ajustar, deja de ser una prueba: es otra validación.

## Un número y su intervalo

Con otros clientes el ahorro habría sido distinto. Para estimar cuánto, repetimos el sorteo de clientes 2000 veces (*bootstrap*):

```python
intervalo(test, ahorro)    # (0.02, 0.23)
```

![El ahorro y su intervalo](../0-assets/04-intervalo.svg)

- No incluye el cero: hay evidencia de que la red ahorra.
- El extremo bajo es 0.02: quizá ahorra muy poco. El plan pedía 0.05.

La conclusión honesta: **cumple el criterio en esta prueba, pero el ahorro real podría ser menor**. Se comparan los mismos pedidos con los dos modelos; comparar dos intervalos por separado sería menos preciso.

## Mira por grupos

| Antigüedad | Clientes | Costo | Intervalo |
|---|:---:|:---:|:---:|
| Menos de 12 meses | 19 | 1.37 | 1.16 a 1.58 |
| 12 meses o más | 81 | 1.33 | 1.20 a 1.46 |

No se ve una diferencia clara. Tampoco se puede descartar: 19 clientes son pocos.

## Mira los errores

Lee uno por uno al menos tres errores con mucha seguridad. A menudo el problema está en el dato, no en el modelo.

## ¿Y si no cumple?

Se informa igual. Un proyecto que demuestra que la red no supera a la regla simple está **bien hecho**. Lo que no vale es cambiar el criterio después de ver el resultado.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Sacar un umbral de los costos
- [ ] Explicar por qué la prueba se usa una vez
- [ ] Leer un intervalo del ahorro
- [ ] Informar un resultado que no cumple

---

[➡️ Siguiente: Entregar y Sustentar](05-entregar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-24](../README.md)
