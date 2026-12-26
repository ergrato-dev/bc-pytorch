# Herencia y Composición

> Reutilizar clases sin duplicar código.

---

## Herencia: «es un»

Una subclase recibe los métodos de su clase base y puede reemplazarlos.

```python
class Transformacion:
    """Base: recibe un número y retorna otro."""

    def aplicar(self, x: float) -> float:
        raise NotImplementedError

    def __call__(self, x: float) -> float:
        return self.aplicar(x)

class Escalar(Transformacion):
    def __init__(self, factor: float):
        self.factor = factor

    def aplicar(self, x: float) -> float:
        return x * self.factor

Escalar(3)(10)   # 30
```

`Escalar` no define `__call__`: lo hereda. La base fija el contrato y cada subclase aporta su cálculo.

## `super()`

Si la base tiene `__init__` y la subclase también, la subclase debe llamarlo:

```python
class ConNombre:
    def __init__(self, nombre: str):
        self.nombre = nombre

class Sensor(ConNombre):
    def __init__(self, nombre: str, unidad: str):
        super().__init__(nombre)   # prepara la parte de la base
        self.unidad = unidad
```

Sin esa línea, `Sensor("t1", "°C").nombre` da `AttributeError`. En la semana 07 todo modelo empieza con `super().__init__()` por la misma razón.

## Polimorfismo

El código que usa la base funciona con cualquier subclase, sin preguntar cuál es:

```python
class Sumar(Transformacion):
    def __init__(self, cantidad: float):
        self.cantidad = cantidad

    def aplicar(self, x: float) -> float:
        return x + self.cantidad

for paso in [Escalar(2), Sumar(1)]:
    print(paso(10))   # 20, luego 11
```

## Composición: «tiene un»

Un objeto guarda otros y les delega trabajo.

```python
class Secuencia(Transformacion):
    def __init__(self, *pasos: Transformacion):
        self.pasos = pasos

    def aplicar(self, x: float) -> float:
        for paso in self.pasos:
            x = paso(x)
        return x

proceso = Secuencia(Escalar(2), Sumar(1))
proceso(10)   # 21
```

![Composición](../0-assets/05-composicion.svg)

`Secuencia` es también una `Transformacion`, así que puede contener otras secuencias. `nn.Sequential` tiene este mismo diseño.

## Cuál elegir

| Pregunta | Usa |
|---|---|
| ¿B es un tipo de A y cumple todo su contrato? | Herencia |
| ¿B solo necesita usar A? | Composición |
| ¿Hay una sola función y ningún estado? | Una función |

Ante la duda, composición. Las jerarquías profundas son difíciles de seguir.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Crear una subclase que cumple el contrato de su base
- [ ] Explicar qué pasa si falta `super().__init__()`
- [ ] Componer objetos en una secuencia
- [ ] Elegir entre herencia, composición y función

---

[➡️ Siguiente: Notebook interactivo](notebooks/03_funciones_modulos_clases.ipynb)

[⬅️ Volver al Índice](README.md) | [🏠 Week-03](../README.md)
