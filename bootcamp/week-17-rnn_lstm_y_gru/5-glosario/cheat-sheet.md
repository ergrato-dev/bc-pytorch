# 📋 Cheat Sheet - Semana 17: Secuencias con RNN, LSTM y GRU

## Formas (batch_first=True)

| Tensor | Forma |
|---|---|
| Entrada | `[N, T, C]` |
| `salida` | `[N, T, H]` |
| `h_n`, `c_n` | `[capas, N, H]` |

## Capas

```python
salida, h = nn.RNN(C, H, batch_first=True)(x)
salida, h = nn.GRU(C, H, batch_first=True)(x)            # 3 veces los parámetros
salida, (h, c) = nn.LSTM(C, H, batch_first=True)(x)      # 4 veces
resumen = salida[:, -1]                                  # sin relleno
```

## Ventanas

```python
X = torch.stack([serie[i : i + T] for i in range(len(serie) - T)])
y = serie[T:, 0]
```

División por fecha. Escalado solo con entrenamiento.

## Entrenar

```python
perdida.backward()
nn.utils.clip_grad_norm_(modelo.parameters(), max_norm=1.0)
optimizador.step()
```

## Distinto largo

```python
lote = pad_sequence(lista, batch_first=True)
paquete = pack_padded_sequence(lote, largos, batch_first=True, enforce_sorted=False)
_, h = gru(paquete)      # usa h[-1]
```

## Memoria larga en LSTM

```python
n = len(sesgo) // 4
sesgo[n : 2 * n] = 2.0   # en los dos sesgos: compuerta de olvido abierta
```

## Líneas base

1. Igual que el paso anterior
2. Igual que el ciclo anterior
3. Regresión lineal sobre la ventana

---

[⬅️ Volver a Week-17](../README.md) | [📖 Glosario](glosario.md)
