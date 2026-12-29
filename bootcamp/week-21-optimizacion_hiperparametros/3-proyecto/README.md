# 🚀 Proyecto Semana 21: Búsqueda de Hiperparámetros

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Mejorar uno de tus modelos con una búsqueda ordenada y demostrar que la mejora no es suerte.

## 🧭 Tu dominio

Los ejemplos usan etiquetas de una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y elige un modelo **tuyo** de las semanas 11 a 20 que entrene en menos de 30 segundos. Si tarda más, reduce datos o épocas durante la búsqueda.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Punto de partida (15 pts)

```
modelo = entrenar(**config, semilla=0)    # una sola función, configurable
```

- [ ] Una función que recibe los hiperparámetros y no tiene ninguno escrito por dentro
- [ ] Línea base con 5 semillas: media y desviación
- [ ] La diferencia mínima que considerarás real, escrita **antes** de buscar

#### R2: Espacio y presupuesto (10 pts)

- [ ] De 3 a 5 hiperparámetros, con rango, escala y razón de cada uno
- [ ] Tiempo estimado antes de lanzar y tiempo real al terminar

#### R3: Búsqueda (20 pts)

- [ ] Al azar y con Optuna, con los mismos intentos: 25 o más cada una
- [ ] Corte temprano en la de Optuna, con las épocas ahorradas
- [ ] Tabla de todos los intentos guardada en CSV
- [ ] La prueba no aparece en ninguna parte de la búsqueda

#### R4: Confirmación (15 pts)

- [ ] Los 3 mejores y la línea base con 5 semillas nuevas
- [ ] Prometido contra confirmado, en una tabla
- [ ] Prueba medida una sola vez, para el elegido y la línea base

#### R5: Análisis (10 pts)

- [ ] Qué hiperparámetro importó más, con un gráfico
- [ ] ¿Algún mejor valor quedó en el borde del rango? ¿Qué hiciste?
- [ ] ¿Valió la pena? Compara la mejora con el tiempo gastado

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: busca con dos objetivos a la vez, métrica y tamaño del modelo, y grafica las mejores combinaciones.
- **O2 (10 pts)**: repite la comparación entre azar y TPE con 5 semillas de búsqueda. ¿La diferencia es real?
- **O3 (10 pts)**: guarda el estudio en un archivo, ciérralo y retómalo.

## 🚀 Plan de Trabajo (3 horas)

1. Función configurable y línea base (40 min)
2. Espacio y presupuesto (20 min)
3. Búsquedas (50 min)
4. Confirmación (35 min)
5. Análisis y README (35 min)

## 💡 Tips

- Prueba todo con 3 intentos antes de lanzar la búsqueda completa.
- Un intento que falla o da `nan` también enseña: atrápalo y regístralo, no lo borres.
- Que la línea base gane es un resultado válido y vale los mismos puntos.
- Si tu modelo ya llega a 1.00, elige otro o usa menos datos: ahí no hay nada que buscar.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-21/
├── README.md        # Dominio, modelo elegido y conclusiones
├── intentos.csv     # Todos los intentos de las dos búsquedas
└── busqueda.ipynb   # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 21](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 21 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 27/12/2026
