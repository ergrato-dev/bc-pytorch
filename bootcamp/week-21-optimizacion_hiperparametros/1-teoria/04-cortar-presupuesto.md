# Cortar Temprano y Cuidar el Presupuesto

> No gastes 50 épocas en lo que se ve mal en la tercera.

---

## La mayoría de los intentos son malos

Una tasa demasiado alta se nota en pocas épocas. Terminar ese entrenamiento es tirar tiempo. **Cortar** (*pruning*) detiene los intentos que van peor que los demás en el mismo punto.

![Los intentos que van por debajo de la mediana se detienen](../0-assets/04-corte.svg)

## Avisar y preguntar

El objetivo informa su avance y pregunta si debe seguir:

```python
def objetivo(trial: optuna.Trial) -> float:
    def avisar(epoca: int, red: nn.Module) -> None:
        trial.report(exactitud(red, i_val), epoca)
        if trial.should_prune():
            raise optuna.TrialPruned()

    return exactitud(entrenar(**proponer(trial), avisar=avisar), i_val)

estudio = optuna.create_study(
    direction="maximize",
    sampler=optuna.samplers.TPESampler(seed=0),
    pruner=optuna.pruners.MedianPruner(n_startup_trials=5, n_warmup_steps=3),
)
estudio.optimize(objetivo, n_trials=30)
epocas = sum(len(t.intermediate_values) for t in estudio.trials)
epocas < 30 * 15    # True
```

| Opción | Significado |
|---|---|
| `n_startup_trials=5` | Los primeros 5 no se cortan: hacen falta para comparar |
| `n_warmup_steps=3` | Nadie se corta antes de la época 3 |

## El riesgo

Algunas configuraciones arrancan lento y terminan bien: tasas bajas, Dropout alto, calentamiento. Un corte agresivo las elimina siempre, y la búsqueda termina prefiriendo lo que aprende **rápido**, no lo que aprende **mejor**. Sube `n_warmup_steps` si tu modelo usa calentamiento.

## Calcular antes de lanzar

```python
def horas(intentos: int, segundos: float, semillas: int = 1) -> float:
    return round(intentos * segundos * semillas / 3600, 1)

horas(30, 60), horas(30, 60, semillas=3), horas(200, 600)    # (0.5, 1.5, 33.3)
```

Cuatro formas de gastar menos:

1. Buscar con una parte de los datos y confirmar con todos.
2. Menos épocas en la búsqueda.
3. Congelar lo que casi no influye.
4. Partir de los valores del artículo o la ficha del modelo.

Cada corrida consume energía. Doscientos intentos para ganar 0.2 puntos, que ni siquiera superan el ruido, no se justifican.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Informar el avance de un intento
- [ ] Configurar un corte por mediana
- [ ] Explicar qué configuraciones perjudica el corte
- [ ] Estimar el tiempo total antes de empezar

---

[➡️ Siguiente: Confirmar sin Engañarse](05-confirmar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-21](../README.md)
