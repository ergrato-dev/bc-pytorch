# 📋 Cheat Sheet - Semana 21: Optimización de Hiperparámetros

## Protocolo

1. Ruido: 5 semillas o más de la línea base
2. Espacio: 3 a 5 hiperparámetros con su escala
3. Búsqueda en validación
4. Los 3 mejores con semillas nuevas
5. Prueba, una sola vez

## Espacio

```python
trial.suggest_float("lr", 1e-5, 1e-1, log=True)
trial.suggest_int("ancho", 16, 512, log=True)
trial.suggest_float("dropout", 0.0, 0.6)
trial.suggest_categorical("lote", [16, 32, 64])
```

## Estudio

```python
estudio = optuna.create_study(
    direction="maximize",
    sampler=optuna.samplers.TPESampler(seed=0),
    pruner=optuna.pruners.MedianPruner(n_startup_trials=5, n_warmup_steps=3),
)
estudio.optimize(objetivo, n_trials=30)
estudio.best_params, estudio.best_value
```

## Corte

```python
trial.report(valor, epoca)
if trial.should_prune():
    raise optuna.TrialPruned()
```

## Revisar

```python
estudio.trials_dataframe().to_csv("intentos.csv", index=False)
optuna.importance.get_param_importances(estudio)
```

## Recuerda

`best_value` exagera. Se reporta la prueba del elegido, con media y desviación.

---

[⬅️ Volver a Week-21](../README.md) | [📖 Glosario](glosario.md)
