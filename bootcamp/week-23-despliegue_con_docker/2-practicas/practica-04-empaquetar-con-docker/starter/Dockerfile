# ============================================
# Etapa 1: instala las dependencias
# ============================================
FROM python:3.13.18-slim AS dependencias

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv
ENV UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never

WORKDIR /srv
# TODO 1: copia primero pyproject.toml y uv.lock, e instala con el lock
# COPY pyproject.toml uv.lock ./
# RUN uv sync --locked --no-dev --no-cache

# ============================================
# Etapa 2: la imagen que se publica
# ============================================
FROM python:3.13.18-slim

ENV PATH=/srv/.venv/bin:$PATH PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
ENV ORT_DISABLE_TELEMETRY=1
WORKDIR /srv

# TODO 2: trae el entorno de la etapa 1 y copia el código y el modelo
# COPY --from=dependencias /srv/.venv /srv/.venv
# COPY app.py modelo.onnx ./

# TODO 3: crea un usuario sin privilegios y úsalo
# RUN useradd --uid 10001 --no-create-home servicio
# USER servicio

EXPOSE 8000

# TODO 4: declara cómo saber si el servicio está sano
# HEALTHCHECK --interval=5s --timeout=3s --start-period=20s \
#     CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/salud', timeout=2)"]

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
