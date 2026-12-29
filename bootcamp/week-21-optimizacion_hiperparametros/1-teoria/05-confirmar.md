# Confirmar sin Engañarse

> El mejor de muchos intentos siempre parece mejor de lo que es.

---

## La suerte del ganador

Imagina 50 configuraciones **idénticas**, de 90% real, con un ruido de 1 punto:

```python
rng = np.random.default_rng(42)
medidas = rng.normal(90, 1, size=(1000, 50))    # 1000 búsquedas de 50 intentos
round(medidas.max(axis=1).mean(), 1)            # 92.3
```

El ganador aparenta 92.3 y sigue siendo de 90. No es un error de cálculo: al elegir el máximo, eliges también la **suerte**. Cuantos más intentos, mayor el engaño.

![El mejor valor de la búsqueda baja al medirlo de nuevo](../0-assets/05-suerte.svg)

## El protocolo

1. **Buscar** en validación, con una semilla por intento.
2. **Confirmar**: reentrenar los 3 mejores y la línea base con 5 semillas **nuevas**.
3. **Elegir** por la media, y a igualdad, el más simple.
4. **Medir en prueba** una sola vez, solo el elegido.

```python
def confirmar(config: dict, semillas=range(10, 15)) -> tuple[float, float]:
    """Media y desviación con semillas que la búsqueda no usó."""
    valores = [exactitud(entrenar(**config, semilla=s), i_val) for s in semillas]
    return float(np.mean(valores)), float(np.std(valores, ddof=1))

base = confirmar({})
buena = confirmar({"lr": 1e-2})
buena[0] > base[0] + base[1]    # True
```

El número que se reporta es el de prueba. `best_value` no se publica nunca como resultado.

## Sobreajustar la validación

Después de cientos de intentos, la configuración se adapta a los ejemplos de validación, aunque ninguno se use para entrenar. Señal: la diferencia entre validación y prueba crece con la búsqueda. Si tienes pocos datos, haz la búsqueda con validación cruzada.

## ¿Qué importó?

```python
def objetivo(trial: optuna.Trial) -> float:
    return exactitud(entrenar(**proponer(trial)), i_val)

estudio = optuna.create_study(direction="maximize", sampler=optuna.samplers.TPESampler(seed=0))
estudio.optimize(objetivo, n_trials=30)
importancia = optuna.importance.get_param_importances(estudio)
abs(sum(importancia.values()) - 1) < 1e-6    # True
```

La importancia dice qué hizo variar el resultado **dentro del rango que probaste**. Con pocos intentos es una pista, no una conclusión: cambia con la semilla.

## Qué reportar

- El espacio de búsqueda, el método, la cantidad de intentos y el tiempo.
- La línea base y el elegido, con media y desviación en las mismas semillas.
- El resultado en prueba.

"Usamos lr=0.004" no se puede evaluar. "30 intentos con TPE, lr entre 1e-5 y 1" sí.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar por qué el mejor intento exagera
- [ ] Confirmar con semillas nuevas
- [ ] Medir en prueba una sola vez
- [ ] Reportar la búsqueda completa

---

[➡️ Siguiente: Notebook interactivo](notebooks/21_hiperparametros.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-21](../README.md)
