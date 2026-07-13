# Dockerfile — Week 02: Estructuras de Datos y Control de Flujo
# Etapa Fundamentos (Semanas 1-6): sin PyTorch, solo Python/NumPy/pandas
FROM python:3.13-slim

LABEL maintainer="Bootcamp PyTorch"
LABEL description="Entorno para Week 02 - Estructuras de Datos y Control de Flujo"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_SYSTEM_PYTHON=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir uv

WORKDIR /bootcamp

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY . .

EXPOSE 8888

CMD ["uv", "run", "jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]
