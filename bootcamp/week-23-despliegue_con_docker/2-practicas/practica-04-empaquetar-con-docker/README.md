# 🏋️ Práctica 04: Empaquetar con Docker

## 🎯 Objetivo

Construir la imagen del servicio, arrancarla y probarla desde fuera.

## ⏱️ Duración Estimada

**30 minutos**, más la primera descarga de imágenes.

## 📦 Archivos de `starter/`

| Archivo | Qué hace |
|---|---|
| `exportar.py` | Entrena y crea `modelo.onnx` |
| `app.py` | La API de la práctica 3 |
| `pyproject.toml`, `uv.lock` | Dependencias del servicio, sin PyTorch |
| `Dockerfile` | **Lo completas tú** |
| `compose.yml` | Arranca la API y el programa de prueba |
| `probar.py` | Prueba el servicio desde fuera |

Todos los comandos se corren en la terminal de tu equipo, no en Jupyter. Cada bloque parte de la raíz del repositorio.

## 📚 Ejercicios

### Ejercicio 1: Crear el modelo

El modelo se entrena en el entorno de la semana, que sí tiene PyTorch:

```bash
cd bootcamp/week-23-despliegue_con_docker
docker compose run --rm --build jupyter uv run python 2-practicas/practica-04-empaquetar-con-docker/starter/exportar.py
```

- [ ] Existe `starter/modelo.onnx` y pesa menos de 20 KB

Git ignora ese archivo: los modelos se vuelven a crear, no se suben al repositorio.

### Ejercicio 2: Completar el Dockerfile

Abre `starter/Dockerfile`. Lee cada `TODO`, di para qué sirve y descomenta sus líneas. Después construye:

```bash
cd bootcamp/week-23-despliegue_con_docker/2-practicas/practica-04-empaquetar-con-docker/starter
docker compose build
docker image ls devoluciones
```

- [ ] La construcción termina sin errores
- [ ] La imagen ocupa menos de 500 MB en disco

### Ejercicio 3: Arrancar y probar

`--wait` espera a que `HEALTHCHECK` dé el servicio por sano:

```bash
cd bootcamp/week-23-despliegue_con_docker/2-practicas/practica-04-empaquetar-con-docker/starter
docker compose up -d --wait
docker compose run --rm probar
```

- [ ] Aparecen tres ✅ y la latencia

Abre `http://localhost:8000/docs` y envía un pedido a mano.

### Ejercicio 4: Revisar como quien lo recibe

Predice cada respuesta antes de correr:

```bash
cd bootcamp/week-23-despliegue_con_docker/2-practicas/practica-04-empaquetar-con-docker/starter
docker compose exec api id -u
docker compose exec api ls /srv
docker compose exec api python -c "import torch"
docker compose exec api touch /srv/prueba
```

- [ ] El usuario es 10001, no 0
- [ ] En `/srv` solo están `app.py` y `modelo.onnx`
- [ ] `torch` no existe en la imagen y nadie puede escribir en ella: los dos últimos comandos **deben** fallar

Al terminar, detén el servicio:

```bash
cd bootcamp/week-23-despliegue_con_docker/2-practicas/practica-04-empaquetar-con-docker/starter
docker compose down
```

## ✅ Criterios de Éxito

- [ ] `probar.py` termina sin errores
- [ ] Puedes explicar cada línea del `Dockerfile`
- [ ] Intentaste el reto final

## 🎉 Reto

Cambia `VERSION` a `"1.1.0"` en `exportar.py` y la etiqueta en `compose.yml`. Publica esa versión y después **vuelve a la 1.0.0 sin construir nada**. ¿Qué dice `/salud` en cada momento?

## 💡 Tip

Si el servicio no llega a estar sano, empieza por `docker compose logs api`.

## 🔗 Recursos

- [Teoría: La Imagen del Servicio](../../1-teoria/04-docker.md)
- [Teoría: Medir, Versionar y Vigilar](../../1-teoria/05-operar.md)

---

[⬅️ Práctica Anterior](../practica-03-una-api/README.md) | [🏠 Volver a Prácticas](../README.md) | [➡️ Proyecto](../../3-proyecto/README.md)
