# DataLoader y Lotes

> Lotes, épocas y mezcla.

---

## Por qué lotes

- **Memoria**: no hace falta cargar todo.
- **Velocidad**: muchas actualizaciones por cada pasada a los datos, no una.
- **Ruido útil**: el gradiente de un lote es una estimación imperfecta, y eso puede ayudar a salir de malas zonas.

```python
datos = TensorDataset(torch.arange(10).float().unsqueeze(1), torch.arange(10))
cargador = DataLoader(datos, batch_size=4)

for x, y in cargador:
    print(x.shape, y.tolist())
# torch.Size([4, 1]) [0, 1, 2, 3]
# torch.Size([4, 1]) [4, 5, 6, 7]
# torch.Size([2, 1]) [8, 9]
```

![Una época de 10 ejemplos en lotes de 4](../0-assets/02-epoca-lotes.svg)

- **Lote** (*batch*): grupo de ejemplos que se procesa junto.
- **Paso** (*step*): una actualización del optimizador, con un lote.
- **Época**: una pasada completa por los datos.

`len(cargador)` da los lotes por época: ejemplos entre tamaño de lote, redondeado hacia arriba.

```python
len(cargador)                                            # 3
len(DataLoader(datos, batch_size=4, drop_last=True))     # 2
```

El último lote puede ser más pequeño. No escribas el tamaño de lote fijo en el código: usa `x.shape[0]`. `drop_last=True` lo descarta; sirve si un lote de un solo ejemplo da problemas, como con BatchNorm (semana 12).

## Mezclar

`shuffle=True` cambia el orden **en cada época**. Úsalo en entrenamiento. Si el archivo viene ordenado por clase y no mezclas, el modelo ve solo una clase durante muchos pasos y olvida las otras.

En validación y prueba no hace falta: no se actualizan pesos, y un orden fijo facilita comparar.

## El ciclo con lotes

```python
X = torch.randn(200, 3)
y = X.sum(dim=1, keepdim=True)
cargador = DataLoader(TensorDataset(X, y), batch_size=32, shuffle=True)
modelo = nn.Linear(3, 1)
criterio = nn.MSELoss()
optimizador = torch.optim.SGD(modelo.parameters(), lr=0.1)

for epoca in range(20):
    for x_lote, y_lote in cargador:
        perdida = criterio(modelo(x_lote), y_lote)
        optimizador.zero_grad()
        perdida.backward()
        optimizador.step()

perdida.item() < 0.001    # True
```

Son 20 épocas de 7 lotes: 140 pasos.

## Tamaño de lote

| Pequeño (8 a 32) | Grande (256 o más) |
|---|---|
| Gradiente ruidoso, muchos pasos | Gradiente estable, pocos pasos |
| Poca memoria | Aprovecha mejor la GPU |

Si cambias el tamaño de lote, revisa la tasa de aprendizaje: con lotes más grandes suele servir una mayor.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Definir lote, paso y época
- [ ] Calcular cuántos lotes hay por época
- [ ] Decidir cuándo usar `shuffle` y `drop_last`
- [ ] Escribir el ciclo con dos bucles

---

[➡️ Siguiente: De una Tabla a Tensores](03-tablas-csv.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-09](../README.md)
