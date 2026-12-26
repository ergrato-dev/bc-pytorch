# Clases y Objetos

> Unir datos y comportamiento en un mismo tipo.

---

## Clase e instancia

Una **clase** define un tipo. Una **instancia** es un objeto concreto de ese tipo, con sus propios datos.

```python
class Contador:
    """Cuenta de a un paso fijo."""

    def __init__(self, paso: int = 1):
        self.paso = paso
        self.total = 0

    def avanzar(self) -> int:
        self.total += self.paso
        return self.total

a = Contador()
b = Contador(paso=10)
a.avanzar()    # 1
b.avanzar()    # 10
a.total        # 1: cada instancia tiene su estado
```

- `__init__` prepara la instancia recién creada.
- `self` es la instancia. `a.avanzar()` equivale a `Contador.avanzar(a)`.
- `self.total` es un **atributo**: vive mientras viva el objeto.

![Clase e instancias](../0-assets/04-clase-instancia.svg)

## Atributos de clase

Lo que se define fuera de `__init__` lo comparten todas las instancias. No pongas ahí una lista que cada objeto deba tener por separado.

```python
class Curso:
    alumnos = []            # ❌ una sola lista para todos los cursos

class Curso:
    def __init__(self):
        self.alumnos = []   # ✅ una lista por curso
```

## Propiedades

`@property` permite leer un método como si fuera un atributo. Sirve para valores calculados:

```python
class Rectangulo:
    def __init__(self, base: float, altura: float):
        if base <= 0 or altura <= 0:
            raise ValueError("Los lados deben ser positivos")
        self.base = base
        self.altura = altura

    @property
    def area(self) -> float:
        return self.base * self.altura

Rectangulo(3, 4).area   # 12, sin paréntesis
```

## Métodos especiales

Python los llama por ti cuando usas cierta sintaxis:

| Escribes | Python llama |
|---|---|
| `print(obj)`, `obj` en Jupyter | `__repr__` (o `__str__`) |
| `len(obj)` | `__len__` |
| `obj[i]` | `__getitem__` |
| `obj(x)` | `__call__` |
| `a == b` | `__eq__` |

```python
class Lote:
    def __init__(self, datos: list[float]):
        self.datos = datos

    def __len__(self) -> int:
        return len(self.datos)

    def __getitem__(self, i: int) -> float:
        return self.datos[i]

    def __repr__(self) -> str:
        return f"Lote({len(self)} datos)"

lote = Lote([1.5, 2.5])
len(lote), lote[0]   # (2, 1.5)
```

Un `Dataset` de PyTorch (semana 09) es una clase con `__len__` y `__getitem__`. Un modelo (semana 07) se usa como función, `modelo(x)`, gracias a `__call__`.

## Dataclasses

Para clases que sobre todo guardan datos, `@dataclass` escribe `__init__`, `__repr__` y `__eq__`:

```python
from dataclasses import dataclass, field

@dataclass
class Producto:
    nombre: str
    precio: float
    etiquetas: list[str] = field(default_factory=list)

Producto("mouse", 25.0)
# Producto(nombre='mouse', precio=25.0, etiquetas=[])
```

Para validar, agrega un método `__post_init__`: se ejecuta después del `__init__` generado.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar qué es `self`
- [ ] Distinguir atributos de instancia y de clase
- [ ] Implementar `__len__`, `__getitem__` y `__call__`
- [ ] Decidir cuándo usar `@dataclass`

---

[➡️ Siguiente: Herencia y Composición](05-herencia-composicion.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-03](../README.md)
