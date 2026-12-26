# 🚀 Proyecto Semana 03: Catálogo con Clases

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Convertir el inventario de la semana 02 en un conjunto de clases: un elemento, un catálogo y pasos de procesamiento que se combinan. Es el mismo diseño que usan `Dataset` y `nn.Sequential` en PyTorch.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Tu entrega usa el **dominio que te asignó el instructor**: al menos 10 elementos, 3 categorías y **dos campos numéricos** propios. Cambia `Producto`, `precio` y `cantidad` por nombres de tu dominio.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Clase del elemento (15 pts)

Una clase con nombre, categoría y dos campos numéricos.

- [ ] Rechaza con `ValueError` nombres vacíos y números negativos
- [ ] Tiene una propiedad calculada a partir de los dos números
- [ ] Dos elementos con los mismos datos son iguales (`==`)

#### R2: Catálogo como colección (20 pts)

| Uso | Resultado |
|---|---|
| `len(catalogo)` | Cantidad de elementos |
| `catalogo[0]` | El primer elemento |
| `catalogo.agregar(elemento)` | Agrega; `ValueError` si el nombre ya existe |
| `catalogo.buscar("LAPTOP")` | El elemento, sin distinguir mayúsculas, o `None` |
| `print(catalogo)` | `Catalogo(3 elementos)` |

- [ ] Se puede recorrer con `for`
- [ ] Dos catálogos no comparten elementos
- [ ] Un catálogo vacío funciona

#### R3: Pasos con herencia (20 pts)

Una clase base `Paso` cuyos objetos se usan como función: reciben un catálogo y retornan **otro catálogo**, sin modificar el original. Al menos tres subclases:

| Paso | Efecto |
|---|---|
| `FiltrarCategoria("Papelería")` | Deja solo esa categoría |
| `OrdenarPor("precio", descendente=True)` | Ordena por un atributo |
| `Tomar(2)` | Deja los primeros `n` |

- [ ] Las subclases no repiten `__call__`
- [ ] El catálogo original no cambia

#### R4: Secuencia por composición (15 pts)

Con una laptop, un mouse, un cuaderno (3.5) y una carpeta (6.0):

```
proceso = Secuencia(FiltrarCategoria("Papelería"), OrdenarPor("precio", descendente=True), Tomar(1))
proceso(catalogo)[0].nombre
'Carpeta'
```

- [ ] Recibe cualquier cantidad de pasos
- [ ] Una secuencia puede contener otra secuencia
- [ ] Muestra un proceso que responde una pregunta real de tu dominio

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: el código vive en `catalogo.py` y el notebook lo importa.
- **O2 (10 pts)**: guardar y cargar el catálogo en JSON; al cargar, los elementos son iguales a los originales.
- **O3 (10 pts)**: un paso nuevo, útil en tu dominio, sin tocar las clases existentes.

## 🚀 Plan de Trabajo (3 horas)

1. Elemento y sus validaciones (30 min)
2. Catálogo y métodos especiales (45 min)
3. `Paso` y subclases (45 min)
4. `Secuencia` y pregunta de tu dominio (30 min)
5. Pruebas con `assert` y README (30 min)

## 💡 Tips

- Prueba cada clase con `assert` antes de seguir.
- Para retornar otro catálogo, crea uno nuevo con los elementos elegidos.
- `getattr(objeto, "precio")` lee un atributo cuando tienes su nombre en un string.
- Usa solo la biblioteca estándar.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-03/
├── README.md            # Dominio, cómo ejecutar y conclusiones
└── catalogo.ipynb      # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 03](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 03 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
