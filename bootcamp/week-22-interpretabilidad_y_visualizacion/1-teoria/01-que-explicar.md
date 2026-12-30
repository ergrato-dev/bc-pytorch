# Qué Pregunta Responde una Explicación

> Un modelo que acierta puede acertar por la razón equivocada.

---

## Acertar no basta

Una CNN separa círculos de cuadrados con 100% de acierto en validación. En las fotos de entrenamiento, los cuadrados llevan una etiqueta blanca en la esquina. Sin ella:

```python
round(exactitud(red_atajo, *pruebas["atajo"]), 2)      # 1.0
round(exactitud(red_atajo, *pruebas["ninguna"]), 2)    # 0.48
```

La red aprendió a buscar la etiqueta. Eso es un **atajo**: una señal que sirve en tus datos y no en el mundo. La validación no lo muestra, porque trae el mismo atajo.

![Tres preguntas distintas sobre el mismo modelo](../0-assets/01-preguntas.svg)

## Tres preguntas distintas

| Pregunta | Tipo | Herramienta de esta semana |
|---|---|---|
| ¿Qué usa el modelo en general? | Global | Importancia por permutación |
| ¿Por qué respondió esto **aquí**? | Local | Gradientes integrados, Grad-CAM, borrado |
| ¿Qué guarda por dentro? | Interna | Hooks y PCA |

Escribe la pregunta antes de elegir la herramienta. Una explicación local no describe el modelo completo, y una global no justifica un caso.

## Mirar por dentro con un hook

Un *hook* es una función que PyTorch llama cuando pasa por una capa. Sirve para guardar lo que entra o sale, sin modificar el modelo:

```python
guardado = {}
gancho = red_atajo.conv.register_forward_hook(lambda capa, entrada, salida: guardado.update(a=salida.detach()))
_ = red_atajo(pruebas["azar"][0])
gancho.remove()
guardado["a"].shape    # torch.Size([500, 32, 8, 8])
```

Retíralo siempre con `remove()`: si no, sigue guardando en cada llamada.

Con esos valores puedes dibujar los ejemplos en dos dimensiones con PCA. En el notebook, los puntos se agrupan por **etiqueta** y no por forma: el atajo se ve sin mirar una sola imagen. PCA aplasta 32 dimensiones en 2, así que úsalo para sospechar, no para concluir.

## Lo que una explicación no dice

- Habla del **modelo**, no del mundo. Si el modelo usa el código postal, no significa que el código postal cause nada.
- No arregla el modelo ni demuestra que sea justo.
- Puede estar equivocada. La lección 5 trata de eso.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Reconocer un atajo
- [ ] Distinguir una explicación global de una local
- [ ] Guardar la salida de una capa con un hook
- [ ] Decir qué no demuestra una explicación

---

[➡️ Siguiente: Importancia por Permutación](02-permutacion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-22](../README.md)
