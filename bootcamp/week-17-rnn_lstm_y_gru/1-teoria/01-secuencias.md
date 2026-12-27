# Secuencias y Ventanas

> Convertir una serie en ejemplos sin mirar el futuro.

---

## Cuando el orden importa

Hasta ahora cada ejemplo era independiente: una fila, una imagen. En una **secuencia** el significado depende del orden: ventas por día, palabras de una frase, lecturas de un sensor.

Un lote de secuencias tiene forma `[N, T, C]`:

| Letra | Significado | Ejemplo |
|---|---|---|
| N | Secuencias en el lote | 32 |
| T | Pasos de tiempo | 28 días |
| C | Valores por paso | ventas y promoción: 2 |

## Tipos de tareas

| Entrada | Salida | Ejemplo |
|---|---|---|
| Secuencia | Un valor | Pronosticar mañana; clasificar una opinión |
| Secuencia | Un valor por paso | Etiquetar cada palabra |
| Secuencia | Otra secuencia | Traducir; pronosticar 7 días |

## Ventanas

Una serie larga se convierte en muchos ejemplos cortos: los últimos `T` valores como entrada y el siguiente como objetivo.

![Cada ventana predice el valor que sigue](../0-assets/01-ventanas.svg)

```python
def ventanas(serie: torch.Tensor, pasos: int) -> tuple[torch.Tensor, torch.Tensor]:
    """serie: [T, C]. Objetivo: la primera columna del paso siguiente."""
    x = torch.stack([serie[i : i + pasos] for i in range(len(serie) - pasos)])
    return x, serie[pasos:, 0]

serie = torch.arange(6.0).unsqueeze(1)
x, y = ventanas(serie, pasos=3)
x.squeeze(2)
# tensor([[0., 1., 2.],
#         [1., 2., 3.],
#         [2., 3., 4.]])
y    # tensor([3., 4., 5.])
```

La entrada solo puede tener lo que **ya se sabe** al momento de predecir. Una promoción planeada para mañana se conoce hoy; las visitas de mañana, no.

## Dividir por fecha

Si mezclas las ventanas al azar, el modelo entrena con días posteriores a los que evalúas. Divide en orden: pasado para entrenar, lo siguiente para validar, lo último para probar.

```python
n = 1000
objetivo = torch.arange(28, n)    # día que predice cada ventana
train = objetivo < 700
val = (objetivo >= 700) & (objetivo < 850)
test = objetivo >= 850
train.sum().item(), val.sum().item(), test.sum().item()    # (672, 150, 150)
```

La media y la desviación para escalar también salen solo del tramo de entrenamiento.

Dentro de entrenamiento **sí** puedes mezclar el orden de las ventanas: cada una ya lleva su historia.

## Líneas base

Antes de entrenar, calcula dos pronósticos sin modelo:

- **Ingenuo**: mañana será igual que hoy.
- **Estacional**: mañana será igual que hace 7 días.

Muchos modelos publicados no los superan. Mide el error medio absoluto (**MAE**), que está en la unidad original: "nos equivocamos en 4 ventas al día".

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Leer la forma `[N, T, C]`
- [ ] Crear ventanas y objetivos
- [ ] Dividir una serie por fecha
- [ ] Calcular dos líneas base

---

[➡️ Siguiente: La Celda Recurrente](02-rnn.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-17](../README.md)
