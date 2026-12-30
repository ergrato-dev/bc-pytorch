# 📋 Cheat Sheet - Semana 22: Interpretabilidad y Visualización

## ¿Qué método?

| Pregunta | Datos | Método |
|---|---|---|
| ¿Qué usa en general? | Tabla | Permutación |
| ¿Por qué este caso? | Tabla, vectores | Gradientes integrados |
| ¿Dónde miró? | Imagen y CNN | Grad-CAM |
| ¿Qué palabra pesó? | Texto | Ocultar y medir |
| ¿Qué guarda? | Cualquiera | Hook y PCA |

## Hook

```python
guardado = {}
gancho = red.conv.register_forward_hook(lambda capa, entrada, salida: guardado.update(a=salida))
red(x)
gancho.remove()
```

## Permutación

```python
Z = X_val.clone()
Z[:, j] = X_val[torch.randperm(len(X_val)), j]
caida = exactitud(red, X_val, y_val) - exactitud(red, Z, y_val)
```

## Con captum

```python
from captum.attr import IntegratedGradients, LayerGradCam

IntegratedGradients(red).attribute(x, referencia, target=clase)
LayerGradCam(red, red.conv).attribute(imagenes, target=clase, relu_attributions=True)
```

## Comprobar

1. ¿La suma cierra? (gradientes integrados)
2. ¿Baja más rápido que el azar?
3. ¿Cambia con una red sin entrenar?
4. ¿Encuentra un atajo plantado?
5. ¿Se confirma al quitar lo señalado?

## Recuerda

Una explicación habla del modelo, no del mundo.

---

[⬅️ Volver a Week-22](../README.md) | [📖 Glosario](glosario.md)
