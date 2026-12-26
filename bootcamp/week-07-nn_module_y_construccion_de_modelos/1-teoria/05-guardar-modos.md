# Modos, Guardar y Cargar

> Dejar un modelo listo para usarse después.

---

## Modo entrenamiento y evaluación

```python
modelo.train()    # modo por defecto al crear el modelo
modelo.eval()     # para validar, probar y predecir
```

Algunas capas cambian según el modo: Dropout y BatchNorm (semana 12). Con solo capas lineales y ReLU no hay diferencia, pero toma el hábito ahora.

> `eval()` **no** desactiva los gradientes y `no_grad()` **no** cambia el modo. Son independientes; para evaluar se usan ambos.

```python
modelo.eval()
with torch.no_grad():
    prediccion = modelo(X_test)
modelo.train()
```

## `state_dict`

Es un diccionario de nombre a tensor con los parámetros y buffers:

```python
modelo.state_dict().keys()
# odict_keys(['oculta.weight', 'oculta.bias', 'salida.weight', 'salida.bias'])
```

## Guardar y cargar

```python
torch.save(modelo.state_dict(), "modelo.pt")

nuevo = RedPequena(3, 32, 1)      # misma arquitectura
nuevo.load_state_dict(torch.load("modelo.pt", weights_only=True, map_location="cpu"))
nuevo.eval()
```

![Guardar y cargar](../0-assets/05-state-dict.svg)

- Se guardan los **valores**, no la clase. Para cargar necesitas el código del modelo y sus tamaños.
- Si la arquitectura no coincide, `load_state_dict` da error con los nombres o formas que fallan.
- `map_location="cpu"` permite cargar en CPU un modelo guardado en GPU.

> ⚠️ Un archivo `.pt` puede contener código que se ejecuta al cargarlo. `weights_only=True` lo restringe a tensores y tipos simples; es el valor por defecto desde PyTorch 2.6. No lo desactives con archivos de origen desconocido.

## Guardar lo necesario para predecir

Los pesos solos no bastan: hay que transformar los datos nuevos igual que los de entrenamiento.

```python
torch.save(
    {
        "config": {"entradas": 3, "ocultas": 32, "salidas": 1},
        "pesos": modelo.state_dict(),
        "media": media,
        "desviacion": desviacion,
    },
    "checkpoint.pt",
)

datos = torch.load("checkpoint.pt", weights_only=True)
modelo = RedPequena(**datos["config"])
modelo.load_state_dict(datos["pesos"])
```

Comprueba siempre que el modelo cargado predice **lo mismo** que el original.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Distinguir `eval()` de `no_grad()`
- [ ] Guardar y cargar un `state_dict`
- [ ] Explicar el riesgo de cargar archivos desconocidos
- [ ] Incluir en el checkpoint lo necesario para predecir

---

[➡️ Siguiente: Notebook interactivo](notebooks/07_nn_module.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-07](../README.md)
