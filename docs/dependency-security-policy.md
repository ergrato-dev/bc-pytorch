# 🔒 Política de Seguridad en Dependencias

> **Audiencia**: Instructores, contributors y mantenedores del bootcamp.

---

## 🥇 Regla de Oro: SIEMPRE versiones exactas con `==`

```toml
# ✅ CORRECTO — versión exacta, reproducible y auditable
dependencies = [
    "numpy==2.5.5",
    "pandas==3.1.2",
    "torch==2.15.0",
]

# ❌ PROHIBIDO — rango abierto, deja entrar versiones vulnerables sin aviso
dependencies = [
    "numpy>=2.5.1",   # ← instala la más nueva, puede romper el bootcamp
    "pandas^3.0.3",   # ← notación Poetry/npm, no válida en pyproject.toml
    "torch",          # ← sin versión, completamente impredecible
]
```

### ¿Por qué no `>=`?

| Especificador | Problema |
|---|---|
| `>=X.Y.Z` | Instala la última disponible; puede traer una versión con CVE o breaking changes |
| `^X.Y.Z` | Notación Poetry/npm. **Inválida en pyproject.toml estándar (PEP 508)** |
| Sin versión | No reproducible. Cada `uv sync` puede dar un resultado diferente |
| `==X.Y.*` | Permite parches que pueden incluir cambios de comportamiento |

### Antigüedad mínima: 7 días

Nunca se fija una versión publicada hace menos de 7 días: los paquetes comprometidos suelen retirarse en pocos días. Cada `pyproject.toml` lo aplica también a las dependencias transitivas:

```toml
[tool.uv]
exclude-newer = "7 days"
```

### ¿Por qué sí `==`?

- **Reproducibilidad**: todos los estudiantes instalan exactamente lo mismo
- **Auditabilidad**: se puede revisar CVEs para una versión específica
- **Estabilidad**: el código del bootcamp siempre funciona igual
- **Seguridad**: actualizaciones son decisiones conscientes y revisadas

---

## 🛠️ Herramienta de auditoría: `uv audit`

Este bootcamp usa `uv audit` (uv ≥0.10.12) como herramienta principal de auditoría CVE — consulta la base de datos **OSV** directamente sobre el `uv.lock`, es nativo de `uv` (coherente con la preferencia del bootcamp) y 4-10x más rápido que `pip-audit`.

```bash
# Desde la carpeta de la semana (donde está pyproject.toml)
uv audit
```

> ⚠️ `uv audit` está en **preview** (comando experimental) a la fecha de este documento. Si deja de estar disponible o falla en tu versión de `uv`, usar como respaldo:
>
> ```bash
> uv export --frozen --no-dev -o /tmp/requirements.txt
> uvx pip-audit@2.10.1 -r /tmp/requirements.txt
> ```

---

## 🚨 Auditoría CVE — Diciembre 2026

Auditoría realizada el **26/12/2026** con `uv audit` (uv 0.13.7) contra **OSV** sobre los `uv.lock` de las semanas 01 y 02 (113 paquetes cada uno).

| Momento | Vulnerabilidades conocidas |
|---|---|
| Antes de actualizar (versiones de julio) | 77 por lockfile (44 de `pillow`) |
| Después de actualizar | 1 por lockfile |

**Pendiente:** `pillow==13.0.0` tiene GHSA-rr9w-vmjp-9cg9 (CVE-2026-137940): la división entera y el módulo en `ImageMath` pueden provocar una excepción de hardware. No hay versión corregida. El material publicado no usa `ImageMath`; revisar en la próxima auditoría.

---

## 🚨 Auditoría CVE — Semanas 03 a 17 (26/12/2026)

`uv audit` sobre los lockfiles de las semanas 03 y 04 (sin PyTorch) y 05 a 12 y 17 (con `torch==2.15.0` para CPU, 121 paquetes) y 13 a 16 (con `torchvision==0.29.2`, 123 paquetes). Único hallazgo: GHSA-rr9w-vmjp-9cg9 en `pillow==13.0.0`, ya descrito arriba y sin versión corregida. `torch` y `torchvision` no agregan vulnerabilidades conocidas.

---

## 🚨 Auditoría CVE — Julio 2026

Auditoría realizada el **12/07/2026** con `uv audit 0.11.23` contra **OSV** sobre `bootcamp/week-01-introduccion_python/uv.lock` (113 paquetes resueltos, incluyendo transitivas).

### Resultado

```
$ uv audit
Resolved 114 packages in 1ms
Found no known vulnerabilities and no adverse project statuses in 113 packages
```

