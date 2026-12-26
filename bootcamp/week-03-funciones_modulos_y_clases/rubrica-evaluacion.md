# 📊 Rúbrica de Evaluación - Semana 03

> Funciones, Módulos y Clases

| Evidencia | Peso | Cómo se demuestra |
|---|:---:|---|
| 🧠 Conocimiento | 30% | Notebook de teoría ejecutado y preguntas de sustentación |
| 💪 Desempeño | 40% | Las 4 prácticas guiadas |
| 📦 Producto | 30% | Proyecto: Catálogo con Clases |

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
| **Excelente** | 90-100% | Justifica herencia, composición o función según el problema. Explica closures, `super()` y métodos especiales con ejemplos propios |
| **Bueno** | 80-89% | Usa argumentos por nombre, clases y herencia sin errores. Detecta valores por defecto mutables |
| **Suficiente** | 70-79% | Define funciones y clases simples. Distingue clase e instancia |
| **Insuficiente** | <70% | Confunde clase con instancia o no puede explicar `self` |

### Preguntas de sustentación

1. ¿Cuándo se crea el valor por defecto de un parámetro?
2. ¿Qué recibe `self` en `objeto.metodo()`?
3. ¿Qué se rompe si una subclase no llama a `super().__init__()`?
4. ¿Por qué `if __name__ == "__main__"` protege el código al importar?
5. ¿Tu `Secuencia` usa herencia, composición o ambas?

---

## 2. 💪 Desempeño (40%)

Cada práctica vale 25% de esta evidencia.

### Práctica 1: Funciones y Argumentos

- [ ] Función con valor por defecto y argumento solo por nombre
- [ ] `*args` para una cantidad variable de valores
- [ ] Corregir un valor por defecto mutable
- [ ] Ordenar registros con `key`

### Práctica 2: Módulos y Documentación

- [ ] Escribir un módulo desde el notebook
- [ ] Importarlo y leer su documentación
- [ ] Comparar importar con ejecutar
- [ ] Resolver un conteo con la biblioteca estándar

### Práctica 3: Clases y Métodos Especiales

- [ ] Clase con estado propio por instancia
- [ ] Propiedad calculada
- [ ] Métodos `__len__`, `__getitem__` y `__repr__`
- [ ] Dataclass con validación

### Práctica 4: Herencia y Composición

- [ ] Clase base con un contrato
- [ ] Dos subclases
- [ ] Uso de `super().__init__()`
- [ ] Secuencia que compone pasos

---

## 3. 📦 Producto (30%)

### Requisitos funcionales

| Requisito | Puntos |
|---|:---:|
| R1: Clase del elemento | 15 |
| R2: Catálogo como colección | 20 |
| R3: Pasos con herencia | 20 |
| R4: Secuencia por composición | 15 |
| O1: Módulo `catalogo.py` importable | 10 |
| O2: Guardar y cargar JSON | 10 |
| O3: Paso nuevo, propio de tu dominio | 10 |

### Calidad

| Criterio | Peso | Descripción |
|---|:---:|---|
| **Funcionalidad** | 40% | Cumple los contratos y maneja casos límite |
| **Diseño** | 30% | Responsabilidades claras, sin código duplicado |
| **Código limpio** | 15% | Type hints, docstrings y PEP 8 |
| **Documentación** | 15% | README con ejecución y conclusiones |

Los requisitos definen el puntaje base; la calidad decide el nivel dentro de cada rango. Un proyecto que no usa el dominio asignado, o que no se puede sustentar, no se aprueba.

---

## 🎯 Fórmula de Calificación

```
Nota Final = (Conocimiento × 0.30) + (Desempeño × 0.40) + (Producto × 0.30)
```

---

_Week 03 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 26/12/2026
