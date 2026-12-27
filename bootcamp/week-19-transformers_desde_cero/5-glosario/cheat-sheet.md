# 📋 Cheat Sheet - Semana 19: Transformers desde Cero

## Bloque

```python
x = x + atencion(norma_1(x))    # entre posiciones, causal
x = x + red(norma_2(x))         # cada posición por separado
```

## Modelo

```python
x = simbolo(ids) + posicion(torch.arange(T))    # [N, T, D]
x = norma(bloques(x))
puntajes = salida(x)                            # [N, T, V]
salida.weight = simbolo.weight                  # tabla compartida
```

## Pérdida

```python
entrada, objetivo = tramo[:, :-1], tramo[:, 1:]
perdida = F.cross_entropy(modelo(entrada).flatten(0, 1), objetivo.flatten())
perplejidad = math.exp(perdida.item())
```

## Generar

```python
puntajes = modelo(ids[:, -contexto:])[:, -1] / temperatura
siguiente = torch.multinomial(puntajes.softmax(-1), 1)
ids = torch.cat([ids, siguiente], dim=1)
```

## Pruebas antes de entrenar

1. Pérdida inicial cerca de `ln(V)`
2. Cambiar el futuro no cambia el pasado
3. Codificar y decodificar recupera el texto
4. Sobreajusta un solo lote

## Medir lo generado

Válidos · Copiados · Distintos, sobre 100 textos o más.

---

[⬅️ Volver a Week-19](../README.md) | [📖 Glosario](glosario.md)
