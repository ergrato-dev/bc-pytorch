# 📋 Cheat Sheet - Semana 20: Fine-tuning de Transformers con Hugging Face

## Cargar

```python
tokenizador = AutoTokenizer.from_pretrained(MODELO, revision=REVISION)
modelo = AutoModel.from_pretrained(MODELO, revision=REVISION, use_safetensors=True)
```

## Preparar un lote

```python
lote = tokenizador(textos, padding=True, truncation=True, max_length=64, return_tensors="pt")
estados = modelo(**lote).last_hidden_state    # [N, T, D]
```

## Un vector por texto

```python
visible = lote["attention_mask"][..., None]
vector = (estados * visible).sum(1) / visible.sum(1)
vector = F.normalize(vector, dim=1)
```

## Sonda

```python
LogisticRegression(max_iter=1000, alpha=0.1).fit(E_train, y_train)
```

## Fine-tuning

```python
modelo.embeddings.requires_grad_(False)
for bloque in modelo.encoder.layer[:6]:
    bloque.requires_grad_(False)
torch.optim.AdamW([{"params": cuerpo, "lr": 5e-5}, {"params": cabeza, "lr": 1e-2}])
```

## Guardar y cargar

```python
modelo.save_pretrained(carpeta)
tokenizador.save_pretrained(carpeta)
AutoModel.from_pretrained(carpeta, local_files_only=True)
```

## Orden recomendado

1. TF-IDF
2. Sonda
3. Fine-tuning, solo si la sonda no alcanza

---

[⬅️ Volver a Week-20](../README.md) | [📖 Glosario](glosario.md)
