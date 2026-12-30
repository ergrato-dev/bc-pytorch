# 📋 Cheat Sheet - Semana 24: Proyecto Final Integrador

## El recorrido

| Paso | Pregunta | Archivo |
|:---:|---|---|
| 1 | ¿Qué decisión cambia? | `PLAN.md` |
| 2 | ¿La prueba es nueva de verdad? | `datos.py` |
| 3 | ¿Gana a lo simple? | `entrenar.py`, `experimentos.csv` |
| 4 | ¿Cuánto, y con qué duda? | `evaluar.py` |
| 5 | ¿Otra persona lo puede usar? | `servicio/`, `FICHA.md` |

## Partir por grupo

```python
clientes = np.random.default_rng(0).permutation(tabla["cliente"].unique())
grupos = np.split(clientes, [int(0.6 * len(clientes)), int(0.8 * len(clientes))])
train, val, test = (tabla[tabla["cliente"].isin(g)] for g in grupos)
```

## Umbral según costos

Actuar cuesta `A` y evita un daño que cuesta `B`: actúa si `p >= A / B`.

## Intervalo de una diferencia

```python
# diferencia: un valor por unidad de reparto, con los dos modelos en los mismos datos
rng = np.random.default_rng(0)
medias = rng.choice(diferencia, (2000, len(diferencia))).mean(axis=1)
np.quantile(medias, [0.025, 0.975])
```

## Antes de entregar

1. ¿El plan es anterior a los resultados?
2. ¿Cada columna existe al decidir?
3. ¿La prueba se usó una vez?
4. ¿La ficha dice cuándo no usarlo?
5. ¿Funciona en una carpeta nueva?
6. ¿Puedes explicar cada línea?
7. ¿Está `USO-IA.md`?

## Recuerda

Pequeño, terminado y explicado vale más que grande y a medias.

---

[⬅️ Volver a Week-24](../README.md) | [📖 Glosario](glosario.md)
