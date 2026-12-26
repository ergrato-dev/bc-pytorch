# 🚀 Proyecto Semana 09: Pipeline de Datos del Dominio

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Construir el camino completo desde un CSV imperfecto de tu dominio hasta lotes listos para entrenar. Usarás este pipeline en los proyectos de las semanas 10, 11 y 12.

## 🧭 Tu dominio

Los ejemplos usan una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y un CSV con al menos **1 000 filas**, 3 columnas numéricas, 1 categórica con 4 valores o más y un objetivo de **3 clases o más**. Debe tener faltantes (al menos 3% en una columna) y algunas filas repetidas. Puedes simularlo; en ese caso, el objetivo debe depender de las entradas con una relación no lineal y algo de ruido. Explícalo en el README.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Datos y diccionario (10 pts)

- [ ] CSV guardado y leído desde el notebook
- [ ] Tabla con cada columna: significado, tipo, unidad o valores y faltantes
- [ ] Revisión de columnas que no se conocerían al predecir

#### R2: División sin fugas (15 pts)

- [ ] Duplicados eliminados **antes** de dividir
- [ ] 70/15/15, estratificada y con semilla
- [ ] Una prueba demuestra que no hay filas compartidas
- [ ] Proporción de clases en cada parte

#### R3: Ajuste solo con entrenamiento (15 pts)

`ajustar(tabla_train)` retorna medianas, medias, desviaciones, vocabularios y lista de clases.

- [ ] Ningún valor se calcula con validación ni prueba
- [ ] Una categoría desconocida recibe el índice 0
- [ ] El ajuste se guarda en un archivo y se vuelve a cargar

#### R4: Dataset propio (20 pts)

```
datos = DatosDominio(tabla_train, ajuste)
numericas, categorias, objetivo = datos[0]
```

- [ ] Hereda de `Dataset`; numéricas en `float32`, categorías y objetivo en `int64`
- [ ] Los faltantes se rellenan y no queda ningún `nan`
- [ ] Rechaza con `ValueError` una tabla sin las columnas esperadas
- [ ] La misma clase sirve para las tres partes

#### R5: DataLoaders (10 pts)

- [ ] `crear_cargadores(...)` retorna los tres; solo entrenamiento se mezcla
- [ ] Mismo orden de lotes con la misma semilla
- [ ] Un modelo pequeño entrena una época con ellos sin errores

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: introduce una fuga a propósito, mide cuánto mejora la validación y explica por qué ese número engaña.
- **O2 (10 pts)**: compara 3 tamaños de lote con las mismas épocas: pasos, tiempo y pérdida de validación.
- **O3 (10 pts)**: mueve el código a `datos.py`, impórtalo desde el notebook y agrega pruebas con `assert`.

## 🚀 Plan de Trabajo (3 horas)

1. CSV y diccionario (35 min)
2. Limpieza y división (35 min)
3. Ajuste (35 min)
4. Dataset (45 min)
5. DataLoaders, pruebas y README (30 min)

## 💡 Tips

- Devuelve numéricas y categorías por separado: en la semana 11 las categorías irán a un embedding.
- Prueba el dataset con una tabla de 3 filas que puedas revisar a mano.
- Escribe el orden de las clases tú mismo si tienen un orden natural.
- Guarda el CSV y el ajuste: los necesitarás las próximas tres semanas.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-09/
├── README.md             # Dominio, cómo ejecutar y conclusiones
└── pipeline_datos.ipynb  # Tu solución, ejecutada de inicio a fin
```

Incluye también el CSV si pesa menos de 5 MB.

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 09](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 09 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
