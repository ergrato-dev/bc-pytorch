# 🚀 Proyecto Semana 22: Auditoría de un Modelo

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Averiguar en qué se apoya uno de tus modelos, demostrar que la explicación es confiable y buscar un atajo.

## 🧭 Tu dominio

Los ejemplos usan pedidos y comentarios de una tienda, que no se asignan a nadie. Usa el **dominio que te asignó el instructor** y elige un modelo **tuyo** de las semanas 11 a 21, con su misma división de datos.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Modelo e hipótesis (10 pts)

- [ ] El modelo elegido, su métrica en validación y la de una línea base
- [ ] Tres hipótesis sobre en qué se apoya, escritas **antes** de explicar nada
- [ ] Para cada una, qué resultado la desmentiría

#### R2: Dos explicaciones (20 pts)

- [ ] Una **global**: permutación por columnas, o borrado o mapas resumidos sobre todos los ejemplos
- [ ] Una **local** para 4 casos: 2 aciertos y 2 errores; si hay menos de 2 errores, los casos menos seguros
- [ ] Al menos una escrita por ti, sin biblioteca
- [ ] Referencia, capa o marca usada, y por qué

#### R3: Comprobación (20 pts)

```
curva = curva_borrado(modelo, datos, orden)    # métrica al ocultar 0, 1, 2... elementos
```

- [ ] Curva de borrado de la explicación contra el azar, con 100 ejemplos o más (todos los de validación, si tienes menos)
- [ ] El azar, con 5 semillas: media y desviación
- [ ] Parecido entre la explicación de tu modelo y la de uno **sin entrenar**

#### R4: Búsqueda de un atajo (10 pts)

- [ ] Un sospechoso concreto: una columna, una zona o una palabra que no debería importar
- [ ] Un experimento que lo quita o lo cambia, y la métrica antes y después

#### R5: Informe (10 pts)

- [ ] Una página para alguien que no programa: en qué se apoya el modelo y cuándo no confiar en él
- [ ] El resultado de cada hipótesis
- [ ] Qué **no** se puede concluir

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: planta un atajo en una copia de los datos, reentrena y muestra si tu explicación lo encuentra.
- **O2 (10 pts)**: compara tu método con otro de captum en la misma curva de borrado.
- **O3 (10 pts)**: corrige un problema que hayas encontrado y repite todas las medidas.

## 🚀 Plan de Trabajo (3 horas)

1. Modelo e hipótesis (25 min)
2. Dos explicaciones (55 min)
3. Comprobación (45 min)
4. Atajo (25 min)
5. Informe y README (30 min)

## 💡 Tips

- Pon el modelo en `eval()` antes de explicar.
- No borres las hipótesis que fallaron: valen los mismos puntos.
- No encontrar un atajo es un resultado válido si el experimento está bien hecho.
- Si la explicación no le gana al azar, dilo. Es un hallazgo sobre el método.
- Los casos se eligen con una regla, como los 2 errores más seguros, no porque el dibujo quede bien.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-22/
├── README.md         # Dominio, modelo elegido y cómo ejecutarlo
├── USO-IA.md         # Declaración de uso de IA
├── informe.md        # Una página, sin código
└── auditoria.ipynb   # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 22](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 22 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 30/12/2026
