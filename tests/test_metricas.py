import numpy as np
import pytest

from metricas import (
    agregar_indicadores,
    guardar_resultados,
    cargar_resultados,
    intervalo_confianza,
    pruebas_estadisticas,
    resumen_por_grupo,
)


def test_agregar_indicadores_calcula_tasas(df_ejemplo):
    df = agregar_indicadores(df_ejemplo)
    assert df.loc[0, "tasa_entrega"] == pytest.approx(0.9)
    assert df.loc[0, "costo_por_entrega"] == pytest.approx(1_000_000 / 90)
    assert df.loc[0, "envios_por_vehiculo"] == pytest.approx(10)
    assert df.loc[0, "cumple"] == 1
    assert df.loc[1, "cumple"] == 0


def test_intervalo_confianza_contiene_la_media():
    valores = np.array([2.0, 4.0, 6.0, 8.0])
    media, li, ls = intervalo_confianza(valores)
    assert media == pytest.approx(5.0)
    assert li < media < ls


def test_resumen_por_grupo_entrega_una_fila_por_centro(df_ejemplo):
    resumen = resumen_por_grupo(agregar_indicadores(df_ejemplo), "centro_distribucion")
    assert set(resumen.index) == {"CD Norte", "CD Sur", "CD Centro"}
    assert resumen.loc["CD Norte", "registros"] == 2
    assert resumen.loc["CD Norte", "pct_cumplimiento"] == pytest.approx(100.0)


def test_pruebas_estadisticas_entrega_valores_p(df_ejemplo):
    pruebas = pruebas_estadisticas(agregar_indicadores(df_ejemplo))
    for nombre in ["tiempo_por_zona", "tiempo_segun_cumplimiento",
                   "vehiculos_vs_tiempo", "programados_vs_tiempo"]:
        assert 0 <= pruebas[nombre]["p_valor"] <= 1


def test_guardar_y_cargar_resultados_con_joblib(tmp_path):
    ruta = tmp_path / "resultados.joblib"
    guardar_resultados({"media": 5.0}, ruta)
    assert cargar_resultados(ruta) == {"media": 5.0}
