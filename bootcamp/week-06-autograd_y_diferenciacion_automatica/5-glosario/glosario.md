# 📖 Glosario - Semana 06: Autograd y Diferenciación Automática

### `detach`

Retorna el tensor fuera del grafo.

### `no_grad`

Bloque donde no se registran operaciones.

### Acumulación de gradientes

`backward()` suma a `.grad` en vez de reemplazarlo.

### Autograd

Sistema de PyTorch que calcula derivadas automáticamente.

### Derivada

Cuánto cambia un resultado por un cambio pequeño en una entrada.

### Descenso de gradiente

Método que reduce una función dando pasos contra el gradiente.

### Diferencias finitas

Aproximación de una derivada moviendo un poco la entrada.

### Gradiente

Vector con la derivada respecto a cada parámetro.

### Grafo de cómputo

Registro de las operaciones que producen un resultado.

### Hoja (leaf)

Tensor creado por el usuario. Ahí se guarda `.grad`.

### Minilote

Grupo pequeño de ejemplos usado en cada paso.

### MSE

Error cuadrático medio: promedio de los errores al cuadrado.

### Parámetro

Número que el entrenamiento ajusta, como un peso.

### Pérdida (loss)

Número que mide el error del modelo.

### Regla de la cadena

La derivada de una composición es el producto de las derivadas.

### Retropropagación

Aplicar la regla de la cadena desde la pérdida hacia los parámetros.

### RMSE

Raíz del MSE. Tiene las unidades de lo que se predice.

### Tasa de aprendizaje

Tamaño del paso en cada actualización.

---

[⬅️ Volver a Week-06](../README.md) | [📋 Cheat Sheet](cheat-sheet.md)
