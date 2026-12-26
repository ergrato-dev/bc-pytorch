# 🐳 Imágenes Docker Optimizadas - Bootcamp PyTorch

> **Estrategia**: Mínimos recursos, máxima cobertura funcional

---

## 📊 Resumen Ejecutivo

| Etapa | Imagen Recomendada | Tamaño | Uso RAM | GPU |
|:------|:-------------------|:------:|:-------:|:---:|
| **Weeks 1-4** | `python:3.13.18-slim` | ~130MB | ~200MB | ❌ |
| **Weeks 5-10** | `python:3.13.18-slim` + PyTorch para CPU | ~2.5GB (imagen final) | ~500MB | ❌ |
| **Weeks 11-16** | `pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime` | ~5GB | ~1GB | ✅ |
| **Weeks 17-24** | `pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime` | ~5GB | ~1-2GB | ✅ |

> Ver [stack-versions.md](stack-versions.md) para el detalle de versiones y [dependency-security-policy.md](dependency-security-policy.md) para la auditoría CVE de estas versiones.

---

## 🎯 Estrategia de Optimización

### Principios Clave

1. **Alpine NO recomendado para PyTorch**: Problemas de compatibilidad con NumPy y PyTorch
2. **Slim sobre Standard**: Python slim reduce ~500MB vs versión completa
3. **Runtime sobre Devel**: Imágenes runtime son ~2GB más pequeñas que devel
4. **Multi-stage builds**: Para producción (Weeks 23-24)
5. **Layer caching**: `pyproject.toml` + `uv.lock` primero, código después
6. **`uv` en vez de `pip`**: resolución de dependencias más rápida y reproducible (`uv.lock`)

---

## 📦 Imágenes Recomendadas por Etapa

### 🐍 Etapa 1: Fundamentos Python/NumPy (Weeks 1-4)

#### Opción 1: **Python Slim** (⭐ RECOMENDADA)

```dockerfile
FROM python:3.13.18-slim-bookworm

# Tamaño: ~130MB base
# RAM: ~200MB en ejecución
# GPU: No necesaria
```

**Ventajas:**
- ✅ Muy ligera (~130MB)
- ✅ Debian-based (compatible con la mayoría de paquetes)
- ✅ Suficiente para NumPy, Pandas, Matplotlib
- ✅ Rápida de descargar y construir

**Desventajas:**
- ⚠️ Requiere compiladores para algunos paquetes (build-essential)

#### Opción 2: Python Standard (Fallback)

```dockerfile
FROM python:3.13-bookworm

# Tamaño: ~1GB base
# RAM: ~250MB en ejecución
```

**Solo si:** Necesitas herramientas de desarrollo adicionales.

---

### 🔥 Etapa 2-4: PyTorch (Weeks 5-24)

#### Opción 1: **PyTorch Runtime** (⭐ RECOMENDADA)

```dockerfile
FROM pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime

# Tamaño: ~5GB
# RAM: ~500MB-2GB según uso
# GPU: CUDA 13.0 optimizado
```

**Ventajas:**
- ✅ PyTorch 2.15.0 pre-instalado
- ✅ CUDA 13.0 + cuDNN 9 optimizados
- ✅ Runtime-only (sin herramientas de compilación)
- ✅ Menor que devel (~2GB de ahorro)
- ✅ Compatible con la mayoría de GPUs modernas

**Desventajas:**
- ⚠️ Tamaño considerable (~5GB)
- ⚠️ Requiere NVIDIA Container Toolkit para GPU

#### Opción 2: PyTorch CPU-only (Para laptops sin GPU)

```dockerfile
FROM python:3.13.18-slim-bookworm

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv
WORKDIR /bootcamp
COPY pyproject.toml uv.lock ./

# pyproject.toml debe declarar el índice CPU de PyTorch y fijar torch/torchvision
# a ese índice (ver bloque [tool.uv] más abajo) — uv sync respeta esa config.
RUN uv sync --locked --no-dev

# Tamaño: ~2GB (ahorro de 3GB frente a la imagen GPU)
# RAM: ~300-800MB según uso
```

`pyproject.toml` correspondiente (declara el índice CPU y fija `torch`/`torchvision` a él — `uv` no acepta `--index` en `uv sync`, la fuente se configura en el proyecto):

