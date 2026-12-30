# Changelog

Todos los cambios notables a este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [Unreleased]

### En Progreso

- [x] Contenido Week 01: Introducción a Python (completo, con infra Docker+uv)
- [x] Contenido Week 02: Estructuras de Datos y Control de Flujo (completo, con infra Docker+uv)
- [x] Contenido Week 03-04: resto de Fundamentos Python/NumPy
- [x] Contenido Week 05-07: tensores, autograd y `nn.Module`
- [x] Contenido Week 08-10: resto de PyTorch Básico
- [x] Contenido Week 11-12: redes feedforward, regularización y normalización
- [x] Contenido Week 13-16: redes convolucionales, arquitecturas, transfer learning y fine-tuning
- [x] Contenido Week 17: secuencias con RNN, LSTM y GRU
- [x] Contenido Week 18-22: atención, Transformers, Hugging Face, hiperparámetros e interpretabilidad
- [x] Contenido Week 23: despliegue con ONNX, FastAPI y Docker
- [x] Contenido Week 24: proyecto final

### Completado Recientemente

- ✅ 30/12/2026: semana 24 completa y temario cerrado: teoría, prácticas verificadas, proyecto final por dominio, diagramas y entorno Docker. Usa PyTorch para CPU; ninguna semana usa la imagen con CUDA
- ✅ 30/12/2026: semana 23 completa: teoría, prácticas verificadas, servicio en Docker, proyecto por dominio y diagramas. Usa PyTorch para CPU; la imagen con CUDA queda prevista solo para la 24
- ✅ 30/12/2026: semanas 18 a 22 completas: teoría, prácticas verificadas, proyecto por dominio, diagramas y entorno Docker
- ✅ 30/12/2026: las semanas 18 a 22 también usan PyTorch para CPU; la imagen con CUDA queda prevista para la 23 y la 24
- ✅ 26/12/2026: semanas 13 a 17 completas: teoría, prácticas verificadas, proyecto por dominio, diagramas y entorno Docker
- ✅ 26/12/2026: las semanas 13 a 17 también usan PyTorch para CPU; la imagen con CUDA queda prevista desde la 18
- ✅ 26/12/2026: semanas 08 a 12 completas: teoría, prácticas verificadas, proyecto por dominio, diagramas y entorno Docker
- ✅ 26/12/2026: las semanas 11 y 12 también usan PyTorch para CPU; la imagen con CUDA empieza en la 13
- ✅ 26/12/2026: semanas 03 a 07 completas: teoría, prácticas verificadas, proyecto por dominio, diagramas y entorno Docker
- ✅ 26/12/2026: semanas 05 a 10 usan PyTorch para CPU sobre `python:3.13.18-slim`
- ✅ 26/12/2026: retirados los enlaces a GitHub Discussions, que no está habilitado; las preguntas van por issues
- ✅ 26/12/2026: enunciados y notebooks iniciales de los proyectos 01 y 02 sin código resuelto: describen funciones, resultados esperados y criterios
- ✅ 26/12/2026: notebook de teoría de la semana 01 y proyectos de las semanas 01 y 02 adaptados al dominio que asigna el instructor
- ✅ 26/12/2026: temario rediseñado: Python/NumPy en 4 semanas, RNN/LSTM/GRU en 1, y tres semanas nuevas de atención, Transformers y Hugging Face
- ✅ 26/12/2026: retirados los correos `@epti.dev`; los reportes de seguridad van por GitHub Security Advisory
- ✅ 26/12/2026: dependencias de las semanas 01 y 02 actualizadas; de 77 vulnerabilidades conocidas por lockfile a 1 sin corrección publicada
- ✅ 26/12/2026: Jupyter publicado solo en `127.0.0.1`, `uv` e imagen base con versión fija, y antigüedad mínima de 7 días para dependencias
- ✅ 26/12/2026: README.md/README_EN.md corregidos (versiones, enlaces, comandos, estado real) y nuevo `bootcamp/README.md` con el estado por semana
- ✅ Migración de gestión de dependencias de `pip`/`requirements.txt` a `uv`/`pyproject.toml`+`uv.lock` en toda la documentación
- ✅ `docs/dependency-security-policy.md`: regla de versiones exactas (`==`) y auditoría CVE real con `uv audit`
- ✅ `docs/stack-versions.md` y `docs/setup/{con-docker,sin-docker}.md`
- ✅ Exención de responsabilidad en README.md/README_EN.md (ES/EN)
- ✅ Week 01 y Week 02: Dockerfile + docker-compose.yml + pyproject.toml + uv.lock reales, verificados con build y arranque de Jupyter Lab
- ✅ Estructura completa de las 24 semanas
- ✅ Sistema de archivos .gitkeep para trazabilidad
- ✅ Plantillas base para README.md y rúbricas
- ✅ Estructura de carpetas estandarizada (0-assets, 1-teoria, 2-practicas, 3-proyecto, 4-recursos, 5-glosario)
- ✅ Subcarpetas en recursos: ebooks-free, videografia, webgrafia
- ✅ Archivos base en glosario: glosario.md y cheat-sheet.md

