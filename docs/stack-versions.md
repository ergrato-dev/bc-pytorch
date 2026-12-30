# 📦 Versiones del Stack - Bootcamp PyTorch

Este documento define las versiones oficiales de todas las tecnologías usadas en el bootcamp.

> ⚠️ **IMPORTANTE**: Siempre usar las versiones especificadas para evitar incompatibilidades. Verificadas contra PyPI/Docker Hub el 26/12/2026 — ver [dependency-security-policy.md](dependency-security-policy.md) para el procedimiento de re-verificación.

## 🐍 Lenguaje y Runtime

| Tecnología | Versión | Notas |
|------------|---------|-------|
| Python | **3.13** | Compatible con todo el stack (numpy exige ≥3.12) |
| uv | **≥0.11.23** | Gestor de paquetes oficial del bootcamp |
| Docker | **27.0+** | Container runtime |
| Docker Compose | **2.31+** | Plugin v2 |

## 🧮 Etapa 1: Fundamentos Python/NumPy (Semanas 1-4)

| Paquete | Versión | Propósito |
|---------|---------|-----------|
| `numpy` | **2.5.5** | Cómputo numérico |
| `pandas` | **3.1.2** | Análisis de datos |
| `matplotlib` | **3.11.2** | Visualización |
| `seaborn` | **0.13.2** | Visualización estadística |
| `jupyterlab` | **4.7.0** | Entorno de notebooks |
| `ipywidgets` | **8.1.9** | Widgets interactivos |
| `scikit-learn` | **1.10.0** | ML clásico |
| `pillow` | **13.0.0** | Procesamiento de imágenes |
| `tqdm` | **4.70.2** | Barras de progreso |

Imagen base: `python:3.13.18-slim`

## 🔥 Etapa 2-4: PyTorch (Semanas 5-24)

| Paquete | Versión | Propósito |
|---------|---------|-----------|
| `torch` | **2.15.0** | Framework de deep learning |
| `torchvision` | **0.29.2** | Utilidades de visión por computador |
| `tensorboard` | **2.22.0** | Visualización de entrenamiento |

Imagen base:

- **Semanas 5-23**: `python:3.13.18-slim`, con `torch` para CPU desde `https://download.pytorch.org/whl/cpu`. Estas semanas no necesitan GPU, y `uv sync` crea su propio entorno: la imagen de PyTorch descargaría CUDA sin usarlo.
- **Semanas 13-16**: agregan `torchvision`, también para CPU.
- **Semana 23**: el entorno agrega `onnx` 1.24.0, `onnxscript` 0.7.2, `onnxruntime` 1.32.0, `fastapi` 0.168.4, `uvicorn` 0.58.0 y `httpx` 0.29.0. La imagen del servicio no lleva PyTorch.
- **Semana 24** (previsto): `pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime`. Falta comprobar en un equipo con GPU NVIDIA que el entorno de `uv` la use.

> Re-verificar estas versiones al construir el `pyproject.toml`/Dockerfile real de cada semana 5+: `curl -s https://pypi.org/pypi/torch/json | jq -r .info.version` y `docker search` / Docker Hub para el tag de imagen vigente.

## 📋 pyproject.toml Base (Fundamentos)

```toml
[project]
name = "bc-pytorch-weekXX"
version = "0.1.0"
description = "Bootcamp PyTorch - Week XX"
requires-python = "==3.13.*"
dependencies = [
    "numpy==2.5.5",
    "pandas==3.1.2",
    "matplotlib==3.11.2",
    "seaborn==0.13.2",
    "jupyterlab==4.7.0",
    "ipywidgets==8.1.9",
    "scikit-learn==1.10.0",
    "pillow==13.0.0",
    "tqdm==4.70.2",
]

[tool.ruff]
target-version = "py313"
line-length = 100

[tool.uv]
exclude-newer = "7 days"
```

En las semanas 5-22 se agrega `"torch==2.15.0"` a `dependencies` y su índice:

```toml
[[tool.uv.index]]
name = "pytorch-cpu"
url = "https://download.pytorch.org/whl/cpu"
explicit = true

[tool.uv.sources]
torch = { index = "pytorch-cpu" }
```

Las semanas 13-16 agregan además `"torchvision==0.29.2"` y `torchvision = { index = "pytorch-cpu" }`.

## 🐳 Dockerfile Base (semanas 1-22)

```dockerfile
FROM python:3.13.18-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_SYSTEM_PYTHON=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv

WORKDIR /bootcamp
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev

COPY . .
EXPOSE 8888
CMD ["uv", "run", "jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
```

## 🐳 Dockerfile Base (PyTorch con GPU, previsto para la semana 24)

```dockerfile
FROM pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_SYSTEM_PYTHON=1 \
    TORCH_HOME=/bootcamp/.cache/torch

RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl build-essential graphviz \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv

WORKDIR /bootcamp
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev

COPY . .
RUN mkdir -p /bootcamp/data /bootcamp/checkpoints /bootcamp/.cache
EXPOSE 8888
CMD ["uv", "run", "jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
```

## 🔄 Actualización de Versiones

- **Cada 3 meses**: revisión de parches de seguridad (`uv audit`, ver [dependency-security-policy.md](dependency-security-policy.md))
- **Por release mayor**: evaluación de breaking changes antes de actualizar
- **Fecha de esta revisión**: 26/12/2026

## ✅ Verificación de Versiones

```bash
# Dentro del contenedor (docker compose exec jupyter bash)
uv run python --version
uv run python -c "import numpy; print(numpy.__version__)"
uv run python -c "import pandas; print(pandas.__version__)"
# Para semanas con PyTorch:
uv run python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```
