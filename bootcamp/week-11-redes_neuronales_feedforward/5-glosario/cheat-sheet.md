# 📋 Cheat Sheet - Semana 11: Redes Neuronales Feedforward

## MLP configurable

```python
def crear_mlp(entradas: int, ocultas: list[int], salidas: int) -> nn.Sequential:
    capas = []
    for ancho in ocultas:
        capas += [nn.Linear(entradas, ancho), nn.ReLU()]
        entradas = ancho
    return nn.Sequential(*capas, nn.Linear(entradas, salidas))
```

## Salida por tarea

| Tarea | Salidas | Pérdida |
|---|:---:|---|
| Cantidad | 1 | `MSELoss`, `HuberLoss` |
| Una de C clases | C | `CrossEntropyLoss` |
| Sí o no | 1 | `BCEWithLogitsLoss` |

Nunca una activación al final.

## Imágenes

```python
nn.Flatten()                 # (n, c, h, w) a (n, c*h*w)
```

## Embeddings

```python
self.embeddings = nn.ModuleList(nn.Embedding(c, dim, padding_idx=0) for c in cantidades)
vectores = [e(x_cat[:, j]) for j, e in enumerate(self.embeddings)]
x = torch.cat([x_num, *vectores], dim=1)
```

## Red profunda

```python
nn.init.kaiming_normal_(capa.weight, nonlinearity="relu")
return x + self.f(x)         # residual: misma forma de entrada y salida
```

## Dispositivo

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
modelo.to(device)            # una vez, antes de crear el optimizador
x, y = x.to(device), y.to(device)    # en cada lote
```

## Errores más seguros

```python
seguridad, predicha = torch.softmax(logits, dim=1).max(dim=1)
equivocados = (predicha != real).nonzero().squeeze(1)
peores = equivocados[seguridad[equivocados].argsort(descending=True)]
```

---

[⬅️ Volver a Week-11](../README.md) | [📖 Glosario](glosario.md)
