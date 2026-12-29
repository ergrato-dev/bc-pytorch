# Qué Ajustar y en Qué Orden

> No todos los botones importan igual.

---

## Dos clases de números

- **Parámetros**: los aprende el entrenamiento. Pesos y sesgos.
- **Hiperparámetros**: los eliges tú **antes** de entrenar. No tienen gradiente: solo se conocen probando.

## Un orden razonable

| Prioridad | Hiperparámetro | Por qué |
|:---:|---|---|
| 1 | Tasa de aprendizaje | Decide si la red aprende algo |
| 2 | Tamaño del modelo y épocas | Cuánto puede aprender |
| 3 | Regularización: Dropout, decaimiento | Cuánto memoriza |
| 4 | Tamaño del lote | Más que nada, velocidad y memoria |

![La tasa de aprendizaje tiene una zona buena estrecha](../0-assets/01-tasa.svg)

No todo se busca. El número de clases, la métrica o la división de los datos **no** son hiperparámetros: los define el problema.

## Primero, el ruido

La misma configuración da resultados distintos con otra semilla:

```python
valores = [exactitud(entrenar(semilla=s), i_val) for s in range(8)]
max(valores) - min(valores) > 0.02    # True
```

Aquí la diferencia entre la mejor y la peor semilla pasa de 2 puntos. Si comparas dos configuraciones con una corrida cada una y una gana por 1 punto, **no sabes nada**.

Mide esa variación antes de buscar. Es tu regla: diferencias menores no cuentan.

## Una línea base

Anota el resultado de tu configuración actual, con varias semillas. Una búsqueda que no la supera también es un resultado: ya estabas bien.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Distinguir parámetro de hiperparámetro
- [ ] Ordenar qué ajustar primero
- [ ] Medir la variación entre semillas
- [ ] Fijar una línea base antes de buscar

---

[➡️ Siguiente: El Espacio de Búsqueda](02-espacio-busqueda.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-21](../README.md)
