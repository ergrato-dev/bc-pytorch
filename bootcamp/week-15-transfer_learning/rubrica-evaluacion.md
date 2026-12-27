# 📊 Rúbrica de Evaluación - Semana 15

> Transfer Learning

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Clasificador con Transfer Learning |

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
| **Excelente** | 90-100% | Justifica la estrategia con una curva de datos, detecta comparaciones tramposas y explica los límites del modelo base |
| **Bueno** | 80-89% | Extrae características, congela correctamente y compara contra líneas base |
| **Suficiente** | 70-79% | Carga un modelo entrenado y reemplaza su cabeza |
| **Insuficiente** | <70% | Usa transformaciones equivocadas o no distingue qué partes se entrenan |

### Preguntas de sustentación

1. ¿Qué aprendió la red en ImageNet que le sirve a tu dominio?
2. ¿Por qué usas la media de ImageNet y no la de tus fotos?
3. ¿Cuántos parámetros entrenaste? ¿Y cuántos tiene el modelo?
4. ¿Qué cambia en BatchNorm si olvidas `eval()` en el cuerpo?
5. ¿Cuántas fotos más necesitarías? Responde con tu curva.

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Usar un Modelo Entrenado

- [ ] Transformaciones a mano
- [ ] Predecir
- [ ] El efecto de una mala preparación
- [ ] Repetir siempre lo mismo

### Práctica 2: Extraer Características

- [ ] Quitar la cabeza
- [ ] Una sola pasada
- [ ] Sonda lineal
- [ ] Vecino más cercano

### Práctica 3: Cambiar la Cabeza

- [ ] Congelar y reemplazar
- [ ] BatchNorm se mueve
- [ ] Entrenar solo la cabeza
- [ ] Guardar solo lo nuevo

### Práctica 4: Aprender con Pocos Datos

- [ ] Dos cuerpos
- [ ] Comparar los cuerpos
- [ ] Curva de datos
- [ ] Buscar fotos repetidas

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Modelo base | 10 |
| R2: Características y sonda | 20 |
| R3: Modelo completo | 15 |
| R4: Comparación | 15 |
| R5: Conclusión | 10 |
| O1: Dos modelos base | 10 |
| O2: Buscador de imágenes | 10 |
| O3: Otra capa | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | El modelo predice desde un archivo de imagen y el cuerpo no cambia al entrenar |
| **Comparación** | 30% | Líneas base justas, varias muestras y sin fotos repetidas entre partes |
| **Análisis** | 15% | La curva de datos y los errores llevan a una conclusión |
| **Documentación** | 15% | README con licencia, origen de los pesos y límites |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 15 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
