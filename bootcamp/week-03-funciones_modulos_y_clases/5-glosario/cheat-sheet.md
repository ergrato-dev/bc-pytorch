# 📋 Cheat Sheet - Semana 03: Funciones, Módulos y Clases

## Funciones

```python
def f(a, b=2, *args, c=3, **kwargs): ...   # c va solo por nombre
f(1, 2, c=4)
f(*lista, **diccionario)                   # desempaquetar
sorted(datos, key=lambda d: d["precio"])
```

## Type hints

```python
def f(xs: list[float], n: int | None = None) -> dict[str, float]: ...
```

## Módulos

```python
import modulo
from paquete.modulo import funcion

if __name__ == "__main__":
    main()
```

## Clases

```python
class Hija(Base):
    def __init__(self, x: int):
        super().__init__()
        self.x = x

    @property
    def doble(self) -> int:
        return self.x * 2

    def __len__(self): ...          # len(obj)
    def __getitem__(self, i): ...   # obj[i]
    def __call__(self, x): ...      # obj(x)
    def __repr__(self): ...         # print(obj)
```

## Dataclass

```python
from dataclasses import dataclass, field

@dataclass
class Dato:
    nombre: str
    valores: list[float] = field(default_factory=list)

    def __post_init__(self): ...    # validar aquí
```

---

[⬅️ Volver a Week-03](../README.md) | [📖 Glosario](glosario.md)
