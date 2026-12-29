# El Espacio de Búsqueda

> Rangos, escalas y por qué el azar le gana a la rejilla.

---

## La escala importa

La tasa de aprendizaje puede ir de 0.00001 a 1. Si sorteas en escala lineal, casi nunca pruebas valores pequeños:

```python
rng = np.random.default_rng(42)
lineal = rng.uniform(1e-5, 1, 1000)
logaritmica = 10 ** rng.uniform(-5, 0, 1000)
round((lineal < 0.01).mean(), 2), round((logaritmica < 0.01).mean(), 2)    # (0.01, 0.6)
```

En escala lineal, solo el 1% de los intentos queda por debajo de 0.01, que es donde suele estar lo bueno.

| Hiperparámetro | Escala | Rango inicial |
|---|---|---|
| Tasa de aprendizaje | Logarítmica | 1e-5 a 1e-1 |
| Decaimiento | Logarítmica | 1e-6 a 1e-1 |
| Dimensión oculta | Logarítmica, enteros | 16 a 512 |
| Dropout | Lineal | 0 a 0.6 |
| Lote | Lista de opciones | 16, 32, 64, 128 |

Regla: si pasar de 0.001 a 0.01 se siente como un paso y de 0.5 a 0.51 no, la escala es logarítmica.

## Rejilla

Probar todas las combinaciones crece muy rápido:

```python
5 ** 2, 5 ** 4, 5 ** 6    # (25, 625, 15625)
```

Y tiene un problema peor. Con 9 intentos en dos hiperparámetros, una rejilla de 3 × 3 prueba **3 valores** de cada uno. Si solo uno importa, repites cada valor 3 veces para nada.

![Nueve intentos: la rejilla prueba 3 tasas, el azar prueba 9](../0-assets/02-rejilla-azar.svg)

## Al azar

Nueve intentos al azar prueban **nueve** valores de cada hiperparámetro. Como casi siempre importan uno o dos, y no sabes cuáles, el azar aprovecha mejor el presupuesto. Además puedes parar cuando quieras.

La rejilla sirve cuando hay uno o dos hiperparámetros y quieres un mapa completo para explicarlo.

## Los bordes hablan

Si el mejor valor quedó pegado al límite del rango, el óptimo puede estar afuera. Amplía ese lado y repite.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Elegir escala lineal o logarítmica
- [ ] Calcular el costo de una rejilla
- [ ] Explicar por qué el azar aprovecha mejor los intentos
- [ ] Reconocer un rango demasiado estrecho

---

[➡️ Siguiente: Buscar con Optuna](03-optuna.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-21](../README.md)