```toml
[tool.uv.sources]
torch = [{ index = "pytorch-cpu" }]
torchvision = [{ index = "pytorch-cpu" }]

[[tool.uv.index]]
name = "pytorch-cpu"
url = "https://download.pytorch.org/whl/cpu"
explicit = true
```

**Ventajas:**
- ✅ Mucho más ligera sin CUDA
- ✅ Funciona en cualquier máquina
- ✅ Ideal para desarrollo y pruebas

**Desventajas:**
- ⚠️ Entrenamiento 10-50x más lento que GPU

#### Opción 3: Build desde Debian Slim + PyTorch (equivalente a Opción 2)

La Opción 2 ya construye desde `python:3.13.18-slim-bookworm` — no hace falta una variante adicional. Si se necesita más control sobre el índice de paquetes, ajustar el flag `--index` de `uv sync`/`uv add` en el Dockerfile de la Opción 2.

---

## 🏗️ Dockerfiles Optimizados

### Week 1-4: Python Fundamentos

```dockerfile
# ============================================
# STAGE: Base Image
# ============================================
FROM python:3.13.18-slim-bookworm AS base

LABEL maintainer="Bootcamp PyTorch"
LABEL description="Entorno optimizado Weeks 1-4"

# Variables de entorno
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_SYSTEM_PYTHON=1 \
    DEBIAN_FRONTEND=noninteractive

# ============================================
# STAGE: Builder (dependencias resueltas por uv)
# ============================================
FROM base AS builder

# Instalar solo lo necesario para compilar
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv

# Copiar pyproject.toml/uv.lock y sincronizar en un venv aislado
WORKDIR /build
COPY pyproject.toml uv.lock ./
ENV UV_PROJECT_ENVIRONMENT=/opt/venv
RUN uv sync --locked --no-dev

# ============================================
# STAGE: Runtime (imagen final)
# ============================================
FROM base AS runtime

# Copiar solo el venv (sin build tools)
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Instalar solo runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /bootcamp

# Jupyter config
ENV JUPYTER_ENABLE_LAB=yes
EXPOSE 8888

CMD ["jupyter", "lab", \
     "--ip=0.0.0.0", \
     "--port=8888", \
     "--no-browser", \
     "--allow-root", \
     "--NotebookApp.token=bootcamp"]
```

**Resultado:**
- 📦 Tamaño final: ~400-500MB (vs ~1.2GB sin optimizar)
- 🚀 Ahorro: ~60% del tamaño
- ⚡ Build time: ~2-4 min primera vez (uv resuelve más rápido que pip), <30s con cache

---

### Week 5-24: PyTorch Optimizado

```dockerfile
# ============================================
# IMAGEN BASE: PyTorch Runtime
# ============================================
FROM pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime

LABEL maintainer="Bootcamp PyTorch"
LABEL description="Entorno optimizado Weeks 5-24"

# Variables de entorno
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_SYSTEM_PYTHON=1 \
    DEBIAN_FRONTEND=noninteractive \
    TORCH_HOME=/bootcamp/.cache/torch \
    JUPYTER_ENABLE_LAB=yes

# Instalar dependencias mínimas del sistema
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv

WORKDIR /bootcamp

# Copiar pyproject.toml/uv.lock (torch/torchvision ya vienen en la imagen base;
# el resto de dependencias del pyproject se resuelven sobre ellos)
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev

# Crear directorios
RUN mkdir -p data checkpoints .cache

# Exponer puerto Jupyter
EXPOSE 8888

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s \
    CMD curl -f http://localhost:8888/api || exit 1

CMD ["uv", "run", "jupyter", "lab", \
     "--ip=0.0.0.0", \
     "--port=8888", \
     "--no-browser", \
     "--allow-root", \
     "--NotebookApp.token=bootcamp"]
```

**Resultado:**
- 📦 Tamaño: ~5.3GB (vs ~7GB con imagen devel)
- 🚀 Ahorro: ~24% vs devel
- ⚡ GPU-ready con CUDA

---

## 🎯 pyproject.toml Optimizado

Ver [stack-versions.md](stack-versions.md) para el template completo. Resumen por etapa (versiones exactas — ver [dependency-security-policy.md](dependency-security-policy.md) para por qué `==` y no `>=`):

### Weeks 1-4: Python Fundamentos

```toml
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
# Total instalado: ~150-200MB
```

### Weeks 5-24: PyTorch