---

## [0.1.0] - 2026-02-16

### Added

- 🎉 Estructura inicial del proyecto
- 📚 README principal en español e inglés
- 🤝 CONTRIBUTING.md con guías de contribución
- 📜 CODE_OF_CONDUCT.md para la comunidad
- 🔒 SECURITY.md con política de seguridad
- ⚖️ LICENSE MIT
- 🐛 Plantillas de issues (bug, feature, docs, question)
- 🔄 Plantilla de Pull Request
- 👥 CONTRIBUTORS.md para reconocer contribuciones
- � SUPPORT.md con guía de soporte
- 📝 CHANGELOG.md para registro de cambios
- 🙈 .gitignore completo para PyTorch/Python/Docker
- 🐳 Estructura base para Docker en semanas
- 📖 copilot-instructions.md con guías completas para desarrollo con AI
- 📁 **Estructura completa de 24 semanas** (week-01 a week-24)
- 🗂️ **Sistema de archivos .gitkeep** para trazabilidad de carpetas vacías
- 📋 Plantillas base: README.md y rubrica-evaluacion.md en cada semana
- 📚 Archivos glosario.md y cheat-sheet.md en 5-glosario/
- 📊 Carpetas especializadas: data/, output/, results/ con .gitkeep
- 📖 Subcarpetas en 4-recursos/: ebooks-free/, videografia/, webgrafia/

### Documentation

- 🎯 Definición clara de objetivos del bootcamp
- 📊 Estructura de 24 semanas con 168h totales
- 🛠️ Stack tecnológico: PyTorch 2.0+, Python 3.11+, Docker
- 🗂️ Estructura semanal estandarizada con 10 carpetas principales
- 📋 Metodología de evaluación (30% conocimiento, 40% desempeño, 30% producto)
- 📖 README.md en data/ con instrucciones para datasets

### Fixed

- 🔧 Corregido nombre de archivo: rubrica--evaluacion.md → rubrica-evaluacion.md en week-01

### Infrastructure

- 🐳 Configuración Docker base para entorno reproducible
- 📦 Sistema de gestión de dependencias con requirements.txt
- 🔧 Configuración VS Code con extensiones recomendadas
- 🎯 .gitignore completo protegiendo soluciones y datasets grandes

---

## Tipos de Cambios

- `Added` - para nuevas características
- `Changed` - para cambios en funcionalidad existente
- `Deprecated` - para características que serán removidas
- `Removed` - para características removidas
- `Fixed` - para correcciones de bugs
- `Security` - para vulnerabilidades de seguridad

## Links

- [GitHub Releases](https://github.com/ergrato-dev/bc-pytorch/releases)
- [GitHub Issues](https://github.com/ergrato-dev/bc-pytorch/issues)
- [Contributing Guide](CONTRIBUTING.md)

---

[Unreleased]: https://github.com/ergrato-dev/bc-pytorch/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/ergrato-dev/bc-pytorch/releases/tag/v0.1.0
