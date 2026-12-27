# 📊 Rúbrica de Evaluación - Semana 20

> Fine-tuning de Transformers con Hugging Face

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Fine-tuning sobre tu Corpus |

**Mínimo para aprobar**: 70% en cada evidencia.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 1. 🧠 Conocimiento (30%)

| Nivel | Rango | Criterios |
|---|:---:|---|
| **Excelente** | 90-100% | Justifica modelo, resumen, capas y tasas, y elige con datos aunque gane lo más simple |
| **Bueno** | 80-89% | Ajusta el modelo con capas congeladas y lo compara con la sonda en la misma división |
| **Suficiente** | 70-79% | Obtiene vectores correctos y entrena una sonda |
| **Insuficiente** | <70% | Mezcla tokenizadores, promedia el relleno o no puede explicar qué se entrenó |

### Preguntas de sustentación

1. ¿Por qué elegiste ese modelo? ¿Qué permite su licencia?
2. ¿Qué pasa si no fijas la revisión?
3. ¿Por qué se excluye el relleno al promediar?
4. ¿Por qué el cuerpo y la capa nueva llevan tasas distintas?
5. ¿Cuánto ganó el fine-tuning frente a la sonda? ¿Es más que el ruido entre semillas?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Un Tokenizador Real

- [ ] Subpalabras
- [ ] Un lote
- [ ] ¿Cuánto miden tus textos?
- [ ] Lo que se pierde al cortar

### Práctica 2: Vectores y Sonda

- [ ] Un vector por texto
- [ ] Buscar por significado
- [ ] Sonda contra TF-IDF
- [ ] ¿Con cuántos ejemplos alcanza?

### Práctica 3: Ajustar el Modelo

- [ ] Una capa nueva
- [ ] ¿Qué se entrena?
- [ ] Entrenar
- [ ] ¿De dónde viene el resultado?

### Práctica 4: Guardar y Usar

- [ ] Clases con nombre
- [ ] Ajuste
- [ ] Guardar y cargar sin conexión
- [ ] Usarlo, y ver dónde falla

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Elección del modelo | 10 |
| R2: Preparación | 10 |
| R3: Sonda | 15 |
| R4: Fine-tuning | 20 |
| R5: Decisión y entrega | 15 |
| O1: Buscador | 10 |
| O2: Bloques congelados | 10 |
| O3: Respuesta "no sé" | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | Tokenizador y modelo coinciden, y el entrenamiento es estable |
| **Comparación justa** | 30% | Misma división y métrica para todos, varias semillas y prueba medida una vez |
| **Análisis** | 15% | La decisión considera F1, tiempo, tamaño y mantenimiento |
| **Documentación** | 15% | README, ficha completa con licencia y límites, y carga sin conexión |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 20 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 27/12/2026
