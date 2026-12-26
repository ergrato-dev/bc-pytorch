# 🚀 Proyecto Semana 05: Clasificador por Vecinos con Tensores

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Clasificar elementos de tu dominio con **k vecinos más cercanos** (k-NN), usando solo tensores. La idea: la categoría de un elemento nuevo es la más común entre los `k` elementos conocidos que más se le parecen.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y el dataset de la semana 04: al menos 60 elementos, 3 características y 3 categorías. Si tus categorías no tienen relación con las características, ningún clasificador las distinguirá: revísalo con una dispersión antes de empezar.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Datos como tensores (10 pts)

- [ ] `X` en `float32` con forma `(n, 3)` y `y` en `int64` con forma `(n,)`
- [ ] Un diccionario de número a nombre de categoría

#### R2: Separación y estandarización (15 pts)

- [ ] 80 % entrenamiento y 20 % prueba, con semilla
- [ ] Media y desviación calculadas **solo con entrenamiento**
- [ ] Explicas en una frase por qué

#### R3: Matriz de distancias (15 pts)

`distancias(A, B)` recibe `(n, d)` y `(m, d)` y retorna `(n, m)`.

- [ ] Con broadcasting, sin bucles y sin `torch.cdist`
- [ ] Comparada con `torch.cdist` en una prueba

#### R4: Predicción por voto (20 pts)

`predecir(X_nuevo, X_train, y_train, k)` retorna una clase por ejemplo. Si los tres vecinos de un elemento son de las clases 2, 0 y 2, la predicción es 2.

- [ ] Funciona con uno o con muchos ejemplos
- [ ] Sin bucles sobre los ejemplos
- [ ] `ValueError` si `k` no está entre 1 y la cantidad de ejemplos de entrenamiento

#### R5: Evaluación (10 pts)

- [ ] Exactitud en prueba con `k = 3`
- [ ] Comparación con la **línea base**: predecir siempre la categoría más común
- [ ] Un ejemplo mal clasificado, con una explicación posible

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: elegir `k` con un conjunto de **validación**, tomado de entrenamiento, y graficar exactitud contra `k`. La prueba se usa una sola vez, al final.
- **O2 (10 pts)**: matriz de confusión con tensores y mapa de calor.
- **O3 (10 pts)**: tiempo del cálculo de distancias para varios tamaños; si tienes GPU, compara ambos dispositivos.

## 🚀 Plan de Trabajo (3 horas)

1. Datos y revisión visual (30 min)
2. Separación y estandarización (25 min)
3. Distancias (35 min)
4. Voto (45 min)
5. Evaluación, análisis y README (45 min)

## 💡 Tips

- Escribe la forma de cada tensor en un comentario.
- Prueba primero con 4 puntos inventados cuya respuesta conozcas.
- `topk(..., largest=False)` da los índices; con ellos puedes leer las etiquetas de los vecinos.
- Busca `torch.mode` en la documentación.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-05/
├── README.md            # Dominio, cómo ejecutar y conclusiones
└── clasificador_vecinos.ipynb# Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 05](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 05 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
