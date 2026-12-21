import matplotlib

matplotlib.use("Agg")

from graficos import crear_dashboard, crear_grafico_calidad
from metricas import agregar_indicadores
from reportes import marcar_alertas


def test_crear_dashboard_guarda_imagen(df_ejemplo, tmp_path):
    ruta = tmp_path / "dashboard.png"
    crear_dashboard(marcar_alertas(agregar_indicadores(df_ejemplo)), ruta)
    assert ruta.exists() and ruta.stat().st_size > 0


def test_crear_grafico_calidad_guarda_imagen(df_ejemplo, tmp_path):
    ruta = tmp_path / "calidad.png"
    crear_grafico_calidad(df_ejemplo, ruta)
    assert ruta.exists() and ruta.stat().st_size > 0
