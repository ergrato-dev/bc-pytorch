# 🚀 Proyecto Semana 17: Pronóstico de Series

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Pronosticar una serie de tu dominio con una red recurrente y demostrar si supera a líneas base simples.

## 🧭 Tu dominio

Los ejemplos usan las ventas de una tienda, que no se asigna a nadie. Usa el **dominio que te asignó el instructor** y elige una cantidad que se mida en el tiempo, por día u hora. Sirven datos abiertos (anota fuente y licencia) o una serie generada con código, con un patrón repetido, una tendencia y ruido. No uses datos que identifiquen a personas.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Serie (10 pts)

- [ ] 700 pasos o más, con fecha, y al menos una variable adicional
- [ ] Gráfico de la serie completa y de un tramo corto
- [ ] Por cada variable: si se conoce al momento de predecir

#### R2: Ventanas sin fugas (20 pts)

```
X, y, dia = ventanas(serie, pasos=28)    # [N, 28, C], [N], [N]
```

- [ ] División por fecha 70/15/15, sin mezclar
- [ ] Escalado calculado solo con entrenamiento
- [ ] Pruebas: el objetivo es el paso siguiente a la ventana, y ninguna parte se solapa con otra en sus objetivos

#### R3: Modelo recurrente (15 pts)

- [ ] GRU o LSTM con `batch_first=True` y capa final
- [ ] Recorte del gradiente y parada temprana
- [ ] Largo de la ventana elegido en validación entre 3 valores

#### R4: Comparación (15 pts)

- [ ] Igual que el paso anterior, igual que el ciclo anterior y regresión lineal sobre la ventana
- [ ] RNN, GRU y LSTM con 3 semillas: media y desviación
- [ ] MAE en la unidad original

#### R5: Análisis (10 pts)

- [ ] Resultado en prueba, medido una sola vez
- [ ] Gráfico de real contra pronóstico y los 5 errores más grandes, con una explicación
- [ ] ¿Usarías la red o una línea base? Justifica con el costo de equivocarse

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: pronostica 7 pasos con la forma directa y la recursiva, y grafica el error por horizonte.
- **O2 (10 pts)**: entrega un rango en vez de un número, con cuantiles o con varias semillas, y mide cuántas veces contiene el valor real.
- **O3 (10 pts)**: crea una variante donde la señal útil esté a 60 pasos y compara el sesgo de olvido por defecto con uno abierto.

## 🚀 Plan de Trabajo (3 horas)

1. Serie y gráficos (30 min)
2. Ventanas y pruebas (35 min)
3. Líneas base (20 min)
4. Modelo y comparación (60 min)
5. Análisis y README (35 min)

## 💡 Tips

- Calcula las líneas base antes de entrenar. Te ahorran horas.
- Si el pronóstico parece la serie real corrida un paso, el modelo aprendió a copiar el último valor.
- Un resultado demasiado bueno suele ser una fuga: revisa las variables que conoces por adelantado.
- Que la regresión lineal gane es un resultado válido.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-17/
├── README.md                # Dominio, fuente de los datos y conclusiones
├── serie.csv                # Datos, o el código que los genera
└── pronostico_series.ipynb  # Tu solución, ejecutada de inicio a fin
```

- **Formato**: ZIP o repositorio Git
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 17](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 17 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