```toml
dependencies = [
    # torch/torchvision ya están en la imagen base pytorch/pytorch:*-runtime
    "jupyterlab==4.7.0",
    "ipywidgets==8.1.9",
    "numpy==2.5.5",
    "pandas==3.1.2",
    "matplotlib==3.11.2",
    "seaborn==0.13.2",
    "tensorboard==2.22.0",
    "tqdm==4.70.2",
    "scikit-learn==1.10.0",

    # Visión (solo si es necesario)
    # "opencv-python-headless==...",  # +100MB

    # NLP (solo weeks 17-24)
    # "transformers==...",            # +500MB
]
# Total adicional: ~200-300MB (sin opcionales)
```

---

## 🔧 docker-compose.yml Optimizado

```yaml
services:
  jupyter:
    build:
      context: .
      dockerfile: Dockerfile
      # Cache de layers
      cache_from:
        - bootcamp-week-${WEEK_NUM:-01}:latest

    image: bootcamp-week-${WEEK_NUM:-01}:latest
    container_name: bootcamp-week-${WEEK_NUM:-01}

    ports:
      - "${JUPYTER_PORT:-8888}:8888"

    volumes:
      # Bind mounts específicos (no todo el directorio)
      - ./1-teoria:/bootcamp/1-teoria:ro
      - ./2-practicas:/bootcamp/2-practicas
      - ./3-proyecto:/bootcamp/3-proyecto
      - ./data:/bootcamp/data

      # Named volumes para cache
      - checkpoints:/bootcamp/checkpoints
      - cache:/bootcamp/.cache

    environment:
      - JUPYTER_TOKEN=${JUPYTER_TOKEN:-bootcamp}
      - PYTHONPATH=/bootcamp
      - WEEK_NUM=${WEEK_NUM:-01}

    # Recursos limitados (ajustar según máquina)
    deploy:
      resources:
        limits:
          cpus: '4'
          memory: 8G
        reservations:
          cpus: '2'
          memory: 2G
          # GPU solo si está disponible
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

    # Restart policy
    restart: unless-stopped

    # Health check
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8888/api"]
      interval: 30s
      timeout: 3s
      retries: 3
      start_period: 10s

    stdin_open: true
    tty: true

volumes:
  checkpoints:
    driver: local
  cache:
    driver: local

networks:
  default:
    name: bootcamp-network
```

---

## 🚀 Comandos Optimizados

### Construcción Paralela

```bash
# Build con caché y compresión
docker build \
  --build-arg BUILDKIT_INLINE_CACHE=1 \
  --compress \
  --tag bootcamp-week-01:latest \
  --file Dockerfile \
  .

# Build multi-stage con target específico
docker build \
  --target runtime \
  --tag bootcamp-week-01:latest \
  .
```

### Limpieza de Cache

```bash
# Limpiar build cache (libera ~2-5GB)
docker builder prune -a -f

# Limpiar imágenes no usadas
docker image prune -a -f

# Limpiar volúmenes huérfanos
docker volume prune -f

# Limpieza completa (¡cuidado!)
docker system prune -a --volumes -f
```

### Inspeccionar Tamaño

```bash
# Ver capas de imagen
docker history bootcamp-week-01:latest

# Ver tamaño total
docker images bootcamp-week-01

# Análisis detallado con dive
docker run --rm -it \
  -v /var/run/docker.sock:/var/run/docker.sock \
  wagoodman/dive:latest bootcamp-week-01:latest
```

---

## 📊 Comparativa de Tamaños

### Sin Optimización

```
python:3.13                          1.05GB
+ NumPy, Pandas, Jupyter            +350MB
+ Matplotlib, Seaborn               +150MB
+ Build tools (gcc, etc)            +500MB
=====================================
TOTAL Week 1-4:                      ~2GB ❌
```

### Con Optimización (Multi-stage)

```
python:3.13.18-slim                     130MB
+ NumPy, Pandas, Jupyter            +250MB
+ Matplotlib, Seaborn               +100MB
+ Runtime deps only                  +30MB
=====================================
TOTAL Week 1-4:                      ~500MB ✅
AHORRO:                              ~75%
```

### PyTorch

```
pytorch/pytorch:devel               ~7GB ❌
pytorch/pytorch:runtime             ~5GB ✅
python:slim + torch CPU             ~2GB ✅✅ (sin GPU)
```

---

## 🎯 Recomendaciones Finales

### Para Desarrollo Local (Laptop)

