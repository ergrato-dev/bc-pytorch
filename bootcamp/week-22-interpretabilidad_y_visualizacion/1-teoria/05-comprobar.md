# Comprobar una Explicación

> Un mapa bonito no es una prueba.

---

## Ocultar y medir

En la semana 18, redes con el mismo acierto miraban palabras distintas. Los pesos de atención muestran de dónde sale la información, pero no qué pasaría sin ella. Eso se averigua **ocultando** cada palabra:

```python
borrado = importancia_borrado(red_texto, ids_val)
palabras = val[0][0].split()
palabras[borrado[0].argmax()]                       # 'despacho'
palabras[atencion[0, : len(palabras)].argmax()]     # 'pésimo'
```

Las dos palabras forman la respuesta: "el despacho pésimo". Cada método señaló una.

La caída es pequeña: ocultar una sola palabra casi no mueve a esta red. Si los otros dos aspectos están bien, puede responder **por descarte**. Que una palabra no haga falta no significa que no se use.

## Prueba 1: ¿le gana al azar?

Oculta las palabras en el orden que propone la explicación y mira la probabilidad de la clase elegida. Una buena explicación la hunde pronto:

```python
azar = torch.rand(ids_val.shape, generator=torch.Generator().manual_seed(0))
curvas = [curva_borrado(red_texto, ids_val, ordenar(p, ids_val)) for p in (borrado, atencion, azar)]
[round(c[3], 2) for c in curvas]    # [0.42, 0.76, 0.93]
```

![Probabilidad al ocultar palabras en tres órdenes](../0-assets/05-borrado.svg)

Con otra semilla, la atención puede quedar igual o peor que el azar. Una curva es una medida con ruido: repítela.

El borrado juega con ventaja, porque se calcula con la misma operación con que se mide. Que gane es lo mínimo que se le pide.

## Prueba 2: ¿depende del modelo?

Repite la explicación con una red de pesos **al azar**. Si sale parecida, no habla de lo que aprendió tu modelo:

```python
torch.manual_seed(99)
sin_entrenar = GRUAtencion()
parecido(borrado, importancia_borrado(sin_entrenar, ids_val), ids_val) < 0.5    # True
```

Algunos métodos de mapas para imágenes fallan esta prueba: dibujan los bordes del objeto, con o sin entrenamiento.

## Prueba 3: un caso con respuesta conocida

Planta un atajo a propósito, como la etiqueta de la lección 4. Si el método no lo encuentra, tampoco encontrará los que no conoces.

Un caso medido con comentarios de tienda: se plantó la frase "pagué con tarjeta" en una sola clase. Ocultar palabra por palabra **no** la señaló, con ninguna de 3 semillas: al quitar una, quedaban las otras dos. Los gradientes integrados la pusieron en los primeros puestos las 3 veces. Cuando la señal se repite, oculta **grupos** de palabras, igual que barajas juntas las columnas gemelas.

## Cuidado con la marca

Una palabra oculta es una entrada rara. Si el modelo nunca la vio, la caída mide **sorpresa** y no importancia. Por eso la red del notebook se entrenó ocultando el 10% de las palabras. En BERT, la marca `[MASK]` ya cumple ese papel.

## Qué reportar

- La pregunta, el método y sus ajustes: referencia, capa o marca.
- Un resultado sobre muchos ejemplos, no solo los que se ven bien.
- La comparación con el azar.
- Lo que la explicación **no** permite concluir.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Medir la importancia de una palabra al ocultarla
- [ ] Comparar una explicación con el azar
- [ ] Repetirla con una red sin entrenar
- [ ] Reportar los límites de la explicación

---

[➡️ Siguiente: Notebook interactivo](notebooks/22_interpretabilidad.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-22](../README.md)
