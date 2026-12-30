<p align="center">
  <img src="assets/bootcamp-header.svg" alt="Bootcamp PyTorch Zero to Hero" width="800">
</p>

<p align="center">
  <a href="https://github.com/ergrato-dev/bc-pytorch/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License MIT"></a>
  <a href="#"><img src="https://img.shields.io/badge/semanas-24-yellow.svg" alt="24 Semanas"></a>
  <a href="#"><img src="https://img.shields.io/badge/horas-168-orange.svg" alt="168 Horas"></a>
  <a href="#"><img src="https://img.shields.io/badge/PyTorch-2.15-EE4C2C?logo=pytorch" alt="PyTorch 2.15"></a>
  <a href="#"><img src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python" alt="Python 3.13"></a>
  <a href="#"><img src="https://img.shields.io/badge/Docker-Enabled-2496ED?logo=docker" alt="Docker"></a>
  <a href="https://github.com/ergrato-dev/bc-pytorch/issues"><img src="https://img.shields.io/badge/Issues-Welcome-brightgreen?style=flat-square" alt="Issues Welcome"></a>
</p>

<p align="center">
  <a href="README_EN.md"><img src="https://img.shields.io/badge/🇺🇸_English-0969DA?style=for-the-badge&logoColor=white" alt="English Version"></a>
</p>

---

> 🚧 **En construcción: 22 de 24 semanas publicadas.** Hoy están disponibles las semanas 01 a 22: Python, NumPy, PyTorch, visión por computador, redes recurrentes, Transformers, búsqueda de hiperparámetros e interpretabilidad. Ver el [estado por semana](bootcamp/README.md).

## 📋 Descripción

Bootcamp intensivo de **24 semanas (6 meses)** diseñado para llevar a estudiantes desde cero hasta un nivel competente en Deep Learning con PyTorch. Con una dedicación de **7 horas semanales**, aprenderás desde fundamentos de Python hasta implementación de modelos avanzados en producción.

### 🎯 Objetivos

Al finalizar el bootcamp, los estudiantes serán capaces de:

- ✅ Dominar Python moderno (3.13) y librerías científicas (NumPy, pandas, matplotlib)
- ✅ Implementar redes neuronales desde cero con PyTorch
- ✅ Diseñar y entrenar CNNs para visión computacional
- ✅ Crear modelos RNN/LSTM para procesamiento de secuencias
- ✅ Implementar atención y un Transformer desde cero, y ajustar modelos con Hugging Face
- ✅ Aplicar transfer learning usando arquitecturas pre-entrenadas
- ✅ Optimizar hiperparámetros y mejorar el rendimiento de modelos
- ✅ Desplegar modelos en producción usando Docker
- ✅ Leer e implementar papers de investigación en deep learning

### 🐳 ¿Por qué Docker?

> **Entornos reproducibles desde el día 1** - Mismo ambiente en cualquier máquina, sin conflictos de dependencias.

Todo el bootcamp se ejecuta en contenedores Docker, garantizando que cada estudiante tenga exactamente el mismo entorno de desarrollo, independientemente de su sistema operativo. Soporte completo para GPU mediante NVIDIA Container Toolkit.

### 🚀 ¿Por qué PyTorch?

> **El framework preferido en investigación y producción** - Dinámico, pythónico y con un ecosistema robusto.

PyTorch 2 ofrece la flexibilidad de desarrollo que necesitas y el rendimiento que demandan las aplicaciones reales. Su sintaxis intuitiva y debugging sencillo lo hacen ideal para aprender deep learning.

---

<!-- uso-ia:inicio -->
## 🤖 Uso de IA e integridad académica

> [!IMPORTANT]
> **Puedes usar IA, pero es obligatorio declararla y citarla.** Toda entrega incluye un archivo
> `USO-IA.md`, también si no usaste IA. Sin esa declaración, la entrega no se evalúa. Ocultar el uso de
> IA se trata como plagio.

- 📜 [Política de uso de IA](docs/uso-de-ia.md): qué se declara, cómo se cita y cómo afecta la evaluación.
- 📝 [Plantilla `USO-IA.md`](docs/plantillas/USO-IA.md): cópiala en cada entrega.

Este material se elaboró con asistencia de IA generativa. El autor del bootcamp responde por su contenido.
<!-- uso-ia:fin -->

---

## 🗓️ Estructura del Bootcamp

| Etapa | Semanas | Horas | Temas Principales |
|:-----:|:-------:|:-----:|-------------------|
| **Fundamentos Python/NumPy** | 1-4 | 28h | Python moderno, clases, NumPy, visualización |
| **PyTorch Básico** | 5-10 | 42h | Tensores, autograd, nn.Module, optimización |
| **Redes Neuronales y Visión** | 11-16 | 42h | Regularización, CNNs, transfer learning, fine-tuning |
| **Secuencias, Transformers y Producción** | 17-24 | 56h | RNN/LSTM/GRU, atención, Transformers, Hugging Face, interpretabilidad, despliegue |

