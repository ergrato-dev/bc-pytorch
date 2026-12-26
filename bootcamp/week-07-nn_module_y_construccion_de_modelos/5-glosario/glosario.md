# 📖 Glosario - Semana 07: nn.Module y Construcción de Modelos

### `forward`

Método que define el cálculo de un módulo.

### `nn.Module`

Clase base de los modelos y capas de PyTorch.

### `nn.Parameter`

Tensor entrenable que un módulo registra.

### `state_dict`

Diccionario con los parámetros y buffers de un modelo.

### Activación

Función no lineal aplicada entre capas, como ReLU.

### Arquitectura

Tipo, tamaño y orden de las capas de un modelo.

### Buffer

Tensor registrado que se guarda con el modelo, pero no se entrena.

### Capa lineal

Capa que calcula `x @ W.T + b`.

### Capa oculta

Capa entre la entrada y la salida.

### Checkpoint

Archivo con los pesos y lo necesario para continuar o predecir.

### Conexión residual

Suma de la entrada de un bloque a su salida.

### Hook

Función que se conecta a un módulo y se ejecuta al llamarlo.

### Inicialización

Valores de los parámetros antes de entrenar.

### MLP

Perceptrón multicapa: capas lineales con activaciones.

### ReLU

Activación `max(0, x)`.

### Sesgo (bias)

Valor que se suma a cada salida de una capa.

### Sobreajuste

El modelo memoriza el entrenamiento y falla con datos nuevos.

---

[⬅️ Volver a Week-07](../README.md) | [📋 Cheat Sheet](cheat-sheet.md)
