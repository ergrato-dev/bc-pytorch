# Grad-CAM y los Atajos

> Ver en qué parte de la imagen se apoyó la red.

---

## La idea

La última convolución todavía sabe **dónde** está cada cosa. Grad-CAM usa sus mapas:

1. Guarda los mapas `A` de la última convolución con un hook.
2. Calcula el gradiente del puntaje de la clase respecto a `A`.
3. Promedia el gradiente de cada mapa: ese es su **peso**.
4. Suma los mapas con su peso, deja lo positivo y agranda al tamaño de la imagen.

```python
mapas = {}
gancho = red_atajo.conv.register_forward_hook(lambda capa, entrada, salida: mapas.update(a=salida))
X, y = pruebas["atajo"]
puntajes = red_atajo(X[y == 1])
gancho.remove()

gradiente, = torch.autograd.grad(puntajes[:, 1].sum(), mapas["a"])
pesos = gradiente.mean(dim=(2, 3), keepdim=True)
calor = (pesos * mapas["a"]).sum(dim=1, keepdim=True).relu()
calor.shape[1:]    # torch.Size([1, 8, 8])
```

El mapa original es de 8x8. Al agrandarlo se ve suave, pero no tiene más detalle: señala una **zona**, no un borde.

![La red con atajo mira la esquina; la corregida mira la figura](../0-assets/04-gradcam.svg)

## Del dibujo al número

Mirar cuatro mapas elegidos a mano convence de cualquier cosa. Si sospechas de una zona, mide cuánto calor cae ahí en **todas** las imágenes:

```python
cuadrados = X[y == 1]
clase = torch.ones(len(cuadrados), dtype=torch.long)
calor_en_esquina(grad_cam(red_atajo, cuadrados, clase)) > 0.4        # True
calor_en_esquina(grad_cam(red_corregida, cuadrados, clase)) < 0.1    # True
```

La esquina es el 6% de la imagen.

## Del mapa a la prueba

El mapa da una **sospecha**. La prueba es intervenir: quita la etiqueta y mide.

```python
round(exactitud(red_atajo, *pruebas["ninguna"]), 2)    # 0.48
exactitud(red_corregida, *pruebas["ninguna"]) > 0.95    # True
```

## Corregir

- **Datos**: que la señal falsa deje de servir. Aquí, la etiqueta se puso al azar en las dos clases.
- **Recorte**: tapar la zona, si siempre está en el mismo sitio.
- **Prueba nueva**: guarda un conjunto sin el atajo. Es lo que avisará la próxima vez.

Atajos reales: la marca del hospital en una radiografía, el fondo de nieve en las fotos de lobos, el logo del proveedor.

## Límites

- Solo muestra lo que suma a favor de la clase, por el `relu`.
- Necesita convoluciones. En un ViT se usan otros métodos.
- Señala **dónde**, no **qué**: la zona puede importar por el color, la forma o la textura.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Calcular Grad-CAM con un hook
- [ ] Decir por qué el mapa es borroso
- [ ] Convertir una sospecha en un número
- [ ] Comprobar un atajo quitándolo

---

[➡️ Siguiente: Comprobar una Explicación](05-comprobar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-22](../README.md)
