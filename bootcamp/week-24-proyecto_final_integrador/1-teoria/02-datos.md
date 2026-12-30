# Datos sin Fugas

> Un resultado demasiado bueno suele ser un error tuyo.

---

## Qué es una fuga

El modelo recibe, al entrenar o al evaluar, información que **no tendrá** cuando se use. La validación sale muy bien y el servicio falla.

## La columna que llega tarde

La tabla tiene la columna `llamadas`: cuántas veces se quejó el cliente por ese pedido.

```python
round(costo_base, 2)    # 1.44
round(costo_fuga, 2)    # 1.08
```

Parece una gran mejora. Pero el cliente se queja **después** de recibir el pedido, y la decisión se toma antes de enviarlo. Ese día la columna vale cero para todos.

Haz esta pregunta con cada columna: **¿existe este valor en el momento de decidir?**

## Filas que son parientes

Cada cliente tiene diez pedidos. Si repartes pedidos al azar, casi todos los clientes de validación ya estuvieron en entrenamiento. Se sortean clientes completos:

![Se reparten clientes, no pedidos](../0-assets/02-particion.svg)

```python
train, val, test = partir_por_cliente(pedidos)
len(set(train["cliente"]) & set(test["cliente"]))    # 0
```

¿Cuánto cambia el resultado? Depende de los datos: a veces poco, a veces todo. No hace falta adivinarlo: partir bien cuesta una línea.

| Tus datos | Reparte por |
|---|---|
| Varias filas de una persona | persona |
| Varias fotos de un objeto | objeto |
| Fechas, y vas a predecir el futuro | tiempo: lo último es la prueba |
| Filas independientes | fila |

## La preparación también puede filtrar

La media, la mediana y los vocabularios se calculan **solo con entrenamiento**. Los duplicados se quitan **antes** de partir.

## Que lo revise el programa

Un `assert` se ejecuta siempre. Una revisión a mano, el primer día.

```python
assert not set(train["cliente"]) & set(test["cliente"])
```

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Encontrar una columna que llega tarde
- [ ] Decir por qué unidad se reparten tus datos
- [ ] Calcular la preparación solo con entrenamiento
- [ ] Escribir un control que falle si hay fuga

---

[➡️ Siguiente: Línea Base y Experimentos](03-experimentos.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-24](../README.md)
