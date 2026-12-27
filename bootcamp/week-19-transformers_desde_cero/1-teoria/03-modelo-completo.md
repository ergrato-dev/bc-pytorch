# El Modelo Completo

> De ids a la probabilidad del símbolo siguiente.

---

## El recorrido

![De los ids a los puntajes](../0-assets/03-modelo.svg)

1. Cada id se convierte en un vector, y se le suma su posición.
2. Pasa por los bloques.
3. Una norma final y una capa lineal dan un puntaje por cada símbolo del vocabulario.

```python
class Transformer(nn.Module):
    """Modelo de lenguaje: ids [N, T] -> puntajes [N, T, vocabulario]."""

    def __init__(self, vocabulario: int, dim: int = 64, cabezas: int = 4, bloques: int = 2, contexto: int = 64):
        super().__init__()
        self.contexto = contexto
        self.simbolo = nn.Embedding(vocabulario, dim)
        self.posicion = nn.Embedding(contexto, dim)
        self.bloques = nn.Sequential(*[Bloque(dim, cabezas) for _ in range(bloques)])
        self.norma = nn.LayerNorm(dim)
        self.salida = nn.Linear(dim, vocabulario, bias=False)
        self.salida.weight = self.simbolo.weight    # la misma tabla para leer y escribir
        for m in self.modules():
            if isinstance(m, (nn.Linear, nn.Embedding)):
                nn.init.normal_(m.weight, std=0.02)

    def forward(self, ids: torch.Tensor) -> torch.Tensor:
        x = self.simbolo(ids) + self.posicion(torch.arange(ids.shape[1], device=ids.device))
        return self.salida(self.norma(self.bloques(x)))

modelo = Transformer(vocabulario=30)
modelo(torch.randint(0, 30, (2, 64))).shape    # torch.Size([2, 64, 30])
parametros(modelo)                             # 106112
```

## Una predicción por posición

La salida es `[N, T, vocabulario]`: **cada** posición predice la que sigue. Una frase de 64 símbolos da 64 ejemplos de entrenamiento en una sola pasada. Sin máscara causal no se podría: la respuesta estaría a la vista.

## Compartir la tabla

`simbolo` convierte id en vector y `salida` hace lo contrario. Usar la misma tabla ahorra parámetros y suele ayudar cuando hay pocos datos. Es lo mismo que hiciste al comparar vectores en la semana 18: el puntaje es un producto punto con cada símbolo.

## La inicialización importa

Con `std=0.02` los puntajes empiezan cerca de cero, así que el modelo arranca sin preferencias. La pérdida inicial debe ser la de adivinar entre `V` símbolos, `ln(V)`:

```python
torch.manual_seed(42)
ids = torch.randint(0, 30, (16, 65))
perdida = F.cross_entropy(Transformer(30)(ids[:, :-1]).flatten(0, 1), ids[:, 1:].flatten())
abs(perdida.item() - math.log(30)) < 0.1    # True
```

Es la primera prueba de cualquier modelo de lenguaje. Si empieza muy por encima, revisa la inicialización; si empieza muy por debajo, hay una fuga.

## Prueba de que no mira el futuro

```python
otros = ids.clone()
otros[:, 40:] = 0
modelo = modelo.eval()
torch.allclose(modelo(ids[:, :64])[:, :40], modelo(otros[:, :64])[:, :40], atol=1e-5)    # True
```

## Qué cambia al crecer

```python
[parametros(Transformer(30, dim=d)) for d in (64, 128, 256)]    # [106112, 408832, 1604096]
```

El doble de dimensión cuesta unas 4 veces más. Agregar bloques crece de forma lineal.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Describir el recorrido de los ids a los puntajes
- [ ] Explicar por qué una frase da muchos ejemplos
- [ ] Comprobar la pérdida inicial contra ln(V)
- [ ] Probar que el modelo no mira el futuro

---

[➡️ Siguiente: Entrenar un Modelo de Lenguaje](04-entrenar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-19](../README.md)
