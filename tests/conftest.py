import sys
from pathlib import Path

import pandas as pd
import pytest

# Permite importar los módulos de src/ desde los tests
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


@pytest.fixture
def df_ejemplo():
    """Dataset pequeño con los mismos campos del caso UrbanFast."""
    return pd.DataFrame({
        "fecha_registro": pd.to_datetime(["2025-02-01", "2025-02-02", "2025-02-03", "2025-02-05"]),
        "centro_distribucion": ["CD Norte", "CD Sur", "CD Norte", "CD Centro"],
        "zona_reparto": ["Urbana", "Rural", "Suburbana", "Urbana"],
        "envios_programados": [100, 200, 50, 300],
        "envios_entregados": [90, 150, 80, 300],
        "tiempo_promedio_entrega_hr": [2.0, 10.0, 5.0, 3.0],
        "incidencias": [1, 20, 0, 5],
        "costo_operativo_diario": [1_000_000, 2_000_000, 500_000, 3_000_000],
        "vehiculos_en_ruta": [10, 20, 5, 30],
        "cumplimiento_plazo": ["Cumple", "No cumple", "Cumple", "Cumple"],
    })