```dockerfile
# Weeks 1-4: Python slim multi-stage
FROM python:3.13.18-slim-bookworm
# ↳ Tamaño: ~500MB

# Weeks 5-24: PyTorch CPU-only (índice CPU declarado en pyproject.toml, ver Opción 2 arriba)
FROM python:3.13.18-slim-bookworm
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
# ↳ Tamaño: ~2GB
```

**Ventajas:**
- ✅ Funcionan en cualquier máquina
- ✅ Rápido de descargar y construir
- ✅ Bajo consumo de RAM

**Desventajas:**
- ⚠️ Entrenamiento lento (CPU-only)

### Para Servidor con GPU

```dockerfile
# Weeks 5-24: PyTorch Runtime GPU
FROM pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime
# ↳ Tamaño: ~5GB
```

**Ventajas:**
- ✅ GPU-ready out of the box
- ✅ CUDA optimizado
- ✅ Velocidad de entrenamiento máxima

**Desventajas:**
- ⚠️ Requiere GPU NVIDIA
- ⚠️ Imagen más grande

### Para Producción (Weeks 23-24)

```dockerfile
# Multi-stage ultra-optimizado
FROM pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime AS builder
# ... instalar deps con uv y entrenar modelo ...

FROM python:3.13.18-slim-bookworm AS runtime
COPY --from=builder /model /model
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
# ↳ Tamaño: ~800MB (solo inferencia, índice CPU declarado en pyproject.toml)
```

---

## 💡 Tips de Optimización

### 1. **Layer Caching**

```dockerfile
# ❌ MAL: Cambios invalidan todo el cache
COPY . /app
RUN uv sync --locked --no-dev

# ✅ BIEN: pyproject.toml/uv.lock primero (rara vez cambian)
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
COPY . /app
```

### 2. **Combinar RUN Commands**

```dockerfile
# ❌ MAL: Múltiples layers
RUN apt-get update
RUN apt-get install -y git
RUN apt-get install -y curl
RUN rm -rf /var/lib/apt/lists/*

# ✅ BIEN: Un solo layer
RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl \
    && rm -rf /var/lib/apt/lists/*
```

### 3. **Usar .dockerignore**

> ✅ **Nota**: El bootcamp ya incluye `.dockerignore` en la raíz y en cada semana con contenido.

**Ubicaciones:**
- `/.dockerignore` - Configuración exhaustiva para builds desde la raíz
- `/bootcamp/week-XX-tema/.dockerignore` - Configuración enfocada por semana

**Ejemplo de contenido (configuración de semana):**

```gitignore
# Evita copiar archivos innecesarios al build context
__pycache__/
*.pyc
.git/
.vscode/
.venv/
data/
checkpoints/
*.pth
*.pt
.ipynb_checkpoints/
solution/
```

**Beneficios:**
- ⚡ Reduce contexto de build en 50-90%
- 🚀 Acelera builds subsecuentes
- 🔒 Evita copiar archivos sensibles
- 💾 Optimiza uso de cache de Docker

Ver [estructura-bootcamp.md](estructura-bootcamp.md#-archivos-dockerignore) para detalles completos.

### 4. **BuildKit Features**

```bash
# Habilitar BuildKit para builds más rápidos
export DOCKER_BUILDKIT=1

# Build con cache externo
docker build \
  --build-arg BUILDKIT_INLINE_CACHE=1 \
  --cache-from bootcamp-base:latest \
  -t bootcamp-week-01 .
```

---

## 📦 Resumen de Recomendaciones

| Escenario | Imagen Base | Tamaño | RAM |
|:----------|:------------|:------:|:---:|
| **Dev local (Weeks 1-4)** | `python:3.13.18-slim` | ~500MB | ~200MB |
| **Dev local (Weeks 5-24, CPU)** | `python:3.13.18-slim` + torch CPU | ~2GB | ~500MB |
| **Servidor GPU (Weeks 5-24)** | `pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime` | ~5GB | ~1GB |
| **Producción (inference)** | Multi-stage slim | ~800MB | ~300MB |

---

## 🔗 Referencias

- [Python Official Images](https://hub.docker.com/_/python)
- [PyTorch Docker Images](https://hub.docker.com/r/pytorch/pytorch)
- [uv Documentation](https://docs.astral.sh/uv/)
- [Docker Multi-stage Builds](https://docs.docker.com/build/building/multi-stage/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)

---

_Última actualización: 12/07/2026 | Bootcamp PyTorch Zero to Hero_
