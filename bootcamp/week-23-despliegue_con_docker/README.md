# 📅 Semana 23: Despliegue con Docker

> Un modelo que solo vive en tu notebook no le sirve a nadie más. Esta semana lo conviertes en un servicio que cualquiera puede arrancar con un comando.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta semana podrás:

1. **Entregar** un modelo con su preparación, su versión y su ficha
2. **Exportar** una red a ONNX y demostrar que responde lo mismo
3. **Definir** el contrato de una API y rechazar lo que no cumple
4. **Construir** una imagen Docker pequeña, con versiones exactas y sin privilegios
5. **Medir** la latencia desde fuera del servicio
6. **Vigilar** las entradas y volver a una versión anterior


---

## 📚 Contenido

### Material Teórico (1-teoria/)

- [01 - Qué se Entrega](1-teoria/01-que-entregar.md)
- [02 - ONNX: el Modelo sin PyTorch](1-teoria/02-onnx.md)
- [03 - Una API para el Modelo](1-teoria/03-api.md)
- [04 - La Imagen del Servicio](1-teoria/04-docker.md)
- [05 - Medir, Versionar y Vigilar](1-teoria/05-operar.md)
- [Notebook interactivo](1-teoria/notebooks/23_despliegue.ipynb)

### Prácticas Guiadas (2-practicas/)

- [Práctica 1: Un Archivo que se Basta](2-practicas/practica-01-un-archivo-que-se-basta/README.md)
- [Práctica 2: Exportar a ONNX](2-practicas/practica-02-exportar-a-onnx/README.md)
- [Práctica 3: Una API para el Modelo](2-practicas/practica-03-una-api/README.md)
- [Práctica 4: Empaquetar con Docker](2-practicas/practica-04-empaquetar-con-docker/README.md)

### Proyecto Semanal (3-proyecto/) 🚀

- [Proyecto: Tu Modelo como Servicio](3-proyecto/README.md)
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

- [Week 22: Interpretabilidad y Visualización](../week-22-interpretabilidad_y_visualizacion/README.md)
- Módulos y `state_dict` ([Week 07](../week-07-nn_module_y_construccion_de_modelos/README.md))
- Un modelo tuyo ya entrenado, con sus datos ([Week 11](../week-11-redes_neuronales_feedforward/README.md) o posterior)
- **Docker 27+ es obligatorio** esta semana ([guía](../../docs/setup/con-docker.md)): lo usan la práctica 4 y el proyecto. El resto también funciona con Python 3.13 y `uv` ([sin Docker](../../docs/setup/sin-docker.md))


---

## 🚀 Inicio Rápido

Desde la raíz del repositorio:

```bash
cd bootcamp/week-23-despliegue_con_docker
docker compose up --build
```

Abre `http://localhost:8888`. **Token**: `bootcamp`.

Esta semana usa PyTorch para CPU. Un servicio pequeño no necesita GPU, y el de la práctica 4 ni siquiera lleva PyTorch.

Si trabajas sin Docker, corre `export ORT_DISABLE_TELEMETRY=1` antes de abrir Jupyter: ONNX Runtime envía datos de uso a Microsoft por defecto. La imagen de la semana ya lo desactiva.

---

## ⚠️ Errores Comunes

```python
# ❌ Guardar el modelo sin la preparación: quien lo use tiene que adivinarla
torch.save(red.state_dict(), "modelo.pt")
# ✅ Media y desviación como buffers, y una ficha con versión y columnas
torch.save({"pesos": modelo.state_dict(), "ficha": ficha}, "modelo.pt")

# ❌ Exportar sin dimensión libre: solo acepta el tamaño del ejemplo
torch.onnx.export(modelo, (torch.zeros(2, 4),), "modelo.onnx")
# ✅
torch.onnx.export(modelo, (torch.zeros(2, 4),), "modelo.onnx",
                  dynamic_shapes={"x": {0: torch.export.Dim("lote")}})

# ❌ NumPy crea float64 y el modelo espera float32
np.array([[14, 40, 50.0, 1]])
# ✅
np.array([[14, 40, 50.0, 1]], dtype=np.float32)
```

```dockerfile
# ❌ Un cambio en el código obliga a reinstalar todo
COPY . .
RUN uv sync --locked
# ✅ Primero las dependencias, al final el código
COPY pyproject.toml uv.lock ./
RUN uv sync --locked
COPY app.py modelo.onnx ./
```


---

## ❓ Preguntas Frecuentes

### El contenedor arranca, pero el navegador no conecta. ¿Por qué?

Revisa que `uvicorn` use `--host 0.0.0.0` y que el puerto esté publicado en `compose.yml`. Después mira `docker compose logs api`.

### ¿Siempre debo usar ONNX?

No. Si tu modelo no se puede exportar, un servicio con PyTorch también es válido: la imagen pesa más. Mide y decide.

### ¿Puedo publicar esta API en internet?

Todavía no. Le faltan autenticación, HTTPS y un límite de peticiones. Aquí solo escucha en tu equipo.

### ¿Subo `modelo.onnx` al repositorio?

Git lo ignora a propósito. Sube el programa que lo crea. En un equipo, los modelos se guardan en un registro o como parte de la imagen publicada.

---

## 📊 Evaluación

🧠 Conocimiento 30% · 💪 Desempeño 40% · 📦 Producto 30%. Mínimo 70% en cada una. Ver [rubrica-evaluacion.md](rubrica-evaluacion.md).

Referencia rápida: [glosario](5-glosario/glosario.md) · [cheat sheet](5-glosario/cheat-sheet.md) · [recursos](4-recursos/README.md)

---

## 🔗 Navegación

| ⬅️ Anterior | 🏠 Índice | ➡️ Siguiente |
|:---|:---:|---:|
| [Week 22](../week-22-interpretabilidad_y_visualizacion/README.md) | [Bootcamp](../README.md) | [Week 24](../week-24-proyecto_final_integrador/README.md) |

---

_Week 23 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 30/12/2026