**Sin vulnerabilidades conocidas** en ninguna de las dependencias directas ni transitivas del stack de la Semana 1 (fundamentos Python/NumPy).

### Paquetes auditados (dependencias directas)

`numpy==2.5.1` · `pandas==3.0.3` · `matplotlib==3.11.0` · `seaborn==0.13.2` · `jupyterlab==4.6.1` · `ipywidgets==8.1.8` · `scikit-learn==1.9.0` · `pillow==12.3.0` · `tqdm==4.68.4`

> Este resultado cubre solo el stack de fundamentos (semanas 1-4, sin PyTorch). Al crear el `pyproject.toml` de las semanas 5-24 (con `torch`, `torchvision`, etc.), correr `uv audit` de nuevo sobre ese lockfile y agregar una nueva entrada en esta sección con la fecha y el resultado real — **no asumir que el resultado de hoy sigue vigente para dependencias no auditadas todavía**.

---

## 📋 Versiones pineadas — Mapa de referencia

Verificadas contra PyPI el 26/12/2026. Tabla de referencia para instructores al crear contenido nuevo.

### Fundamentos (Semanas 1-4)

| Paquete | Versión pineada | Notas |
|---|---|---|
| `numpy` | `2.5.5` | Requiere Python ≥3.12 |
| `pandas` | `3.1.2` | Requiere Python ≥3.11 |
| `matplotlib` | `3.11.2` | Requiere Python ≥3.11 |
| `seaborn` | `0.13.2` | |
| `jupyterlab` | `4.7.0` | |
| `ipywidgets` | `8.1.9` | |
| `scikit-learn` | `1.10.0` | Requiere Python ≥3.11 |
| `pillow` | `13.0.0` | |
| `tqdm` | `4.70.2` | |

### PyTorch (Semanas 5-24)

| Paquete | Versión pineada | Notas |
|---|---|---|
| `torch` | `2.15.0` | Semanas 5-23: variante CPU. Semana 24 (previsto): imagen `pytorch/pytorch:2.15.0-cuda13.2-cudnn9-runtime` |
| `torchvision` | `0.29.2` | Compatible con torch 2.15.0. Semanas 13-16: variante CPU |
| `tensorboard` | `2.22.0` | |
| `onnx` / `onnxscript` | `1.24.0` / `0.7.2` | Semana 23: exportar |
| `onnxruntime` | `1.32.0` | Semana 23. Envía telemetría por defecto: usar `ORT_DISABLE_TELEMETRY=1` |
| `fastapi` / `uvicorn` / `httpx` | `0.168.4` / `0.58.0` / `0.29.0` | Semana 23: API y sus pruebas |

> ⚠️ Estas versiones deben **re-verificarse contra PyPI/Docker Hub** en el momento de crear el `pyproject.toml`/Dockerfile real de cada semana 5+ — el ecosistema PyTorch libera versiones frecuentemente y este documento puede quedar desactualizado. Ver procedimiento de actualización abajo.

---

## 🔄 Procedimiento para actualizar versiones

Cuando se quiera actualizar una dependencia (por CVE nuevo o funcionalidad necesaria):

### 1. Verificar versión y CVEs

```bash
# Versión más reciente en PyPI
curl -s https://pypi.org/pypi/NOMBRE_PAQUETE/json | jq -r .info.version

# Auditoría puntual con uv (dentro de la carpeta con pyproject.toml)
uv add "paquete==NUEVA_VERSION" && uv audit
```

### 2. Actualizar en el `pyproject.toml` de la semana afectada

```bash
uv add "paquete==NUEVA_VERSION"
uv lock
```

### 3. Verificar que no quedaron rangos abiertos

```bash
# Este comando debe retornar SOLO líneas con requires-python o "=="
grep -rh '".*>=' bootcamp --include="pyproject.toml" | grep -v "^#"
```

### 4. Actualizar este documento

- Agregar la entrada en la tabla de "Versiones pineadas"
- Documentar en "Auditoría CVE" el resultado real de `uv audit` con fecha

---

## 🛡️ Próxima auditoría recomendada

- **Frecuencia**: cada 3 meses o ante cualquier aviso de seguridad
- **Herramienta**: `uv audit` (respaldo: `pip-audit`)
- **Próxima fecha sugerida**: **Marzo 2027**
- **Responsable**: Mantenedor del bootcamp

---

_Documento creado: 12/07/2026_
_Última auditoría: 26/12/2026 (semanas 01 y 02 / stack de fundamentos)_
_Próxima auditoría: 26/03/2027_
