# Controlar el Registro de Gradientes

> Cuándo registrar operaciones y cuándo no.

---

## `torch.no_grad()`

Dentro del bloque no se construye grafo. Se usa en dos momentos:

```python
# 1. Actualizar parámetros: el paso no es parte del modelo
with torch.no_grad():
    w -= tasa * w.grad

# 2. Evaluar: menos memoria y más velocidad
with torch.no_grad():
    prediccion = X_test @ w
```

Sin `no_grad`, la actualización in-place de una hoja da:

```
RuntimeError: a leaf Variable that requires grad is being used in an in-place operation.
```

Y escribir `w = w - tasa * w.grad` fuera del bloque crea un tensor nuevo que ya no es hoja: en el siguiente paso `w.grad` es `None`.

También sirve como decorador: `@torch.no_grad()` sobre una función de evaluación.

## `detach()`

Retorna un tensor con los mismos datos, fuera del grafo. Comparte memoria con el original.

```python
historial.append(perdida.item())      # número de Python
plt.plot(x, prediccion.detach())      # graficar
```

Guardar `perdida` en vez de `perdida.item()` conserva referencias al grafo y consume memoria en cada paso.

![Qué se registra](../0-assets/04-control-registro.svg)

## `inference_mode`

`torch.inference_mode()` es una versión más estricta y rápida de `no_grad`. Sus resultados no se pueden usar después para calcular gradientes. Es la opción para servir predicciones.

## Congelar parámetros

```python
w.requires_grad_(False)     # este tensor deja de recibir gradiente
```

Lo usarás en transfer learning (semana 15) para no modificar capas ya entrenadas.

## Resumen

| Quiero | Uso |
|---|---|
| Actualizar parámetros a mano | `torch.no_grad()` |
| Evaluar un modelo | `torch.no_grad()` o `inference_mode()` |
| Guardar el valor de la pérdida | `.item()` |
| Graficar un tensor del modelo | `.detach()` |
| No entrenar un parámetro | `requires_grad_(False)` |

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Actualizar un parámetro sin errores
- [ ] Guardar pérdidas sin retener el grafo
- [ ] Elegir entre `no_grad` y `detach`
- [ ] Explicar por qué `w = w - ...` rompe el ciclo

---

[➡️ Siguiente: Descenso de Gradiente](05-descenso-gradiente.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-06](../README.md)
