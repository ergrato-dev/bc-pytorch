# 📋 Cheat Sheet - Semana 05: Introducción a PyTorch y Tensores

## Crear

```python
torch.tensor(datos, dtype=torch.float32)
torch.zeros(2, 3); torch.ones_like(x); torch.arange(5); torch.eye(3)
torch.manual_seed(42); torch.rand(2, 3); torch.randn(2, 3); torch.randperm(5)
```

## Inspeccionar y convertir

```python
x.shape; x.dtype; x.device; x.ndim; x.numel(); x[0, 0].item()
x.float(); x.long(); x.to(device); x.clone()
torch.from_numpy(a)          # comparte memoria
x.detach().cpu().numpy()
```

## Forma

```python
x.reshape(2, -1); x.flatten(1)       # conserva el orden
x.permute(2, 0, 1); x.transpose(0, 1); x.T
x.unsqueeze(0); x[:, None]; x.squeeze(1)
torch.cat([a, b], dim=0); torch.stack([a, b], dim=0)
```

## Operar

```python
x.sum(dim=0); x.mean(dim=1, keepdim=True)
valores, indices = x.max(dim=1)
x.argmax(dim=1); x.topk(3, dim=1, largest=False)
X @ W + b                    # (n, d) @ (d, k) + (k,) -> (n, k)
torch.allclose(a, b); torch.softmax(x, dim=1); torch.cdist(A, B)
```

## NumPy y PyTorch

| NumPy | PyTorch |
|---|---|
| `axis=0`, `keepdims=True` | `dim=0`, `keepdim=True` |
| `np.concatenate` | `torch.cat` |
| `a.astype(np.float32)` | `x.float()` |
| `a.copy()` | `x.clone()` |
| `a.std()` divide entre n | `x.std()` divide entre n - 1 |

---

[⬅️ Volver a Week-05](../README.md) | [📖 Glosario](glosario.md)
