"""R3: línea base y experimentos. No abre la prueba.

Uso: uv run python entrenar.py
"""

from pathlib import Path

EXPERIMENTOS = Path(__file__).with_name("experimentos.csv")
MODELO = Path(__file__).with_name("modelo.pt")
SEMILLAS = (0, 1, 2)

# ============================================
# TODO: Línea base en validación
# ============================================


# ============================================
# TODO: 2 configuraciones o más, con las 3 semillas; una fila por experimento
# ============================================


# ============================================
# TODO: Elige con la regla del plan y guarda el modelo con su configuración
# ============================================
