# 📊 Rúbrica de Evaluación - Semana 23

> Despliegue con Docker

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Tu Modelo como Servicio |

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
| **Excelente** | 90-100% | Justifica cada decisión del servicio, sabe qué pasa cuando algo falla y dice qué falta para publicarlo |
| **Bueno** | 80-89% | Explica la exportación, el contrato y las dos etapas de la imagen |
| **Suficiente** | 70-79% | Arranca el servicio y explica el recorrido de una petición |
| **Insuficiente** | <70% | Copia archivos sin saber para qué sirve cada línea |

### Preguntas de sustentación

1. ¿Qué viaja con tu modelo además de los pesos, y qué pasaría si faltara?
2. ¿Cómo demostraste que el modelo exportado responde lo mismo?
3. ¿De dónde salen los límites de tu contrato?
4. ¿Por qué tu Dockerfile tiene dos etapas y en ese orden?
5. Si mañana la versión nueva falla, ¿qué haces?


---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Un Archivo que se Basta

- [ ] La preparación olvidada
- [ ] La preparación adentro
- [ ] La ficha
- [ ] Cargar desde cero

### Práctica 2: Exportar a ONNX

- [ ] Exportar
- [ ] Un lote de cualquier tamaño
- [ ] ¿Responde lo mismo?
- [ ] La versión adentro

### Práctica 3: Una API para el Modelo

- [ ] ¿Sigue vivo?
- [ ] El contrato
- [ ] Predecir
- [ ] Lo que no entiende

### Práctica 4: Empaquetar con Docker

- [ ] Crear el modelo
- [ ] Completar el Dockerfile
- [ ] Arrancar y probar
- [ ] Revisar como quien lo recibe

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Modelo exportado | 15 |
| R2: API con contrato | 20 |
| R3: Imagen | 20 |
| R4: Pruebas desde fuera | 10 |
| R5: Informe | 5 |
| O1: Predicción por lotes | 10 |
| O2: Vigilar las entradas | 10 |
| O3: Segunda versión y vuelta atrás | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | Con los comandos del README, el servicio arranca y pasa sus pruebas en otro equipo |
| **Solidez** | 30% | Rechaza entradas inválidas, usa versiones exactas y corre sin privilegios |
| **Análisis** | 15% | Las decisiones se apoyan en medidas propias: diferencia, tamaño y latencia |
| **Documentación** | 15% | README con comandos completos, un ejemplo de petición y los límites del servicio |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 23 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 30/12/2026
