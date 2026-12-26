# Tipo y Dispositivo

> Evitar los errores más comunes de tipo y ubicación.

---

## `dtype`

| Tipo | Uso |
|---|---|
| `torch.float32` | Datos y pesos. Es el tipo por defecto de los decimales |
| `torch.int64` (`long`) | Índices y etiquetas de clase |
| `torch.bool` | Máscaras |
| `torch.float16`, `torch.bfloat16` | Entrenar con menos memoria |

```python
torch.tensor([1, 2]).dtype       # torch.int64
torch.tensor([1.0, 2]).dtype     # torch.float32
torch.tensor([1, 2], dtype=torch.float32)
x.float(); x.long(); x.to(torch.float64)   # copias convertidas
```

El tipo produce dos errores típicos:

```python
torch.tensor([1, 2, 3]).mean()
# Error: mean() necesita decimales. Solución: .float().mean()

torch.randn(2, 3) @ torch.randn(3, 1, dtype=torch.float64)
# RuntimeError: los tipos deben coincidir en @
```

NumPy crea `float64` y las capas de PyTorch usan `float32`. Por eso convertirás datos con `.float()` muy seguido.

## `device`

Es el lugar donde están los datos: `cpu`, `cuda` (GPU de NVIDIA) o `mps` (Mac con Apple Silicon).

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
x = torch.randn(64, 3).to(device)
w = torch.randn(3, 1, device=device)   # se crea directamente ahí
y = x @ w
```

![CPU y GPU](../0-assets/02-dtype-device.svg)

Dos reglas:

1. Los tensores que operan juntos deben estar en el **mismo dispositivo**. Si no, `RuntimeError: Expected all tensors to be on the same device`.
2. `x.to(device)` **retorna** otro tensor; no cambia `x`. Escribe `x = x.to(device)`.

Esta semana todo corre en CPU, pero escribe el código con `device`: funcionará en GPU sin cambios.

## ¿Cuándo conviene la GPU?

Cuando hay muchas operaciones iguales sobre datos grandes, como multiplicar matrices. Con tensores pequeños, copiar los datos a la GPU puede costar más que el cálculo.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Elegir el tipo para datos y para etiquetas
- [ ] Resolver un error de tipos en `@`
- [ ] Escribir código que funcione en CPU y GPU
- [ ] Explicar por qué `x.to(device)` necesita asignarse

---

[➡️ Siguiente: Indexación y Cambios de Forma](03-indexacion-formas.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-05](../README.md)
