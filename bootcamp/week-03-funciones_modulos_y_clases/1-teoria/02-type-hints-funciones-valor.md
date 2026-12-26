# Type Hints, Docstrings y Funciones como Valores

> Documentar el contrato de una función y pasar funciones a otras funciones.

---

## Type hints

Indican qué tipo espera y qué retorna una función. Python **no los valida** al ejecutar: sirven a quien lee, al editor y a herramientas como mypy.

```python
def promedio(valores: list[float]) -> float:
    return sum(valores) / len(valores)

def buscar(nombre: str, datos: dict[str, int]) -> int | None:
    return datos.get(nombre)
```

`int | None` significa «un entero o nada»: quien llama debe manejar el `None`.

## Docstrings

El texto entre comillas triples bajo `def` documenta la función. El bootcamp usa el estilo de Google:

```python
def normalizar(valores: list[float]) -> list[float]:
    """Escala los valores al rango [0, 1].

    Args:
        valores: Números a escalar, al menos dos distintos.

    Returns:
        Lista nueva con los valores escalados.

    Raises:
        ValueError: Si todos los valores son iguales.
    """
    minimo, maximo = min(valores), max(valores)
    if minimo == maximo:
        raise ValueError("Todos los valores son iguales")
    return [(v - minimo) / (maximo - minimo) for v in valores]
```

`help(normalizar)` muestra ese texto.

## Las funciones son valores

Una función se guarda en una variable, se mete en una lista o se pasa como argumento. Sin paréntesis te refieres a ella; con paréntesis la llamas.

```python
def doble(x):
    return x * 2

def aplicar(funcion, valores):
    return [funcion(v) for v in valores]

aplicar(doble, [1, 2, 3])   # [2, 4, 6]
```

## Lambdas

Una función pequeña de una sola expresión. Su uso más común es `key`:

```python
productos = [("mouse", 25), ("laptop", 1200), ("cable", 8)]
sorted(productos, key=lambda p: p[1])
# [('cable', 8), ('mouse', 25), ('laptop', 1200)]
```

Si necesita nombre o varias líneas, usa `def`.

## Closures

Una función interna recuerda las variables de la función que la creó.

```python
def crear_escalador(factor):
    def escalar(x):
        return x * factor
    return escalar

triple = crear_escalador(3)
triple(10)   # 30
```

![Closure](../0-assets/02-closure.svg)

`triple` guarda `factor=3`. Es una forma de tener una función **con configuración**. Las clases, en la lección 4, son otra.

## Decoradores en una idea

Un decorador recibe una función y retorna otra. `@decorador` encima de `def f` equivale a `f = decorador(f)`. Usarás decoradores ya hechos: `@property`, `@dataclass` y, en la semana 06, `@torch.no_grad()`.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Leer y escribir type hints con `list[...]` y `| None`
- [ ] Escribir una docstring con Args, Returns y Raises
- [ ] Pasar una función como argumento
- [ ] Explicar qué recuerda un closure

---

[➡️ Siguiente: Módulos y Paquetes](03-modulos-paquetes.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-03](../README.md)
