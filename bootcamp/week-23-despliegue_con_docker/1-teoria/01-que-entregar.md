# Qué se Entrega

> El modelo no es solo sus pesos.

---

## Del notebook al servicio

En tu notebook el modelo tiene todo a mano: los datos, la clase, la media de cada columna. Quien lo use en otro lugar solo tendrá el archivo que le entregues.

![Lo que viaja con el modelo](../0-assets/01-paquete.svg)

## El error que no avisa

El modelo de esta semana predice si un pedido se devolverá. Se entrenó con datos normalizados. ¿Qué pasa si quien lo despliega olvida normalizar?

| Datos que recibe la red | Exactitud en validación |
|---|:---:|
| Normalizados | 0.84 |
| Crudos | 0.69 |

No hay ningún error en pantalla: solo respuestas peores. Es difícil de descubrir, porque muchas siguen siendo correctas.

## La preparación va dentro del modelo

Guarda la media y la desviación como **buffers**. Se guardan junto a los pesos, pero el optimizador no los cambia:

```python
class ModeloPedidos(nn.Module):
    def __init__(self, media: torch.Tensor, desviacion: torch.Tensor):
        super().__init__()
        self.register_buffer("media", media)
        self.register_buffer("desviacion", desviacion)
        self.red = nn.Sequential(nn.Linear(4, 32), nn.ReLU(), nn.Linear(32, 1))

    def logits(self, x: torch.Tensor) -> torch.Tensor:
        return self.red((x - self.media) / self.desviacion).squeeze(1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return torch.sigmoid(self.logits(x))
```

Se entrena con `logits`, porque la pérdida los necesita. Se usa con `forward`, que recibe días y precios reales y devuelve una probabilidad.

Lo que no cabe en una operación con tensores, como el vocabulario de un texto o los nombres de las categorías, viaja en la ficha.

## La ficha

```python
punto = {
    "pesos": modelo.state_dict(),
    "ficha": {"version": "1.0.0", "columnas": NOMBRES, "exactitud_val": 0.84},
}
torch.save(punto, carpeta / "modelo.pt")
leido = torch.load(carpeta / "modelo.pt", weights_only=True)
leido["ficha"]["version"]    # '1.0.0'
```

Anota como mínimo la versión, las columnas **en orden**, las unidades y la métrica con la que se aprobó.

## No cargues archivos de desconocidos

`torch.load` puede ejecutar código escondido en el archivo si usas `weights_only=False`. Con `weights_only=True`, el valor por defecto, solo lee tensores y tipos simples. Déjalo así y descarga modelos solo de fuentes que conozcas.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Decir qué debe acompañar a los pesos
- [ ] Explicar por qué olvidar la normalización no da error
- [ ] Guardar un valor fijo como buffer
- [ ] Justificar `weights_only=True`

---

[➡️ Siguiente: ONNX: el Modelo sin PyTorch](02-onnx.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-23](../README.md)
