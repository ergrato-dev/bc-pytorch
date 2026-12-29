# Buscar con Optuna

> Usar lo que ya probaste para elegir lo siguiente.

---

## Tres palabras

- **Estudio** (*study*): la búsqueda completa.
- **Intento** (*trial*): una configuración entrenada y medida.
- **Objetivo**: tu función. Recibe un intento y retorna un número.

## Un ejemplo mínimo

```python
def objetivo(trial: optuna.Trial) -> float:
    x = trial.suggest_float("x", -10, 10)
    return (x - 3) ** 2

estudio = optuna.create_study(sampler=optuna.samplers.TPESampler(seed=42))
estudio.optimize(objetivo, n_trials=60)
abs(estudio.best_params["x"] - 3) < 0.5    # True
```

Optuna nunca ve la fórmula. Solo ve pares (configuración, resultado).

## Cómo elige

El método por defecto, **TPE**, separa los intentos en buenos y malos. Después propone valores que se parezcan a los buenos y no a los malos. Los primeros 10 son al azar, para tener de dónde aprender.

![Cada intento informa al siguiente](../0-assets/03-ciclo.svg)

## Con una red

```python
def proponer(trial: optuna.Trial) -> dict:
    """El espacio de búsqueda."""
    return {
        "lr": trial.suggest_float("lr", 1e-5, 1.0, log=True),
        "ancho": trial.suggest_int("ancho", 8, 256, log=True),
        "dropout": trial.suggest_float("dropout", 0.0, 0.6),
        "decaimiento": trial.suggest_float("decaimiento", 1e-6, 0.1, log=True),
        "lote": trial.suggest_categorical("lote", [16, 32, 64, 128]),
    }

def objetivo(trial: optuna.Trial) -> float:
    return exactitud(entrenar(**proponer(trial)), i_val)

estudio = optuna.create_study(direction="maximize", sampler=optuna.samplers.TPESampler(seed=42))
estudio.optimize(objetivo, n_trials=20)
len(estudio.trials), sorted(estudio.best_params)
# (20, ['ancho', 'decaimiento', 'dropout', 'lote', 'lr'])
```

- `suggest_float`, `suggest_int` y `suggest_categorical` definen el espacio **mientras** se ejecuta.
- `direction="maximize"` es obligatorio con exactitud o F1: por defecto minimiza.
- La semilla del `sampler` hace repetible la búsqueda.

## Revisar lo que pasó

```python
tabla = estudio.trials_dataframe(attrs=("number", "value", "params", "state"))
tabla.shape    # (20, 8)
```

Guarda esa tabla en un CSV: es la evidencia de tu búsqueda. Míralas todas, no solo la mejor: si las 5 primeras tienen tasas parecidas y anchos muy distintos, el ancho no importa.

## Retomar otro día

Por defecto el estudio vive en memoria y se pierde al cerrar. Para conservarlo en un archivo:

```python
import tempfile
from optuna.storages import JournalStorage
from optuna.storages.journal import JournalFileBackend

archivo = tempfile.mkdtemp() + "/estudio.log"
guardado = optuna.create_study(
    study_name="digitos", storage=JournalStorage(JournalFileBackend(archivo)),
    direction="maximize", load_if_exists=True,
)
guardado.optimize(objetivo, n_trials=2)
len(guardado.trials)    # 2
```

Con `load_if_exists=True`, volver a ejecutar agrega intentos a los anteriores.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Definir estudio, intento y objetivo
- [ ] Escribir un objetivo para una red
- [ ] Explicar qué hace TPE con los resultados anteriores
- [ ] Guardar la tabla de intentos

---

[➡️ Siguiente: Cortar Temprano y Cuidar el Presupuesto](04-cortar-presupuesto.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-21](../README.md)
