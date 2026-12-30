# Una API para el Modelo

> Un contrato claro: qué entra, qué sale y qué se rechaza.

---

## Un contrato

Una **API** deja que otro programa use tu modelo sin saber que existe PyTorch. Envía un pedido en JSON y recibe una probabilidad.

![El recorrido de una petición](../0-assets/03-peticion.svg)

## Dos rutas bastan

| Ruta | Para qué |
|---|---|
| `GET /salud` | Saber si el servicio está listo y con qué versión |
| `POST /predecir` | Enviar un pedido y recibir la probabilidad |

## Describe lo que aceptas

Un modelo responde a **cualquier** número. Con un envío de −3 días también da una probabilidad, y parece normal. Quien debe rechazarlo es la API:

```python
class Pedido(BaseModel):
    model_config = ConfigDict(extra="forbid")

    dias_envio: int = Field(ge=1, le=15)
    descuento: float = Field(ge=0, le=50, description="Porcentaje")
    precio: float = Field(gt=0, le=1000)
    cliente_nuevo: bool
```

Los límites salen de los datos de entrenamiento: fuera de ellos, el modelo adivina. `extra="forbid"` rechaza campos desconocidos, que casi siempre son un nombre mal escrito.

## Predecir

```python
@app.post("/predecir")
def predecir(pedido: Pedido) -> Respuesta:
    fila = [pedido.dias_envio, pedido.descuento, pedido.precio, pedido.cliente_nuevo]
    entrada = np.array([fila], dtype=np.float32)
    probabilidad, = sesion.run(["probabilidad"], {"pedidos": entrada})
    return Respuesta(probabilidad=float(probabilidad[0]), version=VERSION)
```

- El orden de `fila` es el del entrenamiento. Escríbelo a mano y pruébalo.
- La sesión se crea **una vez**, al arrancar el programa, no dentro de la función.
- Usa `def` y no `async def`: FastAPI la corre en otro hilo y una predicción lenta no bloquea a las demás.

## Los códigos hablan

| Código | Significa |
|:---:|---|
| 200 | Todo bien |
| 422 | Los datos no cumplen el contrato: lo corrige quien llama |
| 500 | Falló el servicio: lo corriges tú |

FastAPI responde 422 sin que escribas nada, y explica qué campo falló.

## Probar sin abrir un puerto

```python
cliente = TestClient(app)
pedido = {"dias_envio": 14, "descuento": 40, "precio": 50, "cliente_nuevo": True}
cliente.post("/predecir", json=pedido).status_code    # 200
cliente.post("/predecir", json={**pedido, "precio": "caro"}).status_code    # 422
```

Con el servicio corriendo, FastAPI también publica una página de prueba en `/docs`.

## Lo que esta API no tiene

Cualquiera que llegue al puerto puede usarla. Por eso esta semana solo escucha en tu equipo (`127.0.0.1`). Antes de publicarla en internet faltan autenticación, HTTPS y un límite de peticiones.

---

## ✅ Checklist de Verificación

Después de leer esta lección deberías poder:

- [ ] Convertir el rango de los datos en límites
- [ ] Explicar por qué la sesión se carga una vez
- [ ] Distinguir un 422 de un 500
- [ ] Decir qué falta para publicarla en internet

---

[➡️ Siguiente: La Imagen del Servicio](04-docker.md)

[⬅️ Volver al Índice](README.md) | [🏠 Week-23](../README.md)
