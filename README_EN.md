<p align="center">
  <img src="assets/bootcamp-header.svg" alt="Bootcamp PyTorch Zero to Hero" width="800">
</p>

<p align="center">
  <a href="https://github.com/ergrato-dev/bc-pytorch/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License MIT"></a>
  <a href="#"><img src="https://img.shields.io/badge/weeks-24-yellow.svg" alt="24 Weeks"></a>
  <a href="#"><img src="https://img.shields.io/badge/hours-168-orange.svg" alt="168 Hours"></a>
  <a href="#"><img src="https://img.shields.io/badge/PyTorch-2.15-EE4C2C?logo=pytorch" alt="PyTorch 2.15"></a>
  <a href="#"><img src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python" alt="Python 3.13"></a>
  <a href="#"><img src="https://img.shields.io/badge/Docker-Enabled-2496ED?logo=docker" alt="Docker"></a>
  <a href="https://github.com/ergrato-dev/bc-pytorch/issues"><img src="https://img.shields.io/badge/Issues-Welcome-brightgreen?style=flat-square" alt="Issues Welcome"></a>
</p>

<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/🇪🇸_Español-DC143C?style=for-the-badge&logoColor=white" alt="Versión en Español"></a>
</p>

---

> 🚧 **Under construction: 22 of 24 weeks published.** Weeks 01 to 22 are available today: Python, NumPy, PyTorch, computer vision, recurrent networks, Transformers, hyperparameter search and interpretability. See the [status by week](bootcamp/README.md).

## 📋 Description

Intensive **24-week (6-month)** bootcamp designed to take students from zero to a competent level in Deep Learning with PyTorch. With a weekly commitment of **7 hours**, you'll learn from Python fundamentals to deploying advanced models in production.

### 🎯 Objectives

Upon completion of the bootcamp, students will be able to:

- ✅ Master modern Python (3.13) and scientific libraries (NumPy, pandas, matplotlib)
- ✅ Implement neural networks from scratch with PyTorch
- ✅ Design and train CNNs for computer vision
- ✅ Create RNN/LSTM models for sequence processing
- ✅ Implement attention and a Transformer from scratch, and fine-tune models with Hugging Face
- ✅ Apply transfer learning using pre-trained architectures
- ✅ Optimize hyperparameters and improve model performance
- ✅ Deploy models to production using Docker
- ✅ Read and implement research papers in deep learning

### 🐳 Why Docker?

> **Reproducible environments from day 1** - Same environment on any machine, no dependency conflicts.

The entire bootcamp runs in Docker containers, ensuring that every student has exactly the same development environment, regardless of their operating system. Full GPU support via NVIDIA Container Toolkit.

### 🚀 Why PyTorch?

> **The preferred framework in research and production** - Dynamic, pythonic, and with a robust ecosystem.

PyTorch 2 offers the development flexibility you need and the performance that real applications demand. Its intuitive syntax and easy debugging make it ideal for learning deep learning.

---

<!-- uso-ia:inicio -->
## 🤖 AI Use and Academic Integrity

> [!IMPORTANT]
> **You may use AI, but you must disclose and cite it.** Every submission includes a `USO-IA.md` file,
> even if you did not use AI. Submissions without it are not graded. Concealing AI use is treated as
> plagiarism.

- 📜 [AI use policy](docs/uso-de-ia.md) (in Spanish): what to disclose, how to cite it and how it affects grading.
- 📝 [`USO-IA.md` template](docs/plantillas/USO-IA.md) (in Spanish): copy it into every submission.

This material was developed with the assistance of generative AI. The bootcamp author is responsible for its content.
<!-- uso-ia:fin -->

---

## 🗓️ Bootcamp Structure

| Stage | Weeks | Hours | Main Topics |
|:-----:|:-----:|:-----:|-------------|
| **Python/NumPy Fundamentals** | 1-4 | 28h | Modern Python, classes, NumPy, visualization |
| **PyTorch Basics** | 5-10 | 42h | Tensors, autograd, nn.Module, optimization |
| **Neural Networks & Vision** | 11-16 | 42h | Regularization, CNNs, transfer learning, fine-tuning |
| **Sequences, Transformers & Production** | 17-24 | 56h | RNN/LSTM/GRU, attention, Transformers, Hugging Face, interpretability, deployment |

