# La Imagen del Servicio

> El mismo entorno en tu equipo y en el servidor.

---

## "En mi equipo funciona"

El servicio necesita la versión correcta de Python, de cada biblioteca, el código y el modelo. Una **imagen** los empaqueta juntos. Un **contenedor** es esa imagen en marcha.

Llevas todo el bootcamp usando una imagen para estudiar. Esa trae Jupyter y PyTorch. La de un servicio debe traer **solo lo que usa**.

## Dos etapas

![Una etapa instala, la otra se publica](../0-assets/04-etapas.svg)

```dockerfile
FROM python:3.13.18-slim AS dependencias
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv
ENV UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
WORKDIR /srv
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-cache

FROM python:3.13.18-slim
ENV PATH=/srv/.venv/bin:$PATH PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
ENV ORT_DISABLE_TELEMETRY=1
WORKDIR /srv
COPY --from=dependencias /srv/.venv /srv/.venv
COPY app.py modelo.onnx ./
RUN useradd --uid 10001 --no-create-home servicio
USER servicio
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

La primera etapa instala. La segunda copia el resultado y es la única que se publica: `uv` se queda atrás.

## El orden ahorra tiempo

Docker reutiliza cada paso si nada cambió hasta ahí. Las dependencias cambian poco y el código mucho: por eso `app.py` se copia al final. Al editarlo, la construcción tarda segundos y no vuelve a instalar nada.

## Cuánto pesa

El mismo servicio, construido de dos formas:

| Imagen | En disco | Para descargar |
|---|:---:|:---:|
| Con ONNX Runtime | 371 MB | 91 MB |
| Agregando PyTorch para CPU | 1420 MB | 307 MB |

Menos peso es menos espera al publicar, y menos paquetes son menos fallos de seguridad que vigilar.

## Lo que no se negocia

- **Versiones exactas**: la imagen base con su número y las bibliotecas con `uv.lock`. Con `latest`, la misma receta da resultados distintos.
- **Usuario sin privilegios** (`USER`): si alguien entra al servicio, no entra como administrador.
- **`.dockerignore`**: excluye todo (`*`) y permite archivo por archivo. Así no se cuelan datos ni claves.
- **Nada de avisos a terceros**: ONNX Runtime envía datos de uso a Microsoft por defecto. `ORT_DISABLE_TELEMETRY=1` lo apaga. Revisa siempre qué envían las bibliotecas que despliegas.
- **Ninguna clave en la imagen**: cualquiera que la descargue puede leerla, aunque la borres en un paso posterior.

## ¿Está sano?

Que el proceso exista no significa que responda. `HEALTHCHECK` lo pregunta cada pocos segundos:

```dockerfile
HEALTHCHECK --interval=5s --timeout=3s --start-period=20s \
    CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/salud', timeout=2)"]
```

`docker compose ps` muestra `healthy` cuando pasa. Otros servicios pueden esperar a ese estado antes de arrancar.

## El error más común

```
--host 127.0.0.1    # ❌ dentro del contenedor, solo se escucha a sí mismo
--host 0.0.0.0      # ✅ acepta conexiones de fuera del contenedor
```

Quién puede llegar lo decide el puerto que publicas: `127.0.0.1:8000:8000` lo deja solo para tu equipo.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Explicar para qué sirven las dos etapas
- [ ] Ordenar los pasos para aprovechar la caché
- [ ] Justificar el usuario sin privilegios y las versiones exactas
- [ ] Diferenciar un proceso vivo de un servicio sano

---

[➡️ Siguiente: Medir, Versionar y Vigilar](05-operar.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-23](../README.md)
