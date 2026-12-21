import pandas as pd

from metricas import agregar_indicadores
from reportes import exportar_reportes_excel, marcar_alertas


def test_marcar_alertas_identifica_filas_criticas(df_ejemplo):
    df = marcar_alertas(agregar_indicadores(df_ejemplo))
    # CD Sur: 75% de entrega, 20 incidencias y 10 horas -> alerta
    assert df.loc[1, "alerta_operativa"] == "Sí"
    assert df.loc[3, "alerta_operativa"] == "No"


def test_una_sola_senal_no_basta_para_alerta(df_ejemplo):
    df = agregar_indicadores(df_ejemplo)
    df.loc[3, "incidencias"] = 25  # solo una señal crítica
    assert marcar_alertas(df).loc[3, "alerta_operativa"] == "No"


def test_exportar_reportes_crea_dos_archivos_por_area(df_ejemplo, tmp_path):
    df = marcar_alertas(agregar_indicadores(df_ejemplo))
    rutas = exportar_reportes_excel(df, tmp_path)

    operaciones = pd.read_excel(rutas["operaciones"])
    gestion = pd.read_excel(rutas["gestion_control"])

    assert "zona_reparto" in operaciones.columns
    assert "vehiculos_en_ruta" in operaciones.columns
    assert "costo_operativo_diario" in gestion.columns
    assert "costo_operativo_diario" not in operaciones.columns
    assert len(operaciones) == len(df_ejemplo)
