"""API que predice si un pedido se devolverá. No necesita PyTorch."""

from pathlib import Path

import numpy as np
import onnxruntime as ort
from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, Field

# Se carga una sola vez, al arrancar. Si falta el archivo, el servicio no arranca.
sesion = ort.InferenceSession(Path(__file__).with_name("modelo.onnx"), providers=["CPUExecutionProvider"])
VERSION = sesion.get_modelmeta().custom_metadata_map["version"]

app = FastAPI(title="Devoluciones", version=VERSION)


class Pedido(BaseModel):
    model_config = ConfigDict(extra="forbid")

    dias_envio: int = Field(ge=1, le=15)
    descuento: float = Field(ge=0, le=50, description="Porcentaje")
    precio: float = Field(gt=0, le=1000)
    cliente_nuevo: bool


class Respuesta(BaseModel):
    probabilidad: float
    version: str


@app.get("/salud")
def salud() -> dict[str, str]:
    return {"estado": "ok", "version": VERSION}


@app.post("/predecir")
def predecir(pedido: Pedido) -> Respuesta:
    fila = [pedido.dias_envio, pedido.descuento, pedido.precio, pedido.cliente_nuevo]
    entrada = np.array([fila], dtype=np.float32)
    probabilidad, = sesion.run(["probabilidad"], {"pedidos": entrada})
    return Respuesta(probabilidad=float(probabilidad[0]), version=VERSION)
