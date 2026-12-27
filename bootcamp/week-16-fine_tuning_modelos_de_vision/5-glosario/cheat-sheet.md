# 📋 Cheat Sheet - Semana 16: Fine-tuning de Modelos de Visión

## Receta

1. Sonda lineal: línea base
2. Descongelar la última etapa, tasa 10 veces menor
3. Calentamiento, coseno y recorte
4. Comparar con 3 semillas
5. Una etapa más, solo si mejoró

## Descongelar

```python
for nombre, p in red.named_parameters():
    p.requires_grad = nombre.startswith(("fc", "layer4"))
```

## Tasas

```python
torch.optim.AdamW([
    {"params": red.fc.parameters(), "lr": 1e-3},
    {"params": red.layer4.parameters(), "lr": 1e-4},
], weight_decay=0.05)
```

## Paso de entrenamiento

```python
perdida.backward()
nn.utils.clip_grad_norm_(red.parameters(), max_norm=1.0)
optimizador.step()
programa.step()          # en cada lote
optimizador.zero_grad()
```

## BatchNorm quieta

```python
for m in red.modules():
    if isinstance(m, nn.BatchNorm2d):
        m.eval()
```

## Aumento

```python
v2.Compose([
    v2.RandomResizedCrop(224, scale=(0.6, 1.0)), v2.RandomHorizontalFlip(),
    v2.ToImage(), v2.ToDtype(torch.float32, scale=True), v2.Normalize(media, desviacion),
])
```

## Síntomas

| Síntoma | Causa probable |
|---|---|
| La pérdida sube al inicio | Tasa alta o falta calentamiento |
| Peor que la sonda | Olvido o sobreajuste |
| Muy seguro y se equivoca | Falta calibrar |

---

[⬅️ Volver a Week-16](../README.md) | [📖 Glosario](glosario.md)
