# 🚀 Proyecto Semana 04: Análisis Vectorizado de un Dataset

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Analizar un dataset numérico de tu dominio con NumPy, sin bucles, y comunicar tres hallazgos con gráficos.

## 🧭 Tu dominio

Los ejemplos usan tiendas, que no se asignan a nadie. Tu entrega usa el **dominio que te asignó el instructor**: al menos **60 elementos**, **3 características numéricas** con unidades distintas y **3 categorías**. Puedes usar datos reales, citando la fuente, o simularlos con rangos realistas. Si los simulas, dilo en el README.

Guarda este dataset: lo usarás en las semanas 05 a 07.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Dataset reproducible (10 pts)

- [ ] `X` con forma `(n, 3)` y `categorias` con forma `(n,)`
- [ ] El mismo resultado en cada ejecución (semilla fija o archivo incluido)
- [ ] Al menos dos características relacionadas entre sí

#### R2: Resumen y filtros (15 pts)

- [ ] Media, desviación, mínimo y máximo de cada característica, por eje
- [ ] Media de cada característica por categoría, con máscaras
- [ ] Un filtro con dos condiciones que responda una pregunta real

#### R3: Estandarización (15 pts)

`estandarizar(X)` retorna una matriz de la misma forma, con media 0 y desviación 1 por columna.

- [ ] Usa broadcasting
- [ ] Una columna constante no produce `nan`
- [ ] No modifica `X`

#### R4: Elementos más parecidos (15 pts)

`vecinos(Z, i, k)` retorna los índices de los `k` elementos más cercanos al elemento `i`, del más cercano al más lejano. Por ejemplo, `vecinos(Z, 0, 3)` puede retornar `[14 52 7]`.

- [ ] No incluye al propio elemento
- [ ] Sin bucles
- [ ] Explicas si el resultado tiene sentido y qué pasa si no estandarizas

#### R5: Figura (15 pts)

Una figura con tres gráficos: una distribución, una relación entre dos variables y una comparación entre categorías.

- [ ] Ejes con nombre y unidad
- [ ] Cada título dice una conclusión
- [ ] Las categorías se distinguen por algo más que el color
- [ ] Guardada como PNG

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: un puntaje por elemento con `Z @ pesos`; justifica los pesos y muestra los 5 mejores.
- **O2 (10 pts)**: elementos con alguna característica a más de 3 desviaciones de la media.
- **O3 (10 pts)**: la misma operación con bucle y vectorizada; compara tiempos y verifica que coincidan.

## 🚀 Plan de Trabajo (3 horas)

1. Dataset y formas (30 min)
2. Resumen y filtros (35 min)
3. Estandarización y vecinos (50 min)
4. Figura (40 min)
5. Interpretación y README (25 min)

## 💡 Tips

- Anota la forma esperada junto a cada operación: `# (n, 3) - (3,)`.
- Un `assert` de forma detecta el broadcasting accidental.
- Recorrer las 3 categorías con un `for` es válido; recorrer los elementos, no.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-04/
├── README.md            # Dominio, cómo ejecutar y conclusiones
└── analisis.ipynb      # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 04](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 04 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
