# 🐍 Configuración sin Docker

Esta opción es para estudiantes que **no pueden usar Docker** en su máquina.

> ⚠️ **Advertencia**: La opción recomendada sigue siendo Docker, especialmente para las semanas con PyTorch/GPU (5-24). Esta guía es la más simple para las semanas 1-4 (fundamentos, sin GPU).

---

## 📋 Requisitos Previos

| Herramienta | Versión | Propósito |
|-------------|---------|-----------|
| Python | **3.13** | Runtime |
| uv | **≥0.11.23** | Gestor de paquetes y entornos virtuales |
| Git | 2.40+ | Control de versiones |

---

## 1. Instalar Python 3.13

### Opción A: pyenv (Recomendado)

**Fedora / RHEL:**
```bash
sudo dnf install gcc zlib-devel bzip2 bzip2-devel readline readline-devel \
    sqlite sqlite-devel openssl-devel tk-devel libffi-devel xz-devel
curl https://pyenv.run | bash
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo '[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init -)"' >> ~/.zshrc
source ~/.zshrc
```

**Ubuntu / Debian:**
```bash
sudo apt update
sudo apt install build-essential libssl-dev zlib1g-dev libbz2-dev \
    libreadline-dev libsqlite3-dev curl libncursesw5-dev xz-utils \
    tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev
curl https://pyenv.run | bash
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.bashrc
echo '[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bashrc
echo 'eval "$(pyenv init -)"' >> ~/.bashrc
source ~/.bashrc
```

**macOS:**
```bash
brew install pyenv
echo 'export PYENV_ROOT="$HOME/.pyenv"' >> ~/.zshrc
echo '[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.zshrc
echo 'eval "$(pyenv init -)"' >> ~/.zshrc
source ~/.zshrc
```

Instalar Python 3.13:

```bash
pyenv install 3.13
pyenv global 3.13
python --version
```

### Opción B: Instalador oficial

Descargar Python 3.13 desde [python.org/downloads](https://www.python.org/downloads/). Puede haber conflictos si ya tienes otra versión — se recomienda `pyenv`.

---

## 2. Instalar uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env
uv --version
```

---

## 3. Clonar el Repositorio

```bash
git clone https://github.com/ergrato-dev/bc-pytorch.git
cd bc-pytorch
```

---

## 4. Configurar una Semana

```bash
cd bootcamp/week-01-introduccion_python

# Instala dependencias y crea el entorno virtual automáticamente
uv sync

# Levantar Jupyter Lab
uv run jupyter lab
```

Abre en tu navegador: `http://localhost:8888`

---

## 5. Comandos del Día a Día

```bash
uv run jupyter lab              # iniciar Jupyter Lab
uv run pytest                   # ejecutar tests (si la semana los tiene)
uv run python script.py         # ejecutar un script específico
uv add nombre-paquete==1.2.3    # agregar dependencia nueva
uv add --dev pytest==8.4.0      # agregar dependencia de desarrollo
uv audit                        # auditar CVEs contra OSV
```

---

## 6. Limitaciones sin Docker

| Semanas | Requiere Docker | Razón |
|---------|-----------------|-------|
| 1–4 | No | Solo Python/NumPy/pandas, sin GPU |
| 5–22 | No | PyTorch para CPU: `uv sync` lo instala desde el índice oficial |
| 23 | **Sí**, para la práctica 4 y el proyecto | La semana construye y prueba una imagen. El resto funciona con `uv sync` |
| 24 (previsto) | **Recomendado** | PyTorch con GPU necesita CUDA + NVIDIA Container Toolkit, mucho más simple vía Docker que instalando drivers/CUDA toolkit localmente |

El `pyproject.toml` de las semanas 5 a 23 ya declara la variante de PyTorch para CPU. Basta con `uv sync --locked`.

---

## ❓ Resolución de Problemas

### `python: command not found`

```bash
pyenv versions
which python3
```

### `uv: command not found`

```bash
export PATH="$HOME/.local/bin:$PATH"
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

### Error al instalar dependencias con `uv sync`

```bash
python --version   # Debe ser 3.13
uv sync --reinstall
uv sync --verbose
```

### Puerto 8888 ya en uso

```bash
sudo lsof -i :8888
uv run jupyter lab --port 8889
```

---

→ Volver a [docs/README.md](../README.md)
