# 📋 Cheat Sheet - Semana 07: nn.Module y Construcción de Modelos

## Modelo

```python
class MLP(nn.Module):
    def __init__(self, entradas: int, ocultas: int, salidas: int):
        super().__init__()
        self.capas = nn.Sequential(
            nn.Linear(entradas, ocultas),
            nn.ReLU(),
            nn.Linear(ocultas, salidas),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.capas(x)

modelo = MLP(3, 32, 1).to(device)
modelo(x)                     # no modelo.forward(x)
```

## Registrar

```python
self.w = nn.Parameter(torch.zeros(3))      # se entrena
self.register_buffer("media", media)       # se guarda, no se entrena
self.capas = nn.ModuleList([...])          # nunca una lista de Python
```

## Inspeccionar

```python
print(modelo)
sum(p.numel() for p in modelo.parameters() if p.requires_grad)
for nombre, p in modelo.named_parameters(): ...
modelo.apply(inicializar)
```

## Entrenar sin optimizador

```python
perdida = ((modelo(X) - y) ** 2).mean()
modelo.zero_grad()
perdida.backward()
with torch.no_grad():
    for p in modelo.parameters():
        p -= tasa * p.grad
```

## Evaluar, guardar y cargar

```python
modelo.eval()
with torch.no_grad():
    prediccion = modelo(X_test)

torch.save(modelo.state_dict(), "modelo.pt")
modelo.load_state_dict(torch.load("modelo.pt", weights_only=True))
```

Parámetros de `nn.Linear(e, s)`: `e * s + s`.

---

[⬅️ Volver a Week-07](../README.md) | [📖 Glosario](glosario.md)