**Total: 24 weeks** | **168 hours** of intensive practical training

---

## 📚 Weekly Content

Each week includes:

```
bootcamp/week-XX/
├── README.md                 # Description and objectives
├── rubrica-evaluacion.md     # Evaluation criteria
├── Dockerfile                # Custom Docker image
├── docker-compose.yml        # Service configuration
├── pyproject.toml            # Python dependencies (uv)
├── uv.lock                   # Exact locked versions
├── 0-assets/                 # Images and diagrams
├── 1-teoria/                 # Theoretical material
│   ├── *.md                  # Conceptual explanations
│   └── notebooks/            # Interactive notebooks
├── 2-practicas/              # Guided exercises
│   ├── practica-01-name/
│   │   ├── README.md
│   │   └── starter/          # Initial code
│   └── practica-02-name/
├── 3-proyecto/               # 🎯 ONLY DELIVERABLE
│   ├── README.md
│   └── starter/
│       └── notebook.ipynb
├── 4-recursos/               # Complementary material
│   ├── ebooks-free/          # Free books
│   ├── videografia/          # Video links
│   └── webgrafia/            # Articles and tutorials
└── 5-glosario/               # Terms and reference
    ├── README.md             # Concept glossary
    └── cheat-sheet.md        # Quick reference
```

### 🔑 Key Components

- 📖 **Theory**: Fundamental concepts with executable interactive notebooks
- 💻 **Practice**: Progressive exercises with real datasets
- 📝 **Assessment**: Evidence of knowledge, performance, and product
- 🐳 **Docker**: Fully containerized environment with Jupyter Lab
- 🎓 **Resources**: Papers, glossaries, cheat sheets, and complementary material

---

## 🛠️ Tech Stack

| Technology | Version | Use |
|------------|---------|-----|
| Python | 3.13 | Main language |
| PyTorch | 2.15.0 | Deep learning framework |
| NumPy | 2.5.5 | Scientific computing |
| pandas | 3.1.2 | Data analysis |
| matplotlib | 3.11.2 | Visualization |
| Jupyter Lab | 4.7.0 | Interactive development |
| Docker | 27+ | Containerization |
| CUDA | 13.2 | GPU acceleration (optional) |
| Git | 2.30+ | Version control |

**Docker base image**: `python:3.13.18-slim` (weeks 1-22, with CPU-only PyTorch from week 5) and `pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime` (planned for weeks 23-24)

---

## 🚀 Quick Start

### Prerequisites

