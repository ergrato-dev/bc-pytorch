# 📖 Glosario - Semana 17: Secuencias con RNN, LSTM y GRU

### Celda

Segundo estado de la LSTM; conserva información entre pasos.

### Compuerta

Vector entre 0 y 1 que regula cuánta información pasa.

### Compuerta de olvido

Decide cuánto se conserva de la celda anterior.

### Estacionalidad

Patrón que se repite cada cierto tiempo.

### Estado oculto

Vector que resume lo leído hasta un paso.

### Fuga temporal

Usar información del futuro al entrenar o predecir.

### Gradiente que desaparece

Señal que se hace casi cero al retroceder muchos pasos.

### Gradiente que explota

Señal que crece sin control y desestabiliza el entrenamiento.

### GRU

Red recurrente con dos compuertas y un solo estado.

### Horizonte

Cuántos pasos hacia adelante se pronostica.

### LSTM

Red recurrente con celda y tres compuertas.

### MAE

Error medio absoluto, en la unidad original.

### Relleno

Valores que completan secuencias cortas para formar un lote (*padding*).

### Retropropagación en el tiempo

Calcular gradientes a través de los pasos de la secuencia.

### RNN

Red que lee paso a paso y actualiza un estado.

### Ventana

Tramo de la serie que sirve de entrada.

---

[⬅️ Volver a Week-17](../README.md) | [📋 Cheat Sheet](cheat-sheet.md)
