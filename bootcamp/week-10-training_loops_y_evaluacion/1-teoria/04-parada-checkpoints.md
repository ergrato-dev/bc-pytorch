# Parada Temprana y Checkpoints

> Quedarse con la mejor época y poder continuar después.

---

## Parar a tiempo

La pérdida de validación baja, toca un mínimo y vuelve a subir. Los mejores pesos no son los últimos.

![Se conservan los pesos de la mejor época](../0-assets/04-parada-temprana.svg)

La **paciencia** es cuántas épocas seguidas sin mejorar toleras antes de detenerte. Si es muy corta, un salto casual te detiene antes de tiempo. Entre 5 y 20 es común.

```python
import copy

class ParadaTemprana:
    """Recuerda los mejores pesos y avisa cuándo detenerse."""

    def __init__(self, paciencia: int = 5):
        self.paciencia = paciencia
        self.mejor = float("inf")
        self.sin_mejorar = 0
        self.pesos: dict | None = None

    def actualizar(self, perdida_val: float, modelo: nn.Module) -> bool:
        """Retorna True si hay que detener el entrenamiento."""
        if perdida_val < self.mejor:
            self.mejor = perdida_val
            self.sin_mejorar = 0
            self.pesos = copy.deepcopy(modelo.state_dict())
        else:
            self.sin_mejorar += 1
        return self.sin_mejorar >= self.paciencia

parada = ParadaTemprana(paciencia=2)
[parada.actualizar(p, modelo) for p in [0.9, 0.5, 0.6, 0.7]]    # [False, False, False, True]
parada.mejor    # 0.5
```

Al terminar, **vuelve a los mejores pesos**: `modelo.load_state_dict(parada.pesos)`.

> `state_dict()` devuelve referencias, no copias. Sin `deepcopy`, "los mejores pesos" cambian en cada paso y terminas con los últimos.

## Reanudar un entrenamiento

Si el equipo se apaga en la época 40, no quieres empezar de cero. Para **continuar igual** no bastan los pesos: AdamW guarda dos promedios por parámetro, y el scheduler sabe en qué época va.

```python
torch.save(
    {
        "epoca": epoca,
        "modelo": modelo.state_dict(),
        "optimizador": optimizador.state_dict(),
        "mejor": mejor,
    },
    "ultimo.pt",
)

c = torch.load("ultimo.pt", weights_only=True)
modelo.load_state_dict(c["modelo"])
optimizador.load_state_dict(c["optimizador"])
inicio = c["epoca"] + 1
inicio    # 5
```

Si usas scheduler, agrega su `state_dict()`.

## Dos archivos, dos usos

| Archivo | Se guarda | Contiene | Para |
|---|---|---|---|
| `ultimo.pt` | Cada época | Modelo, optimizador, época | Reanudar |
| `mejor.pt` | Cuando mejora la validación | Modelo, configuración, ajuste de los datos | Predecir |

La carpeta de checkpoints no va a Git: agrégala a `.gitignore`.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar la paciencia
- [ ] Restaurar el mejor modelo
- [ ] Guardar lo necesario para reanudar
- [ ] Distinguir checkpoint de entrenamiento y de predicción

---

[➡️ Siguiente: Diagnosticar y Reproducir](05-diagnostico.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-10](../README.md)
