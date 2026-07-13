# 📦 Versiones del Stack - Bootcamp PyTorch

Este documento define las versiones oficiales de todas las tecnologías usadas en el bootcamp.

> ⚠️ **IMPORTANTE**: Siempre usar las versiones especificadas para evitar incompatibilidades. Verificadas contra PyPI/Docker Hub el 12/07/2026 — ver [dependency-security-policy.md](dependency-security-policy.md) para el procedimiento de re-verificación.

## 🐍 Lenguaje y Runtime

| Tecnología | Versión | Notas |
|------------|---------|-------|
| Python | **3.13** | Compatible con todo el stack (numpy exige ≥3.12) |
| uv | **≥0.11.23** | Gestor de paquetes oficial del bootcamp |
| Docker | **27.0+** | Container runtime |
| Docker Compose | **2.31+** | Plugin v2 |

## 🧮 Etapa 1: Fundamentos Python/NumPy (Semanas 1-6)

| Paquete | Versión | Propósito |
|---------|---------|-----------|
| `numpy` | **2.5.1** | Cómputo numérico |
| `pandas` | **3.0.3** | Análisis de datos |
| `matplotlib` | **3.11.0** | Visualización |
| `seaborn` | **0.13.2** | Visualización estadística |
| `jupyterlab` | **4.6.1** | Entorno de notebooks |
| `ipywidgets` | **8.1.8** | Widgets interactivos |
| `scikit-learn` | **1.9.0** | ML clásico |
| `pillow` | **12.3.0** | Procesamiento de imágenes |
| `tqdm` | **4.68.4** | Barras de progreso |

Imagen base: `python:3.13-slim`

## 🔥 Etapa 2-4: PyTorch (Semanas 7-24)

| Paquete | Versión | Propósito |
|---------|---------|-----------|
| `torch` | **2.13.0** | Framework de deep learning |
| `torchvision` | **0.28.0** | Utilidades de visión por computador |
| `tensorboard` | **2.21.0** | Visualización de entrenamiento |

Imagen base: `pytorch/pytorch:2.13.0-cuda13.0-cudnn9-runtime` (incluye torch/torchvision preinstalados con soporte CUDA)

> Re-verificar estas versiones al construir el `pyproject.toml`/Dockerfile real de cada semana 7+: `curl -s https://pypi.org/pypi/torch/json | jq -r .info.version` y `docker search` / Docker Hub para el tag de imagen vigente.

## 📋 pyproject.toml Base (Fundamentos)

```toml
[project]
name = "bc-pytorch-weekXX"
version = "0.1.0"
description = "Bootcamp PyTorch - Week XX"
requires-python = "==3.13.*"
dependencies = [
    "numpy==2.5.1",
    "pandas==3.0.3",
    "matplotlib==3.11.0",
    "seaborn==0.13.2",
    "jupyterlab==4.6.1",
    "ipywidgets==8.1.8",
    "scikit-learn==1.9.0",
    "pillow==12.3.0",
    "tqdm==4.68.4",
]

[tool.ruff]
target-version = "py313"
line-length = 100
```

## 🐳 Dockerfile Base (Fundamentos, semanas 1-6)

```dockerfile
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_SYSTEM_PYTHON=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl build-essential \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir uv

WORKDIR /bootcamp
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY . .
EXPOSE 8888
CMD ["uv", "run", "jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
```

## 🐳 Dockerfile Base (PyTorch, semanas 7-24)

```dockerfile
FROM pytorch/pytorch:2.13.0-cuda13.0-cudnn9-runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_SYSTEM_PYTHON=1 \
    TORCH_HOME=/bootcamp/.cache/torch

RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl build-essential graphviz \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir uv

WORKDIR /bootcamp
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY . .
RUN mkdir -p /bootcamp/data /bootcamp/checkpoints /bootcamp/.cache
EXPOSE 8888
CMD ["uv", "run", "jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
```

## 🔄 Actualización de Versiones

- **Cada 3 meses**: revisión de parches de seguridad (`uv audit`, ver [dependency-security-policy.md](dependency-security-policy.md))
- **Por release mayor**: evaluación de breaking changes antes de actualizar
- **Fecha de esta revisión**: 12/07/2026

## ✅ Verificación de Versiones

```bash
# Dentro del contenedor (docker compose exec jupyter bash)
uv run python --version
uv run python -c "import numpy; print(numpy.__version__)"
uv run python -c "import pandas; print(pandas.__version__)"
# Para semanas con PyTorch:
uv run python -c "import torch; print(torch.__version__, torch.cuda.is_available())"
```