**Total: 24 semanas** | **168 horas** de formación práctica intensiva

---

## 📚 Contenido por Semana

Cada semana incluye:

```
bootcamp/week-XX/
├── README.md                 # Descripción y objetivos
├── rubrica-evaluacion.md     # Criterios de evaluación
├── Dockerfile                # Imagen Docker personalizada
├── docker-compose.yml        # Configuración de servicios
├── pyproject.toml            # Dependencias Python (uv)
├── uv.lock                   # Versiones exactas bloqueadas
├── 0-assets/                 # Imágenes y diagramas
├── 1-teoria/                 # Material teórico
│   ├── *.md                  # Explicaciones conceptuales
│   └── notebooks/            # Notebooks interactivos
├── 2-practicas/              # Ejercicios guiados
│   ├── practica-01-nombre/
│   │   ├── README.md
│   │   └── starter/          # Código inicial
│   └── practica-02-nombre/
├── 3-proyecto/               # 🎯 ÚNICO ENTREGABLE
│   ├── README.md
│   └── starter/
│       └── notebook.ipynb
├── 4-recursos/               # Material complementario
│   ├── ebooks-free/          # Libros gratuitos
│   ├── videografia/          # Enlaces a videos
│   └── webgrafia/            # Artículos y tutoriales
└── 5-glosario/               # Términos y referencia
    ├── README.md             # Glosario de conceptos
    └── cheat-sheet.md        # Referencia rápida
```

### 🔑 Componentes Clave

- 📖 **Teoría**: Conceptos fundamentales con notebooks interactivos ejecutables
- 💻 **Práctica**: Ejercicios progresivos con datasets reales
- 📝 **Evaluación**: Evidencias de conocimiento, desempeño y producto
- 🐳 **Docker**: Entorno completamente containerizado con Jupyter Lab
- 🎓 **Recursos**: Papers, glosarios, cheat sheets y material complementario

---

## 🛠️ Stack Tecnológico

| Tecnología | Versión | Uso |
|------------|---------|-----|
| Python | 3.13 | Lenguaje principal |
| PyTorch | 2.15.0 | Framework de deep learning |
| NumPy | 2.5.5 | Computación científica |
| pandas | 3.1.2 | Análisis de datos |
| matplotlib | 3.11.2 | Visualización |
| Jupyter Lab | 4.7.0 | Desarrollo interactivo |
| Docker | 27+ | Containerización |
| CUDA | 13.2 | Aceleración GPU (opcional) |
| Git | 2.30+ | Control de versiones |

**Imagen base Docker**: `python:3.13.18-slim` (semanas 1-22, con PyTorch para CPU desde la 5) y `pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime` (previsto para las semanas 23-24)

---

## 🚀 Inicio Rápido

### Prerrequisitos

- **Docker** 27+ con Docker Compose
- **Git** para control de versiones
- **NVIDIA Docker** (opcional, para GPU)
- **VS Code** (recomendado) con extensiones incluidas
- **8GB RAM mínimo** (16GB recomendado)

### 1. Clonar el Repositorio

```bash
git clone https://github.com/ergrato-dev/bc-pytorch.git
cd bc-pytorch
```

### 2. Instalar Extensiones de VS Code

```bash
# Abrir en VS Code
code .

# Las extensiones recomendadas aparecerán automáticamente
# O ejecutar: Ctrl+Shift+P → "Extensions: Show Recommended Extensions"
```

### 3. Iniciar Week-01 con Docker

```bash
cd bootcamp/week-01-introduccion_python

# Construir la imagen Docker
docker compose build

# Iniciar Jupyter Lab
docker compose up
```

### 4. Acceder a Jupyter Lab

Abre tu navegador en `http://localhost:8888` con token `bootcamp`

### 5. Seguir las Instrucciones

Cada semana contiene un `README.md` con objetivos, teoría y proyecto detallado.

---

## 📊 Metodología de Aprendizaje

### Estrategias Didácticas

- 🎯 **Learning by Doing**: Cada concepto se aprende implementándolo
- 🧩 **Progresión Gradual**: De simple a complejo, sin saltos abruptos
- 🏗️ **Proyectos Reales**: Casos de uso con datasets del mundo real
- 📊 **Visualización**: Gráficos y diagramas para conceptos complejos
- 🔬 **Experimentación**: Notebooks interactivos para explorar

### Distribución del Tiempo (7h/semana)

- **Teoría**: 2 horas (notebooks interactivos)
- **Prácticas**: 2-2.5 horas (ejercicios guiados)
- **Proyecto**: 2.5-3 horas (**único entregable**)

### Evaluación

Cada semana incluye tres tipos de evidencias:

1. **Conocimiento 🧠** (30%): Comprensión de conceptos fundamentales
2. **Desempeño 💪** (40%): Código funcional, organizado y documentado
3. **Producto 📦** (30%): Proyecto semanal completado

