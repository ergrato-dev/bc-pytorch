# 🚀 Proyecto Semana 06: Regresión Lineal desde Cero

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Predecir un número de tu dominio con una regresión lineal entrenada por descenso de gradiente. Sin `torch.nn` ni `torch.optim`: escribes cada paso para saber qué harán por ti desde la próxima semana.

## 🧭 Tu dominio

Los ejemplos usan una tienda (predecir ventas), que no se asigna a nadie. Usa el **dominio que te asignó el instructor**: elige una cantidad a predecir y al menos **2 características** de entrada, con 60 elementos o más. Puedes ampliar el dataset de la semana 04. Si simulas datos, agrega ruido y dilo en el README.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Problema y datos (10 pts)

- [ ] Explicas qué predices, con qué unidades y para qué serviría
- [ ] 80 % entrenamiento y 20 % prueba, con semilla
- [ ] Entradas estandarizadas con la media y la desviación de entrenamiento

#### R2: Modelo y pérdida (15 pts)

| Función | Entrada | Salida |
|---|---|---|
| `predecir(X, w, b)` | `(n, d)`, `(d,)`, `(1,)` | `(n,)` |
| `mse(prediccion, real)` | `(n,)`, `(n,)` | Escalar |

- [ ] `mse` da `ValueError` si las formas no coinciden

#### R3: Ciclo de entrenamiento (20 pts)

`entrenar(X, y, tasa, pasos)` retorna `w`, `b` y el historial de pérdida.

- [ ] Gradientes con autograd
- [ ] Actualización sin registrar el grafo
- [ ] Gradientes limpios en cada paso
- [ ] Curva de pérdida estable al final

#### R4: Gradiente comprobado (10 pts)

- [ ] El gradiente de `w` por autograd coincide con el de diferencias finitas **o** con la fórmula, para unos `w` y `b` que no sean cero

#### R5: Evaluación e interpretación (15 pts)

- [ ] MSE en prueba y su raíz (RMSE), que tiene las unidades de lo que predices
- [ ] Comparación con predecir siempre el promedio de entrenamiento
- [ ] Gráfico de predicho contra real, con la diagonal
- [ ] Interpretas el signo y el tamaño de cada peso

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: curvas de al menos 4 tasas, incluida una que diverja, y la explicación.
- **O2 (10 pts)**: entrenar con **minilotes** de 16 ejemplos en orden aleatorio y comparar la curva.
- **O3 (10 pts)**: agregar una característica al cuadrado y mostrar si mejora en prueba.

## 🚀 Plan de Trabajo (3 horas)

1. Problema, datos y separación (35 min)
2. Modelo y pérdida, con pruebas pequeñas (30 min)
3. Ciclo de entrenamiento (45 min)
4. Comprobación del gradiente (25 min)
5. Evaluación, interpretación y README (45 min)

## 💡 Tips

- Prueba el ciclo primero con datos sin ruido cuya respuesta conozcas.
- Si `w.grad` es `None`, revisa si reemplazaste `w` por un tensor nuevo.
- Los pesos se interpretan sobre características **estandarizadas**: cuánto cambia la predicción por cada desviación.
- Si lo que predices tiene valores muy grandes, trabaja en miles o millones.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-06/
├── README.md            # Dominio, cómo ejecutar y conclusiones
└── regresion.ipynb     # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 06](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 06 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
