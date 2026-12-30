# Importancia por Permutación

> Si barajas una columna y no pasa nada, el modelo no la usaba.

---

## La idea

1. Mide la métrica en validación.
2. Baraja **una** columna: conserva sus valores, pero ya no corresponden a cada fila.
3. Mide otra vez. La caída es la importancia.

```python
g = torch.Generator().manual_seed(0)
Z = X_val.clone()
Z[:, 0] = X_val[torch.randperm(len(X_val), generator=g), 0]
caida = exactitud(red_tabla, X_val, y_val) - exactitud(red_tabla, Z, y_val)
round(caida, 2)    # 0.19
```

No hay que reentrenar, y sirve para cualquier modelo: solo necesita predecir.

![Importancia de cinco columnas](../0-assets/02-permutar.svg)

## Repetir

Un barajado tiene ruido, igual que una semilla (semana 21). La función `importancia` del notebook repite 10 veces y da media y desviación:

```python
media, desviacion = importancia(red_tabla, X_val, y_val, [4])    # la columna 'ruido'
abs(media) < 0.02    # True
```

Un truco útil: agrega a tus datos una columna de números al azar. Lo que quede a su altura no se distingue de no importar.

## La trampa de las columnas gemelas

Agrega una columna casi igual a `dias_envio` y vuelve a entrenar:

```python
sola = importancia(red_gem, V_gem, y_val, [0])[0]
gemela = importancia(red_gem, V_gem, y_val, [5])[0]
juntas = importancia(red_gem, V_gem, y_val, [0, 5])[0]
round(sola, 2), round(gemela, 2), round(juntas, 2)    # (0.13, 0.02, 0.2)
```

Si barajas una, el modelo se apoya en la otra. Leer solo el segundo valor llevaría a decir "la gemela no importa".

**Qué hacer**: revisa las correlaciones antes, y baraja **en grupo** las columnas que dicen lo mismo.

## Otras dos precauciones

- **Mide en validación**, no en entrenamiento. En entrenamiento verías también lo que memorizó.
- Barajar crea filas imposibles, como un pedido de 2 kg con 40 cajas. Cuanto más ligadas estén las columnas, menos confiable es la medida.

> La importancia es del modelo. Un modelo malo puede no usar una columna muy útil.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Calcular la importancia de una columna
- [ ] Repetir y reportar la desviación
- [ ] Detectar columnas gemelas y barajarlas juntas
- [ ] Explicar por qué se mide en validación

---

[➡️ Siguiente: Gradientes Integrados](03-gradientes-integrados.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-22](../README.md)
