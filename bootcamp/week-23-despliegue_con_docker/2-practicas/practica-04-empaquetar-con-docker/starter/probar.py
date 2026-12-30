"""Prueba el servicio desde fuera, como lo haría un cliente. Solo usa la biblioteca estándar."""

import json
import os
import time
import urllib.error
import urllib.request

URL = os.environ.get("URL", "http://localhost:8000")
PEDIDO = {"dias_envio": 14, "descuento": 40, "precio": 50, "cliente_nuevo": True}


def pedir(ruta: str, cuerpo: dict | None = None) -> tuple[int, dict]:
    datos = None if cuerpo is None else json.dumps(cuerpo).encode()
    peticion = urllib.request.Request(URL + ruta, datos, {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(peticion, timeout=5) as respuesta:
            return respuesta.status, json.load(respuesta)
    except urllib.error.HTTPError as error:
        return error.code, json.load(error)


codigo, salud = pedir("/salud")
assert codigo == 200 and salud["estado"] == "ok"
print("✅ /salud responde, versión", salud["version"])

codigo, alta = pedir("/predecir", PEDIDO)
_, baja = pedir("/predecir", {**PEDIDO, "dias_envio": 1, "descuento": 0})
assert codigo == 200 and alta["probabilidad"] > 0.9 and baja["probabilidad"] < 0.1
print(f"✅ /predecir distingue los dos pedidos: {alta['probabilidad']:.2f} y {baja['probabilidad']:.2f}")

malos = [{**PEDIDO, "dias_envio": -3}, {**PEDIDO, "precio": "caro"}, {**PEDIDO, "color": "rojo"}, {"precio": 50}]
assert [pedir("/predecir", malo)[0] for malo in malos] == [422] * 4
print("✅ Los pedidos inválidos reciben 422")

tiempos = []
for _ in range(300):
    inicio = time.perf_counter()
    pedir("/predecir", PEDIDO)
    tiempos.append((time.perf_counter() - inicio) * 1000)
tiempos.sort()
print(f"Latencia: p50 = {tiempos[150]:.1f} ms, p95 = {tiempos[285]:.1f} ms")