**Criterio de aprobación**: Mínimo 70% en cada tipo de evidencia

---

## 🐳 Trabajar con Docker

### Comandos Básicos

```bash
# Construir imagen de una semana
cd bootcamp/week-XX
docker compose build

# Iniciar servicios
docker compose up

# Iniciar en background
docker compose up -d

# Ver logs
docker compose logs -f

# Acceder al contenedor
docker compose exec jupyter bash

# Detener servicios
docker compose down
```

### Usar GPU (NVIDIA)

Descomentar la sección `deploy` en `docker-compose.yml`:

```yaml
deploy:
  resources:
    reservations:
      devices:
        - driver: nvidia
          count: all
          capabilities: [gpu]
```

### Verificar GPU en PyTorch

```python
import torch
print(f"CUDA disponible: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'N/A'}")
```

---

## 🤝 Contribuir

Este repositorio **no acepta pull requests externos**: se cierran automáticamente. Las correcciones y sugerencias se reciben como issue.

1. Revisa el [Código de Conducta](CODE_OF_CONDUCT.md)
2. Abre un [issue](https://github.com/ergrato-dev/bc-pytorch/issues) con la semana, el archivo y el error o la propuesta

---

## 📞 Soporte

- 🐛 Issues: [GitHub Issues](https://github.com/ergrato-dev/bc-pytorch/issues)

---

## ⚠️ Exención de Responsabilidad

Este repositorio es un recurso **educativo** creado con fines de aprendizaje. Al utilizarlo, aceptas los siguientes términos:

- **Solo fines educativos**: El contenido, los ejemplos de código y los proyectos están diseñados exclusivamente para la enseñanza y el aprendizaje. No constituyen asesoramiento profesional, legal ni de seguridad.
- **Sin garantías**: El material se proporciona **"tal cual"**, sin garantías de ningún tipo, expresas o implícitas, incluyendo idoneidad para un propósito particular o ausencia de errores.
- **Código en producción**: Los ejemplos de código y modelos son ilustrativos. Antes de usarlos en entornos productivos, debes realizar revisiones de seguridad, rendimiento y adaptación a tu contexto específico.
- **Versiones de software**: Las versiones de librerías y herramientas mencionadas (ver [docs/stack-versions.md](docs/stack-versions.md)) pueden quedar desactualizadas. Siempre consulta la documentación oficial más reciente.
- **Limitación de responsabilidad**: Los autores y contribuidores no se responsabilizan por pérdidas de datos, daños directos o indirectos, interrupciones de servicio ni cualquier otro perjuicio derivado del uso de este material.
- **Responsabilidad del estudiante**: Cada estudiante es responsable de sus propias implementaciones, entornos de desarrollo y decisiones técnicas.

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

---

## 🏆 Agradecimientos

- [PyTorch Team](https://pytorch.org/) - Por el mejor framework de deep learning
- [Fast.ai](https://www.fast.ai/) - Por democratizar el deep learning
- [Papers with Code](https://paperswithcode.com/) - Por conectar investigación con implementación
- [Kaggle](https://www.kaggle.com/) - Por datasets y competencias educativas
- Comunidad de ML/DL - Por recursos, papers y ejemplos
- Todos los contribuidores y estudiantes

---

## 📚 Documentación Adicional

### Para Estudiantes

- [🚀 Inicio Rápido](bootcamp/week-01-introduccion_python/README.md)
- [🐳 Configuración con Docker](docs/setup/con-docker.md)
- [🐍 Configuración sin Docker](docs/setup/sin-docker.md)

### Para Contribuidores

- [🔄 Workflow de Creación de Contenido](WORKFLOW.md) - **Orden y metodología para crear semanas**
- [🤖 Instrucciones de Copilot](.github/copilot-instructions.md)
- [📖 Estructura del Bootcamp](docs/estructura-bootcamp.md)
- [🐳 Docker Images Optimizadas](docs/docker-images-optimized.md)
- [📦 Versiones del Stack](docs/stack-versions.md)
- [🔒 Política de Seguridad de Dependencias](docs/dependency-security-policy.md)
- [🤝 Guía de Contribución](CONTRIBUTING.md)

### Políticas del Proyecto

- [📜 Código de Conducta](CODE_OF_CONDUCT.md)
- [🔒 Política de Seguridad](SECURITY.md)

---

<p align="center">
  <strong>🎓 Bootcamp PyTorch Zero to Hero</strong><br>
  <em>De cero a deep learning en 24 semanas</em>
</p>

<p align="center">
  <a href="bootcamp/week-01-introduccion_python/README.md">Comenzar Semana 1</a> •
  <a href="docs">Ver Documentación</a> •
  <a href="https://github.com/ergrato-dev/bc-pytorch/issues">Reportar Issue</a> •
  <a href="CONTRIBUTING.md">Contribuir</a>
</p>

<p align="center">
  Hecho con ❤️ para la comunidad de ML/DL
</p>
