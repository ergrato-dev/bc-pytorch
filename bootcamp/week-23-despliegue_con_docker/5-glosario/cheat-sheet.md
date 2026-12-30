# 📋 Cheat Sheet - Semana 23: Despliegue con Docker

## Exportar

```python
torch.onnx.export(
    modelo.eval(), (torch.zeros(2, 4),), "modelo.onnx",
    input_names=["pedidos"], output_names=["probabilidad"],
    dynamic_shapes={"x": {0: torch.export.Dim("lote")}},    # "x": argumento de forward
    external_data=False,
)
```

## Usar

```python
sesion = ort.InferenceSession("modelo.onnx", providers=["CPUExecutionProvider"])
salida, = sesion.run(None, {"pedidos": entrada})    # entrada: float32
```

## API

```python
class Pedido(BaseModel):
    model_config = ConfigDict(extra="forbid")
    precio: float = Field(gt=0, le=1000)
```

200 bien · 422 datos inválidos · 500 falló el servicio

## Docker

| Quiero | Comando |
|---|---|
| Construir | `docker compose build` |
| Arrancar y esperar a que esté sano | `docker compose up -d --wait` |
| Ver qué pasó | `docker compose logs api` |
| Ver el estado | `docker compose ps` |
| Ver el tamaño | `docker image ls devoluciones` |
| Detener | `docker compose down` |

## Antes de entregar

1. ¿La preparación viaja con el modelo?
2. ¿Responde lo mismo que PyTorch?
3. ¿Rechaza lo inválido?
4. ¿Versiones exactas y usuario sin privilegios?
5. ¿Arranca en una carpeta nueva?

## Recuerda

Mide desde fuera, como lo vive quien usa el servicio.

---

[⬅️ Volver a Week-23](../README.md) | [📖 Glosario](glosario.md)
