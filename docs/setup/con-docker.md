# 🐳 Configuración con Docker

Esta es la opción **recomendada** para el bootcamp. Docker garantiza un entorno idéntico para todos los estudiantes, con o sin GPU, sin importar el sistema operativo.

## 📋 Requisitos Previos

| Herramienta | Versión mínima | Verificar |
|-------------|---------------|-----------|
| Docker | 27.0+ | `docker --version` |
| Docker Compose | 2.31+ | `docker compose version` |
| Git | 2.40+ | `git --version` |
| NVIDIA Container Toolkit | (opcional, solo con GPU) | `docker run --rm --gpus all nvidia/cuda:13.0.0-base-ubuntu24.04 nvidia-smi` |

---

## 1. Instalar Docker

### Fedora / RHEL

```bash
sudo dnf install docker docker-compose-plugin
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
# Cierra sesión y vuelve a entrar para que el grupo tenga efecto
```

### Ubuntu / Debian

```bash
sudo apt update
sudo apt install docker.io docker-compose-v2
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
# Cierra sesión y vuelve a entrar
```

### macOS

```bash
# Opción 1: Docker Desktop (interfaz gráfica) — https://docker.com/products/docker-desktop
# Opción 2: Homebrew (solo CLI)
brew install --cask docker
```

### Windows

Descargar e instalar **Docker Desktop** desde [docker.com](https://docker.com/products/docker-desktop). Requiere **WSL2** habilitado.

---

## 2. Verificar la Instalación

```bash
docker --version
docker compose version
docker run --rm hello-world
```

---

## 3. Clonar el Repositorio

```bash
git clone https://github.com/ergrato-dev/bc-pytorch.git
cd bc-pytorch
```

---

## 4. Ejecutar una Semana

Cada semana tiene su propio `Dockerfile` + `docker-compose.yml` + `pyproject.toml`/`uv.lock`:

```
bootcamp/week-XX-tema/
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── pyproject.toml
├── uv.lock
├── 1-teoria/
├── 2-practicas/
└── 3-proyecto/
```

### Stack por etapa

| Semanas | Imagen base | GPU |
|---------|-------------|-----|
| 1–4 (Fundamentos) | `python:3.13.18-slim` | No |
| 5–22 (PyTorch, visión, secuencias y Transformers) | `python:3.13.18-slim` con PyTorch para CPU | No |
| 23–24 (Despliegue y proyecto final, previsto) | `pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime` | Opcional (recomendada) |

Ver [stack-versions.md](../stack-versions.md) para el detalle completo de versiones.

### Pasos

```bash
cd bootcamp/week-01-introduccion_python
docker compose up --build
```

Abre en tu navegador: `http://localhost:8888/lab?token=bootcamp`

---

## 5. Comandos del Día a Día

```bash
docker compose up --build     # levantar (primera vez o tras cambiar Dockerfile)
docker compose up -d          # en segundo plano
docker compose logs -f        # logs en tiempo real
docker compose down           # detener
docker compose down -v        # reset completo (elimina volúmenes)
docker compose build --no-cache && docker compose up   # rebuild forzado
```

---

## 6. Ejecutar Comandos Dentro del Contenedor

```bash
docker compose exec jupyter bash
docker compose exec jupyter uv run python -c "import torch; print(torch.__version__)"
docker compose exec jupyter uv run pytest
docker compose exec jupyter uv add nombre-paquete==1.2.3   # agregar dependencia nueva
```

---

## 7. GPU (NVIDIA)

**Requisitos previos:**

```bash
# Instalar NVIDIA Container Toolkit (Ubuntu/Debian)
sudo apt-get install -y nvidia-container-toolkit
sudo systemctl restart docker

# Verificar
docker run --rm --gpus all nvidia/cuda:13.0.0-base-ubuntu24.04 nvidia-smi
```

**Habilitar GPU en `docker-compose.yml`** de las semanas 5+ (descomentar la sección `deploy`):

```yaml
services:
  jupyter:
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: all
              capabilities: [gpu]
```

Verificar dentro del contenedor:

```bash
docker compose exec jupyter uv run python -c "import torch; print(torch.cuda.is_available())"
```

---

## ❓ Resolución de Problemas

### `permission denied` al ejecutar docker

```bash
sudo usermod -aG docker $USER
# Luego: newgrp docker (o cerrar sesión y volver a entrar)
```

### Puerto 8888 ya en uso

```bash
sudo lsof -i :8888
# O cambiar el puerto en docker-compose.yml: "127.0.0.1:8889:8888"
```

### Cambios en código no se reflejan

Verificar que el volumen esté configurado en `docker-compose.yml`; si no, `docker compose up --build`.

### GPU no detectada dentro del contenedor

```bash
# Verificar que el toolkit está instalado en el host
nvidia-smi
# Verificar que la sección deploy/gpu está descomentada en docker-compose.yml
```

---

→ Volver a [docs/README.md](../README.md)
