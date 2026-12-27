# 🚀 Proyecto Semana 19: Un Modelo de Lenguaje Pequeño

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Escribir y entrenar un Transformer que genere textos cortos de tu dominio, y medir qué tan buenos son.

## 🧭 Tu dominio

Los ejemplos usan comentarios de una tienda, que no se asigna a nadie. Parte del corpus de la **semana 18** y amplíalo: un modelo de lenguaje necesita más texto que un clasificador. Sirven textos abiertos (anota fuente y licencia), propios o generados con reglas. No uses textos que identifiquen a personas.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Corpus y tokenizador (15 pts)

- [ ] 60.000 caracteres o más, con textos sin repetir
- [ ] Textos completos separados para validación (10% o más)
- [ ] Codificar y decodificar recupera el texto exacto

#### R2: Transformer propio (25 pts)

```
puntajes = modelo(ids)    # [N, T] -> [N, T, vocabulario]
```

- [ ] Bloque con atención causal de varias cabezas, red, norma previa y atajos, sin usar `nn.TransformerEncoder`
- [ ] Prueba: cambiar símbolos futuros no altera las predicciones anteriores
- [ ] Prueba: la pérdida inicial está cerca de `ln(V)`

#### R3: Entrenamiento (10 pts)

- [ ] Calentamiento de la tasa y recorte del gradiente
- [ ] Curvas de entrenamiento y validación
- [ ] Perplejidad en validación, comparada con bigramas

#### R4: Generación (10 pts)

- [ ] Muestras con 3 temperaturas y la misma semilla
- [ ] En 100 textos: válidos según 2 reglas de tu dominio, copiados de entrenamiento y distintos

#### R5: Análisis (10 pts)

- [ ] Una regla que el modelo aprendió y una que no, con evidencia
- [ ] Un uso razonable de estos textos y uno que sería engañoso

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: usa subpalabras con tu propio BPE y compara el texto generado con el de caracteres.
- **O2 (10 pts)**: compara 1, 2 y 4 bloques: perplejidad, parámetros y tiempo.
- **O3 (10 pts)**: muestra el mapa de atención de una cabeza y encuentra una que mire algo reconocible.

## 🚀 Plan de Trabajo (3 horas)

1. Corpus y tokenizador (40 min)
2. Modelo y pruebas (50 min)
3. Entrenamiento y línea base (35 min)
4. Generación y medidas (30 min)
5. Análisis y README (25 min)

## 💡 Tips

- Empieza con 2 bloques, dimensión 64 y contexto 64. Si funciona, crece.
- Si la pérdida baja casi a 0, revisa la máscara causal y el corrimiento antes de celebrar.
- Si validación sube mientras entrenamiento baja, está memorizando: más texto, Dropout o un modelo más pequeño.
- Si tus textos son largos, las reglas pueden ser simples: empieza con mayúscula, usa palabras del vocabulario, cierra los paréntesis.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-19/
├── README.md             # Dominio, origen de los textos y conclusiones
├── corpus.txt            # Textos, o el código que los genera
└── modelo_lenguaje.ipynb # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 19](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 19 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
