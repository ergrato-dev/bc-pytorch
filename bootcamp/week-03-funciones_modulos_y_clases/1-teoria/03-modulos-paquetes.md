# Módulos y Paquetes

> Dividir el código en archivos y reutilizarlo.

---

## Un módulo es un archivo

Todo archivo `.py` es un módulo. Si `metricas.py` contiene:

```python
"""Métricas básicas."""

def promedio(valores: list[float]) -> float:
    return sum(valores) / len(valores)
```

Otro archivo de la misma carpeta lo usa así:

```python
import metricas
metricas.promedio([1, 2, 3])        # 2.0

from metricas import promedio
promedio([1, 2, 3])                 # 2.0
```

Usa alias solo cuando son convención: `import numpy as np`, `import torch.nn as nn`. Evita `from modulo import *`: no se sabe de dónde viene cada nombre y puede pisar otros.

## Qué pasa al importar

Python ejecuta el archivo **completo** la primera vez y guarda el resultado en `sys.modules`. Un segundo `import` no lo ejecuta de nuevo.

Por eso el código de prueba va protegido:

```python
if __name__ == "__main__":
    print(promedio([1, 2, 3]))
```

`__name__` vale `"__main__"` cuando ejecutas el archivo directamente y `"metricas"` cuando lo importas.

![Importar o ejecutar](../0-assets/03-import-main.svg)

> En Jupyter, si cambias un módulo ya importado, reinicia el kernel o usa `importlib.reload(modulo)`.

## Paquetes

Un **paquete** es una carpeta con módulos y un archivo `__init__.py`:

```
analisis/
├── __init__.py
├── metricas.py
└── limpieza.py
```

```python
from analisis.metricas import promedio
```

`torch` es un paquete, `torch.nn` un subpaquete y `torch.nn.functional` un módulo dentro de él.

## Biblioteca estándar

Antes de escribir algo, revisa si Python ya lo trae:

| Módulo | Para qué |
|---|---|
| `pathlib` | Rutas de archivos |
| `json`, `csv` | Leer y escribir datos |
| `collections` | `Counter`, `defaultdict` |
| `dataclasses` | Clases que guardan datos |
| `random`, `statistics` | Azar y estadística básica |

```python
from collections import Counter
Counter(["a", "b", "a"]).most_common(1)   # [('a', 2)]
```

## Orden de los imports

Tres grupos separados por una línea: biblioteca estándar, paquetes externos y módulos propios. No llames a tu archivo como un paquete (`random.py`, `torch.py`): Python importaría el tuyo.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Importar funciones de otro archivo
- [ ] Explicar para qué sirve `if __name__ == "__main__"`
- [ ] Distinguir módulo y paquete
- [ ] Evitar nombres de archivo que ocultan paquetes

---

[➡️ Siguiente: Clases y Objetos](04-clases-objetos.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-03](../README.md)
