# 📅 Semana 20: Fine-tuning de Transformers con Hugging Face

> Tu Transformer de la semana 19 vio dos mil frases. Esta semana usas uno que leyó millones y lo adaptas a tus textos.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Elegir** un modelo por idioma, tamaño, licencia y formato, y fijar su versión
2. **Usar** el tokenizador que corresponde a cada modelo
3. **Obtener** un vector por texto y entrenar una sonda lineal
4. **Ajustar** el modelo con tasas distintas y capas congeladas
5. **Decidir** si el fine-tuning justifica su costo frente a la sonda y a TF-IDF
6. **Guardar** el modelo y cargarlo sin conexión

---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Elegir un Modelo](1-teoria/01-elegir-modelo.md)
- [02 - El Tokenizador](1-teoria/02-tokenizador.md)
- [03 - Vectores y Sonda Lineal](1-teoria/03-vectores-sonda.md)
- [04 - Fine-tuning](1-teoria/04-fine-tuning.md)
- [05 - Comparar, Guardar y Entregar](1-teoria/05-comparar-entregar.md)
- [Notebook interactivo](1-teoria/notebooks/20_hugging_face.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Un Tokenizador Real](2-practicas/practica-01-tokenizador-real/README.md)
- [Práctica 2: Vectores y Sonda](2-practicas/practica-02-vectores-sonda/README.md)
- [Práctica 3: Ajustar el Modelo](2-practicas/practica-03-ajustar-modelo/README.md)
- [Práctica 4: Guardar y Usar](2-practicas/practica-04-guardar-usar/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Fine-tuning sobre tu Corpus](3-proyecto/README.md)
- **Único entregable obligatorio**, sobre el dominio que te asignó el instructor

---

## ⏱️ Distribución del Tiempo (7 horas)

| Actividad | Tiempo |
|---|:---:|
| 📖 Teoría | 2h |
| 💻 Prácticas | 2h |
| 🚀 Proyecto | 3h |

---

## 📋 Requisitos Previos

- [Week 19: Transformers desde Cero](../week-19-transformers_desde_cero/README.md)
- Sonda lineal ([Week 15](../week-15-transfer_learning/README.md)) y tasas por etapa ([Week 16](../week-16-fine_tuning_modelos_de_vision/README.md))
- El corpus de tu proyecto de la [Week 18](../week-18-mecanismo_de_atencion/README.md)
- Docker 27+ ([guía](../../docs/setup/con-docker.md)), o Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))

---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-20-fine_tuning_con_hugging_face
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU. La primera vez se descarga un modelo de unos **490 MB** desde Hugging Face; no necesitas cuenta. El volumen `bootcamp-huggingface` lo conserva entre reinicios.

El fine-tuning de los ejemplos tarda menos de un minuto por corrida en un equipo de 8 núcleos. Si tienes GPU, el código funciona igual moviendo el modelo y los datos.

---

## ⚠️ Errores Comunes

```python
# ❌ Tokenizador de un modelo con los pesos de otro: ids sin sentido, a veces sin error
tokenizador = AutoTokenizer.from_pretrained("otro/modelo")
# ✅ El mismo nombre y la misma revisión
tokenizador = AutoTokenizer.from_pretrained(MODELO, revision=REVISION)

# ❌ Promediar también el relleno: el vector depende del lote
vector = estados.mean(dim=1)
# ✅
vector = (estados * mascara[..., None]).sum(1) / mascara.sum(1, keepdim=True)

# ❌ La tasa de una red nueva: borra lo que el modelo sabía
torch.optim.AdamW(modelo.parameters(), lr=1e-2)
# ✅ Baja para el cuerpo y alta solo para la capa nueva
torch.optim.AdamW([{"params": cuerpo, "lr": 5e-5}, {"params": cabeza, "lr": 1e-2}])

# ❌ Ejecutar código descargado de un desconocido
AutoModel.from_pretrained("usuario/modelo", trust_remote_code=True)
# ✅ Modelos con soporte nativo, revisión fija y pesos safetensors
AutoModel.from_pretrained(MODELO, revision=REVISION, use_safetensors=True)
```

---

## ❓ Preguntas Frecuentes

### ¿Por qué no usamos la clase `Trainer`?

Es muy usada y vale la pena conocerla. Aquí el ciclo es el tuyo de la semana 10, para que veas que un modelo de Hugging Face es un `nn.Module` como cualquier otro.

### Aparece un aviso de pesos `MISSING`. ¿Está mal?

Es lo esperado si pediste una cabeza de clasificación: esa capa no venía en el modelo y empieza al azar. Significa que **todavía no sirve**: hay que entrenarla. `UNEXPECTED` es lo contrario: los pesos traían una capa que tu modelo no usa, y se ignora.

### ¿Y un aviso sobre `HF_TOKEN`?

Descargas sin cuenta, con un límite de velocidad menor. No es un error. Si algún día creas un token, trátalo como una contraseña: nunca en un notebook.

### ¿Puedo usar un modelo más grande?

Sí, si cabe en tu memoria. Primero agota los datos: 200 textos más suelen aportar más que un modelo más grande.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 19](../week-19-transformers_desde_cero/README.md) | [Bootcamp](../README.md) | [Week 21](../week-21-optimizacion_hiperparametros/README.md) |

---

_Week 20 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 27/12/2026
