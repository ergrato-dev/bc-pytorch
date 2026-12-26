# Dispositivo y Análisis de Errores

> Código que corre en CPU o GPU, y qué mirar después de la métrica.

---

## Un código para cualquier equipo

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
modelo = nn.Linear(3, 2).to(device)
x = torch.randn(4, 3).to(device)
modelo(x).device.type == device.type    # True
```

El modelo se mueve **una vez**; los datos, **en cada lote**. Crea el optimizador después de mover el modelo. Para usar NumPy o Matplotlib, regresa a CPU: `tensor.cpu()`.

La GPU gana con modelos y lotes grandes. En redes pequeñas, copiar los datos puede costar más que calcular.

## Primero, las líneas base

Una red con 85% de aciertos, ¿es buena? Depende:

| Modelo | Exactitud | Lectura |
|---|:---:|---|
| Clase más frecuente | 0.40 | El mínimo aceptable |
| Regresión logística | 0.84 | Una sola capa lineal |
| Tu red | 0.85 | Casi todo el mérito es de los datos |

Si la red apenas supera a la regresión logística, usa la regresión: es más simple, más rápida y más fácil de explicar. En tablas, compara también con árboles potenciados (`HistGradientBoostingClassifier` de scikit-learn).

## Los errores enseñan

![Del número a la acción](../0-assets/05-analisis-errores.svg)

Los más útiles son los errores **con mucha seguridad**:

```python
logits = torch.tensor([[4.0, 0.0], [0.2, 0.0], [0.0, 3.0], [5.0, 0.0]])
real = torch.tensor([0, 1, 1, 1])
seguridad, predicha = torch.softmax(logits, dim=1).max(dim=1)
equivocados = (predicha != real).nonzero().squeeze(1)
peores = equivocados[seguridad[equivocados].argsort(descending=True)]
peores.tolist()    # [3, 1]
```

El ejemplo 3 es el primero que hay que mirar. Suelen aparecer tres causas:

- **Etiqueta incorrecta**: el modelo tenía razón. Corrige los datos.
- **Caso raro**: hay pocos ejemplos así. Consigue más.
- **Falta información**: ni una persona podría decidir con esas columnas. Agrega una característica.

## Por grupos

La exactitud general puede esconder un grupo mal atendido. Calcula la métrica para cada ciudad, tipo de producto o rango de edad. Si un grupo sale mucho peor, dilo en tus conclusiones.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Escribir código que funcione en CPU y GPU
- [ ] Comparar con dos líneas base
- [ ] Encontrar los errores más seguros
- [ ] Convertir errores en acciones

---

[➡️ Siguiente: Notebook interactivo](notebooks/11_redes_feedforward.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-11](../README.md)
