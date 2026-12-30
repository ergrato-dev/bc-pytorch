# Gradientes Integrados

> Repartir un puntaje entre las variables, sin que sobre ni falte.

---

## El gradiente como explicación

El gradiente del puntaje respecto a la **entrada** dice cuánto cambia el resultado si mueves un poco cada variable:

```python
x = X_val[:1].clone().requires_grad_()
gradiente, = torch.autograd.grad(red_tabla(x)[0, 1], x)
gradiente.shape    # torch.Size([1, 5])
```

Los pesos no cambian: aquí se deriva respecto a los datos.

## Donde falla

Una función que sube hasta 1 y se queda ahí:

```python
punto = torch.tensor(2.0, requires_grad=True)
g_punto, = torch.autograd.grad(punto.clamp(max=1), punto)
g_punto.item()    # 0.0
```

El gradiente dice que `x` no importa. Pero sin `x`, el resultado sería 0 y no 1. En una red pasa igual: cuando está muy segura, los gradientes se apagan.

![El gradiente en el punto es cero, pero en el camino no](../0-assets/03-camino.svg)

## Recorrer el camino

**Gradientes integrados** parte de una **referencia** (una entrada neutra) y avanza en línea recta hasta la entrada. Promedia el gradiente en el camino y lo multiplica por lo que cambió cada variable:

```python
def gradientes_integrados(red, x, clase, referencia, pasos=50):
    a = (torch.arange(pasos) + 0.5)[:, None] / pasos
    camino = (referencia + a * (x - referencia)).requires_grad_()
    gradiente, = torch.autograd.grad(red(camino)[:, clase].sum(), camino)
    return (x - referencia)[0] * gradiente.mean(dim=0)
```

## La cuenta tiene que cerrar

Los aportes suman la diferencia de puntaje entre la entrada y la referencia:

```python
referencia = torch.zeros(1, 5)
aportes = gradientes_integrados(red_tabla, X_val[:1], 1, referencia)
diferencia = (red_tabla(X_val[:1]) - red_tabla(referencia))[0, 1]
abs(aportes.sum() - diferencia).item() < 0.05    # True
```

Si no cierra, sube `pasos` o busca el error. Que cierre no garantiza que la explicación sea útil: solo que la cuenta está bien.

## La referencia es parte de la pregunta

El resultado responde "¿por qué este puntaje **y no el de la referencia**?". Si cambias la referencia, cambia la respuesta.

| Datos | Referencia habitual |
|---|---|
| Tabla estandarizada | Ceros, que son el promedio |
| Imagen | Negro, o la imagen borrosa |
| Texto | La marca de palabra oculta |

Con una referencia negra, los píxeles negros de la imagen siempre aportan cero, aunque importen. Repórtala siempre.

## Con captum

```python
from captum.attr import IntegratedGradients

con_captum = IntegratedGradients(red_tabla).attribute(X_val[:1], referencia, target=1)[0]
torch.allclose(aportes, con_captum.float(), atol=0.05)    # True
```

[Captum](https://captum.ai/) trae este y muchos otros métodos para PyTorch. Escríbelo a mano una vez para saber qué hace; después usa la biblioteca.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Calcular el gradiente respecto a la entrada
- [ ] Explicar por qué puede ser cero en algo importante
- [ ] Comprobar que los aportes suman la diferencia
- [ ] Elegir y reportar la referencia

---

[➡️ Siguiente: Grad-CAM y los Atajos](04-grad-cam.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-22](../README.md)
