# Fine-tuning

> Ajustar sin borrar lo aprendido.

---

## El modelo con una capa nueva

```python
class Clasificador(nn.Module):
    """Modelo preentrenado, media con máscara y una capa lineal."""

    def __init__(self, clases: int, congelados: int = 6):
        super().__init__()
        self.base = AutoModel.from_pretrained(MODELO, revision=REVISION, add_pooling_layer=False)
        self.dropout = nn.Dropout(0.1)
        self.salida = nn.Linear(self.base.config.hidden_size, clases)
        self.base.embeddings.requires_grad_(False)
        for bloque in self.base.encoder.layer[:congelados]:
            bloque.requires_grad_(False)

    def forward(self, input_ids: torch.Tensor, attention_mask: torch.Tensor) -> torch.Tensor:
        estados = self.base(input_ids=input_ids, attention_mask=attention_mask).last_hidden_state
        visible = attention_mask[..., None]
        return self.salida(self.dropout((estados * visible).sum(dim=1) / visible.sum(dim=1)))
```

`add_pooling_layer=False` quita una capa que no usaremos.

## Tres cuidados

![Tasas distintas para cada parte](../0-assets/04-etapas.svg)

**1. Congelar lo de abajo.** Los embeddings y los primeros bloques ya saben lo general. Con pocos datos, ajustarlos sobreajusta.

```python
red = Clasificador(clases=4)
total = sum(p.numel() for p in red.parameters())
ajustables = sum(p.numel() for p in red.parameters() if p.requires_grad)
round(100 * ajustables / total, 1)    # 9.1
```

Se entrena el 9% de la red.

**2. Dos tasas.** El cuerpo va despacio; la capa nueva empieza al azar y necesita ir rápido:

```python
cuerpo = [p for p in red.base.parameters() if p.requires_grad]
optimizador = torch.optim.AdamW([
    {"params": cuerpo, "lr": 5e-5},
    {"params": red.salida.parameters(), "lr": 1e-2},
])
```

Con `1e-2` en todo, unas pocas iteraciones destruyen lo que costó millones de textos.

**3. Calentamiento y descenso.** Sube durante el 10% inicial y baja hasta cero, como en la semana 19.

Lo demás es tu ciclo de siempre: `train()`, pérdida, `backward()`, recorte, paso, y `eval()` para medir. Entre 3 y 10 épocas suelen bastar.

## El atajo de la biblioteca

`transformers` trae la misma idea ya armada:

```python
from transformers import AutoModelForSequenceClassification

lista = AutoModelForSequenceClassification.from_pretrained(MODELO, revision=REVISION, num_labels=4)
lista(**lote).logits.shape    # torch.Size([2, 4])
```

Avisa que `classifier` no estaba en los pesos: es la capa nueva. Esta versión resume con el primer token en vez de la media. El modelo de esta semana fue entrenado con la **media**, y por eso escribimos la nuestra. Mira en la ficha qué resumen usa cada modelo.

## Ajustar menos parámetros

Con modelos de miles de millones de parámetros ni siquiera caben los gradientes. **LoRA** congela todo y agrega matrices pequeñas que sí se entrenan. Con el modelo de esta semana no hace falta.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Agregar una capa de clasificación a un modelo preentrenado
- [ ] Decidir qué bloques congelar
- [ ] Usar dos tasas de aprendizaje
- [ ] Explicar el aviso de pesos faltantes

---

[➡️ Siguiente: Comparar, Guardar y Entregar](05-comparar-entregar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-20](../README.md)
