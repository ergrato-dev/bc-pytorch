"""Entrena el modelo y crea modelo.onnx. Corre en el entorno de la semana, no en la imagen."""

from pathlib import Path

import numpy as np
import onnx
import torch
import torch.nn as nn

F = nn.functional
RUTA = Path(__file__).with_name("modelo.onnx")
VERSION = "1.0.0"


def crear_pedidos(n: int, semilla: int) -> tuple[torch.Tensor, torch.Tensor]:
    """Pedidos en sus unidades reales. El objetivo es 1 si el pedido se devolvió."""
    rng = np.random.default_rng(semilla)
    dias, descuento = rng.integers(1, 16, n), rng.uniform(0, 50, n)
    precio, nuevo = rng.lognormal(4, 0.6, n), rng.integers(0, 2, n)
    señal = 0.5 * (dias - 8) + 0.1 * (descuento - 25) * nuevo - 0.01 * (precio - 60)
    y = señal + rng.logistic(size=n) > 0
    X = np.stack([dias, descuento, precio, nuevo], axis=1)
    return torch.tensor(X, dtype=torch.float32), torch.tensor(y, dtype=torch.float32)


class ModeloPedidos(nn.Module):
    """Recibe pedidos en sus unidades reales y devuelve la probabilidad de devolución."""

    def __init__(self, media: torch.Tensor, desviacion: torch.Tensor):
        super().__init__()
        self.register_buffer("media", media)
        self.register_buffer("desviacion", desviacion)
        self.red = nn.Sequential(nn.Linear(4, 32), nn.ReLU(), nn.Linear(32, 1))

    def logits(self, x: torch.Tensor) -> torch.Tensor:
        return self.red((x - self.media) / self.desviacion).squeeze(1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (lote, 4) -> (lote,)
        return torch.sigmoid(self.logits(x))


def entrenar(X: torch.Tensor, y: torch.Tensor, semilla: int = 0) -> ModeloPedidos:
    torch.manual_seed(semilla)
    modelo = ModeloPedidos(X.mean(dim=0), X.std(dim=0))
    optimizador = torch.optim.AdamW(modelo.parameters(), lr=3e-3)
    for _ in range(30):
        for i in torch.randperm(len(X)).split(64):
            perdida = F.binary_cross_entropy_with_logits(modelo.logits(X[i]), y[i])
            optimizador.zero_grad()
            perdida.backward()
            optimizador.step()
    return modelo.eval()


if __name__ == "__main__":
    X, y = crear_pedidos(3000, semilla=0)
    modelo = entrenar(X, y)
    torch.onnx.export(
        modelo, (X[:2],), RUTA,
        input_names=["pedidos"], output_names=["probabilidad"],
        dynamic_shapes={"x": {0: torch.export.Dim("lote")}},
        external_data=False, verbose=False,
    )
    archivo = onnx.load(RUTA)
    onnx.helper.set_model_props(archivo, {"version": VERSION})
    onnx.save(archivo, RUTA)
    print(f"{RUTA.name}: {RUTA.stat().st_size} bytes, versión {VERSION}")