- **Docker** 27+ with Docker Compose
- **Git** for version control
- **NVIDIA Docker** (optional, for GPU)
- **VS Code** (recommended) with included extensions
- **8GB RAM minimum** (16GB recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/ergrato-dev/bc-pytorch.git
cd bc-pytorch
```

### 2. Install VS Code Extensions

```bash
# Open in VS Code
code .

# Recommended extensions will appear automatically
# Or run: Ctrl+Shift+P → "Extensions: Show Recommended Extensions"
```

### 3. Start Week-01 with Docker

```bash
cd bootcamp/week-01-introduccion_python

# Build Docker image
docker compose build

# Start Jupyter Lab
docker compose up
```

### 4. Access Jupyter Lab

Open your browser at `http://localhost:8888` with token `bootcamp`

### 5. Follow Instructions

Each week contains a `README.md` with objectives, theory, and detailed project.

---

## 📊 Learning Methodology

### Teaching Strategies

- 🎯 **Learning by Doing**: Each concept is learned by implementing it
- 🧩 **Gradual Progression**: From simple to complex, no abrupt jumps
- 🏗️ **Real Projects**: Use cases with real-world datasets
- 📊 **Visualization**: Graphics and diagrams for complex concepts
- 🔬 **Experimentation**: Interactive notebooks for exploration

### Time Distribution (7h/week)

- **Theory**: 2 hours (interactive notebooks)
- **Practice**: 2-2.5 hours (guided exercises)
- **Project**: 2.5-3 hours (**only deliverable**)

### Assessment

Each week includes three types of evidence:

1. **Knowledge 🧠** (30%): Understanding of fundamental concepts
2. **Performance 💪** (40%): Functional, organized, and documented code
3. **Product 📦** (30%): Completed weekly project

**Passing criteria**: Minimum 70% in each type of evidence

---

## 🐳 Working with Docker

### Basic Commands

```bash
# Build image for a week
cd bootcamp/week-XX
docker compose build

# Start services
docker compose up

# Start in background
docker compose up -d

# View logs
docker compose logs -f

# Access container
docker compose exec jupyter bash

# Stop services
docker compose down
```

### Using GPU (NVIDIA)

Uncomment the `deploy` section in `docker-compose.yml`:

```yaml
deploy:
  resources:
    reservations:
      devices:
        - driver: nvidia
          count: all
          capabilities: [gpu]
```

### Verify GPU in PyTorch

```python
import torch
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"GPU: {torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'N/A'}")
```

---

## 🤝 Contributing

This repository **does not accept external pull requests**: they are closed automatically. Fixes and suggestions are welcome as issues.

1. Review the [Code of Conduct](CODE_OF_CONDUCT.md)
2. Open an [issue](https://github.com/ergrato-dev/bc-pytorch/issues) with the week, the file and the error or proposal

---

## 📞 Support

- 🐛 Issues: [GitHub Issues](https://github.com/ergrato-dev/bc-pytorch/issues)

---

## ⚠️ Disclaimer

This repository is an **educational** resource created for learning purposes. By using it, you accept the following terms:

- **Educational purposes only**: The content, code examples, and projects are designed exclusively for teaching and learning. They do not constitute professional, legal, or security advice.
- **No warranties**: The material is provided **"as is"**, without warranties of any kind, express or implied, including fitness for a particular purpose or absence of errors.
- **Production code**: Code examples and models are illustrative. Before using them in production environments, you must perform your own security, performance, and context-specific reviews.
- **Software versions**: Library and tool versions mentioned (see [docs/stack-versions.md](docs/stack-versions.md)) may become outdated. Always consult the latest official documentation.
- **Limitation of liability**: The authors and contributors are not responsible for data loss, direct or indirect damages, service interruptions, or any other harm resulting from the use of this material.
- **Student responsibility**: Each student is responsible for their own implementations, development environments, and technical decisions.

---

## 📄 License

This project is under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🏆 Acknowledgments

- [PyTorch Team](https://pytorch.org/) - For the best deep learning framework
- [Fast.ai](https://www.fast.ai/) - For democratizing deep learning
- [Papers with Code](https://paperswithcode.com/) - For connecting research with implementation
- [Kaggle](https://www.kaggle.com/) - For datasets and educational competitions
- ML/DL Community - For resources, papers, and examples
- All contributors and students

---

## 📚 Additional Documentation

### For Students

- [🚀 Quick Start](bootcamp/week-01-introduccion_python/README.md)
- [🐳 Docker Setup](docs/setup/con-docker.md)
- [🐍 Setup without Docker](docs/setup/sin-docker.md)

### For Contributors

- [🔄 Content Creation Workflow](WORKFLOW.md) - **Order and methodology for creating weeks**
- [🤖 Copilot Instructions](.github/copilot-instructions.md)
- [📖 Bootcamp Structure](docs/estructura-bootcamp.md)
- [🐳 Optimized Docker Images](docs/docker-images-optimized.md)
- [📦 Stack Versions](docs/stack-versions.md)
- [🔒 Dependency Security Policy](docs/dependency-security-policy.md)
- [🤝 Contributing Guide](CONTRIBUTING.md)

### Project Policies

- [📜 Code of Conduct](CODE_OF_CONDUCT.md)
- [🔒 Security Policy](SECURITY.md)

---

<p align="center">
  <strong>🎓 Bootcamp PyTorch Zero to Hero</strong><br>
  <em>From zero to deep learning in 24 weeks</em>
</p>

<p align="center">
  <a href="bootcamp/week-01-introduccion_python/README.md">Start Week 1</a> •
  <a href="docs">View Documentation</a> •
  <a href="https://github.com/ergrato-dev/bc-pytorch/issues">Report Issue</a> •
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

<p align="center">
  Made with ❤️ for the ML/DL community
</p>
