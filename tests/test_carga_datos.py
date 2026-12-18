import pytest

from carga_datos import COLUMNAS_ESPERADAS, cargar_datos, validar_columnas


def test_validar_columnas_acepta_dataset_completo(df_ejemplo):
    assert validar_columnas(df_ejemplo) is True


def test_validar_columnas_avisa_columna_faltante(df_ejemplo):
    with pytest.raises(ValueError, match="incidencias"):
        validar_columnas(df_ejemplo.drop(columns=["incidencias"]))


def test_cargar_datos_lee_excel_y_ordena_por_fecha(df_ejemplo, tmp_path):
    ruta = tmp_path / "datos.xlsx"
    df_ejemplo.sort_values("fecha_registro", ascending=False).to_excel(ruta, index=False)

    df = cargar_datos(ruta)

    assert list(df.columns) == COLUMNAS_ESPERADAS
    assert df["fecha_registro"].is_monotonic_increasing
