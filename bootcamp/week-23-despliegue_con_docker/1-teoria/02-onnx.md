# ONNX: el Modelo sin PyTorch

> Para predecir no hace falta la biblioteca con la que entrenaste.

---

## Entrenar y predecir son trabajos distintos

PyTorch trae todo para entrenar: gradientes, optimizadores, soporte para GPU. Un servicio que solo predice carga con ese peso sin usarlo.

**ONNX** es un formato abierto que guarda las operaciones de la red y sus pesos en un archivo. **ONNX Runtime** lo ejecuta sin PyTorch y sin la clase de Python del modelo.

![De PyTorch a ONNX Runtime](../0-assets/02-onnx.svg)

## Exportar

```python
modelo.eval()
torch.onnx.export(
    modelo, (torch.zeros(2, 4),), carpeta / "leccion.onnx",
    input_names=["pedidos"], output_names=["probabilidad"],
    dynamic_shapes={"x": {0: torch.export.Dim("lote")}},
    external_data=False, verbose=False,
)
```

- El **ejemplo** (`torch.zeros(2, 4)`) sirve para recorrer la red. Importa su forma, no sus valores.
- `dynamic_shapes` dice qué dimensión puede cambiar. La clave `"x"` es el nombre del argumento de `forward`. Sin esto, el modelo solo acepta lotes de 2.
- `external_data=False` deja todo en un solo archivo. Los modelos de más de 2 GB necesitan los pesos aparte.

Si aparecen avisos sobre `torchvision`, ignóralos: no lo usamos.

## Usarlo

```python
sesion = ort.InferenceSession(carpeta / "leccion.onnx", providers=["CPUExecutionProvider"])
sesion.get_inputs()[0].shape    # ['lote', 4]
con_onnx, = sesion.run(["probabilidad"], {"pedidos": X_val.numpy()})
con_onnx.shape    # (1000,)
```

Recibe y devuelve arreglos de NumPy. El tipo importa: espera `float32`, y NumPy crea `float64` por defecto.

## Comprobar

Exportar sin comparar es confiar a ciegas:

```python
con_torch = modelo(X_val).detach().numpy()
bool(np.abs(con_onnx - con_torch).max() < 1e-5)    # True
```

No pidas igualdad exacta: son dos programas haciendo las mismas cuentas en distinto orden. Compara con muchos ejemplos y con varios tamaños de lote.

## Cuando no se puede exportar

Exportar sigue las operaciones, no el código Python. Un `if` que depende de los **valores** falla:

```
if x.sum() > 0:    # ❌ el camino depende de los datos
    return x
return -x
```

Escríbelo con una operación que calcule ambos lados: `torch.where(x.sum() > 0, x, -x)`. Un `if` sobre la configuración del modelo, como `if self.usar_atencion`, no da problema.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar qué guarda un archivo ONNX
- [ ] Exportar con un lote de tamaño libre
- [ ] Comparar la salida con la de PyTorch
- [ ] Reconocer código que no se puede exportar

---

[➡️ Siguiente: Una API para el Modelo](03-api.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-23](../README.md)
