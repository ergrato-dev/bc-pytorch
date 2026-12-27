# Elegir un Modelo

> Idioma, tamaño, licencia y una versión exacta.

---

## Qué es Hugging Face

- El **Hub**: un sitio con modelos y datos publicados por empresas, universidades y personas.
- **transformers**: la biblioteca que los descarga y los convierte en módulos de PyTorch.

Cualquiera puede publicar. Que un modelo esté ahí no garantiza que sea bueno, legal de usar o seguro.

## Cinco preguntas antes de descargar

| Pregunta | Dónde mirar |
|---|---|
| ¿Entiende español? | Etiquetas de idioma y ficha del modelo |
| ¿Cabe en mi equipo? | Tamaño del archivo de pesos |
| ¿Puedo usarlo? | Licencia. Sin licencia, no hay permiso |
| ¿Quién lo publica? | Organización, fecha y artículo |
| ¿En qué formato está? | Prefiere `safetensors` |

![Preguntas para elegir un modelo](../0-assets/01-elegir.svg)

Los formatos antiguos (`.bin`, `.pt`) usan `pickle`, que puede **ejecutar código** al abrirse. `safetensors` solo guarda números.

## El de esta semana

`intfloat/multilingual-e5-small`: codificador de 12 bloques, unos 100 idiomas, licencia MIT y pesos en `safetensors`.

```python
from transformers import AutoModel, AutoTokenizer

MODELO = "intfloat/multilingual-e5-small"
REVISION = "614241f622f53c4eeff9890bdc4f31cfecc418b3"    # versión exacta

tokenizador = AutoTokenizer.from_pretrained(MODELO, revision=REVISION)
modelo = AutoModel.from_pretrained(MODELO, revision=REVISION, use_safetensors=True)
```

## Fijar la revisión

Un nombre sin revisión descarga lo último que el autor haya subido. Mañana puede ser otra cosa: tus resultados cambiarían sin que toques nada, o alguien podría reemplazar los pesos. La **revisión** es el identificador del commit y no cambia. Es la misma regla que usas con las dependencias.

## Es un nn.Module

```python
isinstance(modelo, nn.Module)                          # True
modelo.config.num_hidden_layers, modelo.config.hidden_size    # (12, 384)
sum(p.numel() for p in modelo.parameters())            # 117653760
sum(p.numel() for p in modelo.embeddings.parameters())    # 96212352
```

De 118 millones de parámetros, 96 millones son la tabla de embeddings, porque su vocabulario cubre 100 idiomas. Los 12 bloques tienen apenas 21 millones: por eso corre bien en CPU.

## Con qué fue entrenado

Los textos de internet traen sesgos y datos personales, y el modelo los aprende. La ficha suele decir de dónde salieron. Léela antes de usarlo en decisiones que afecten a personas.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Revisar idioma, tamaño, licencia y formato
- [ ] Explicar el riesgo de los formatos basados en pickle
- [ ] Fijar la revisión de un modelo
- [ ] Contar parámetros de un modelo descargado

---

[➡️ Siguiente: El Tokenizador](02-tokenizador.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-20](../README.md)
