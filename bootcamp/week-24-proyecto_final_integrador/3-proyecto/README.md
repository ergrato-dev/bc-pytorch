# 🚀 Proyecto Final: De la Pregunta al Servicio

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Llevar un problema de tu dominio desde la decisión hasta un servicio que otra persona puede arrancar, repetir y discutir.

## 🧭 Tu dominio

Los ejemplos usan pedidos de una tienda, que no se asignan a nadie. Usa el **dominio que te asignó el instructor**.

Parte de un modelo y unos datos **tuyos** de las semanas 11 a 22 y del servicio de la semana 23. No se califica el tamaño ni la exactitud del modelo: se califica que tus decisiones se puedan comprobar.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Plan (10 pts)

- [ ] `PLAN.md`, de una página, escrito **antes** de entrenar
- [ ] Qué decisión cambia con la predicción y quién la toma
- [ ] Métrica, línea base y mejora mínima, con su porqué
- [ ] Una lista de lo que queda fuera

#### R2: Datos sin fugas (10 pts)

- [ ] Origen de los datos, fecha y licencia. Si son simulados, se dice
- [ ] Entrenamiento, validación y prueba, repartidos por la unidad correcta: persona, objeto, fecha o fila
- [ ] Un control que falla si hay elementos compartidos entre las partes
- [ ] Cada columna existe en el momento de decidir; la preparación se calcula solo con entrenamiento

#### R3: Línea base y experimentos (20 pts)

- [ ] Una línea base sencilla, medida en validación
- [ ] Al menos 2 configuraciones en PyTorch, con 3 semillas cada una
- [ ] `experimentos.csv`, creado por `entrenar.py`, con configuración, semilla y resultado
- [ ] El modelo se elige en validación, con una regla escrita en el plan

#### R4: Examen final (15 pts)

- [ ] `evaluar.py` compara el modelo elegido y la línea base en los mismos datos de prueba
- [ ] Un intervalo del 95% para la diferencia
- [ ] Resultados de al menos 2 grupos, con su cantidad de datos
- [ ] 3 errores revisados uno por uno
- [ ] Dices si cumple el criterio del plan. **No cumplirlo no quita puntos**

#### R5: Servicio y ficha (15 pts)

- [ ] El modelo elegido funciona en tu servicio de la semana 23 y pasa `probar.py`
- [ ] `FICHA.md`, de una página: uso, datos, resultado, grupos, límites y versión
- [ ] El README repite todo el proyecto con comandos, desde una carpeta nueva

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: audita el modelo con dos métodos de la [semana 22](../../week-22-interpretabilidad_y_visualizacion/README.md) y di qué cambiaría en tu decisión.
- **O2 (10 pts)**: busca hiperparámetros como en la [semana 21](../../week-21-optimizacion_hiperparametros/README.md) y compara con tu elección a mano, en validación y con el mismo número de entrenamientos.
- **O3 (10 pts)**: cambia las entradas de prueba de 3 formas que podrían ocurrir en la realidad y mide cuánto empeora el resultado.

## 🚀 Plan de Trabajo (4 horas)

1. Plan (30 min)
2. Datos y particiones (40 min)
3. Línea base y experimentos (60 min)
4. Examen final (40 min)
5. Servicio (40 min)
6. Ficha, README y ensayo (30 min)

## 💡 Tips

- Parte de los archivos de `starter/`. Las [prácticas](../2-practicas/README.md) recorren los mismos pasos.
- Termina primero una versión mínima de punta a punta. Mejora después.
- Haz un *commit* de `PLAN.md` antes de entrenar: la fecha demuestra que fue primero. Si entregas un ZIP, escribe la fecha en el archivo.
- Si ya abriste la prueba de ese proyecto, deja de ser nueva. Consigue datos nuevos o, si no puedes, reparte otra vez con otra semilla y dilo en la ficha.
- Si no conoces los costos reales, escribe un supuesto y prueba qué pasa si es la mitad o el doble.
- Si tu modelo no se puede exportar a ONNX, sírvelo con PyTorch, como permite la semana 23.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 🎤 Sustentación (10 minutos)

| Minutos | Qué muestras |
|:---:|---|
| 1 | La decisión y quién la toma |
| 2 | El servicio funcionando con un ejemplo |
| 2 | El resultado frente a la línea base, con su intervalo |
| 1 | Un error y un límite |
| 4 | Preguntas y un cambio pequeño en vivo |

No necesitas diapositivas.

## 📦 Entrega

```
apellido-nombre-week-24/
├── README.md           # Dominio y comandos para repetir todo
├── USO-IA.md           # Declaración de uso de IA
├── PLAN.md
├── FICHA.md
├── datos.py            # Carga, limpia, reparte y revisa
├── entrenar.py         # Línea base y experimentos; guarda el modelo elegido
├── evaluar.py          # Examen final
├── experimentos.csv
├── pyproject.toml
├── uv.lock
└── servicio/           # Tu carpeta de la semana 23, con el modelo nuevo
```

- **Formato**: ZIP o repositorio Git
- **Datos**: incluye el archivo si es pequeño y la licencia lo permite. Si no, explica cómo obtenerlo
- **Fecha límite**: domingo 23:59

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 24](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 24 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 30/12/2026
