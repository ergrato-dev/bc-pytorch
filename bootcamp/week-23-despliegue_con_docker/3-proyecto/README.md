# 🚀 Proyecto Semana 23: Tu Modelo como Servicio

> **🎯 ÚNICO ENTREGABLE OBLIGATORIO**: este proyecto es el único entregable para aprobar la semana.

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Convertir uno de tus modelos en un servicio que otra persona arranca con un comando y usa sin ver tu código.

## 🧭 Tu dominio

Los ejemplos usan pedidos de una tienda, que no se asignan a nadie. Usa el **dominio que te asignó el instructor** y un modelo **tuyo** de las semanas 11 a 22. Lo más directo es uno que reciba columnas de una tabla. El modelo no se califica por su exactitud: puede ser pequeño.

## ✅ Requisitos

### Obligatorios (70 puntos)

#### R1: Modelo exportado (15 pts)

- [ ] `exportar.py` crea `modelo.onnx` de principio a fin
- [ ] La preparación viaja con el modelo: media y desviación adentro; vocabularios y nombres de clases en sus datos
- [ ] Versión escrita en el archivo
- [ ] Diferencia con PyTorch menor que `1e-5` en 100 ejemplos o más y con 3 tamaños de lote

#### R2: API con contrato (20 pts)

```
GET  /salud      -> {"estado": "ok", "version": "1.0.0"}
POST /predecir   -> {"clase": ..., "probabilidad": ..., "version": "1.0.0"}
```

- [ ] El modelo se carga una sola vez, al arrancar
- [ ] Cada campo tiene tipo y límites, sacados de tus datos de entrenamiento
- [ ] Una entrada inválida o un campo desconocido recibe 422
- [ ] Sabes qué hace con una categoría que nunca vio, y lo decidiste tú

#### R3: Imagen (20 pts)

- [ ] Dos etapas, versión exacta de la imagen base y `uv sync --locked`
- [ ] Solo entra lo necesario: sin datos, notebooks ni PyTorch. Si tu modelo no se puede exportar, justifica PyTorch
- [ ] Usuario sin privilegios y `HEALTHCHECK`
- [ ] `docker compose up -d --wait` termina con el servicio sano

#### R4: Pruebas desde fuera (10 pts)

- [ ] `probar.py` compara 5 ejemplos con la respuesta del modelo original
- [ ] Envía al menos 3 entradas inválidas distintas
- [ ] Mide p50 y p95 con 200 peticiones o más

#### R5: Informe (5 pts)

- [ ] En el README: tamaño de la imagen, latencia y un ejemplo de petición con su respuesta
- [ ] Tres razones por las que este servicio aún no se puede publicar en internet

### Opcionales (30 puntos) 🌟

- **O1 (10 pts)**: una ruta que recibe hasta 100 ejemplos y llama al modelo una vez. Compara su tiempo con 100 peticiones sueltas.
- **O2 (10 pts)**: registra un resumen de las entradas, sin datos personales, y avisa cuando una columna se aleja del entrenamiento. Muéstralo con entradas cambiadas a propósito.
- **O3 (10 pts)**: publica la versión 1.1.0 y vuelve a la 1.0.0 sin construir nada. Muestra `/salud` en cada paso.

## 🚀 Plan de Trabajo (3 horas)

1. Modelo exportado (45 min)
2. API con contrato (45 min)
3. Imagen (40 min)
4. Pruebas desde fuera (30 min)
5. README e informe (20 min)

## 💡 Tips

- Parte de los archivos de `starter/`. De la [práctica 4](../2-practicas/practica-04-empaquetar-con-docker/README.md) reutiliza `pyproject.toml`, `uv.lock`, `.dockerignore`, `compose.yml` y tu `Dockerfile`: cámbiales el nombre del servicio y prepárate para explicar cada línea.
- `exportar.py` corre en el entorno de la semana, que tiene PyTorch. `app.py` corre en la imagen, que no lo tiene.
- Haz que funcione sin Docker antes de empaquetar: `TestClient` te muestra los errores más rápido.
- Prueba tu entrega en una carpeta nueva, solo con los comandos del README.

---

## 📊 Evaluación

Los requisitos obligatorios suman 70 puntos y los opcionales 30. La calidad del producto se valora con la [rúbrica](../rubrica-evaluacion.md).

## 📦 Entrega

```
apellido-nombre-week-23/
├── README.md         # Dominio, comandos, ejemplo e informe
├── USO-IA.md         # Declaración de uso de IA
├── exportar.py       # Crea modelo.onnx
├── modelo.onnx       # Inclúyelo si entregas un ZIP
├── app.py
├── probar.py
├── pyproject.toml
├── uv.lock
├── Dockerfile
├── .dockerignore
└── compose.yml
```

- **Formato**: ZIP o repositorio Git. En un repositorio, el README explica cómo crear `modelo.onnx`
- **Fecha límite**: domingo 23:59
- En la revisión explicas tu código y haces un cambio pequeño en vivo.

---

[⬅️ Prácticas](../2-practicas/README.md) | [🏠 Week 23](../README.md) | [Rúbrica](../rubrica-evaluacion.md)

---

_Week 23 | Bootcamp PyTorch Zero to Hero_

**Última actualización**: 30/12/2026
