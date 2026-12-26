# 🚀 Proyecto Semana 07: Red Neuronal Configurable

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Construir una red neuronal con `nn.Module`, entrenarla con el ciclo de la semana 06 y demostrar si supera a una regresión lineal en un problema de tu dominio.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y una cantidad a predecir cuya relación con las entradas **no sea una recta**: sube y luego baja, se satura o depende de una combinación. Necesitas al menos **200 ejemplos** y 2 características. Puedes simularlos con ruido; explica la relación y dilo en el README.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Datos con relación no lineal (10 pts)

- [ ] Un gráfico que muestra la curva
- [ ] Separación 80/20 con semilla; entradas y objetivo estandarizados con entrenamiento
- [ ] Objetivo con forma `(n, 1)`, igual a la salida del modelo

#### R2: Modelo configurable (20 pts)

```
modelo = MLP(entradas=2, ocultas=[32, 16], salidas=1)
contar_parametros(modelo)
641
```

- [ ] Hereda de `nn.Module` y acepta cualquier cantidad de capas ocultas
- [ ] `MLP(2, [], 1)` funciona y es una regresión lineal
- [ ] Todos los parámetros están registrados
- [ ] Cálculo en papel de los parámetros, comparado con `contar_parametros`

#### R3: Entrenamiento genérico (15 pts)

`entrenar(modelo, X, y, tasa, pasos)` retorna el historial de pérdida y sirve para cualquier módulo.

- [ ] Sin `torch.optim`: recorres `modelo.parameters()`
- [ ] Limpia gradientes y actualiza sin registrar el grafo
- [ ] Curva de pérdida

#### R4: Comparación con la recta (15 pts)

- [ ] `MLP(d, [], 1)` y tu red, con los mismos datos y evaluados en prueba
- [ ] Tabla con parámetros, pérdida de entrenamiento y pérdida de prueba
- [ ] Gráfico de las predicciones de ambos
- [ ] Conclusión: ¿la red mejora?, ¿hay sobreajuste?

#### R5: Guardar y cargar (10 pts)

- [ ] Checkpoint con configuración, pesos y estadísticas
- [ ] Una función reconstruye el modelo y predice en las **unidades originales**
- [ ] Una prueba muestra que predice lo mismo que el original

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: al menos 4 configuraciones de capas ocultas, con gráfico de pérdida en prueba contra cantidad de parámetros.
- **O2 (10 pts)**: un bloque con conexión residual, comparado con la red sin ella.
- **O3 (10 pts)**: `predecir.py`, que carga el checkpoint y predice con valores recibidos por la línea de comandos.

## 🚀 Plan de Trabajo (3 horas)

1. Datos y gráfico (30 min)
2. Modelo y conteo de parámetros (40 min)
3. Entrenamiento (35 min)
4. Comparación (35 min)
5. Checkpoint, conclusiones y README (40 min)

## 💡 Tips

- Prueba el modelo con `torch.randn` antes de entrenar.
- Si la pérdida no baja, revisa en orden: formas, gradientes `None`, tasa y activación final.
- Salida `(n, 1)` contra objetivo `(n,)` produce broadcasting accidental y una pérdida que no baja.
- Si la red no supera a la recta, dilo y explica por qué: también es un resultado.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-07/
├── README.md            # Dominio, cómo ejecutar y conclusiones
└── red_neuronal.ipynb  # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 07](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 07 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
