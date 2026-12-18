"""
Archivo: calidad_datos.py
Evaluación de la calidad del dataset (nulos, duplicados, coherencia y continuidad).
"""
import numpy as np
import pandas as pd


def evaluar_calidad(df, umbral_horas=8):
    """Devuelve un diccionario con los problemas de calidad encontrados."""
    fechas = pd.to_datetime(df["fecha_registro"])
    rango_completo = pd.date_range(fechas.min(), fechas.max(), freq="D")

    return {
        "registros": len(df),
        "nulos_totales": int(df.isnull().sum().sum()),
        "filas_duplicadas": int(df.duplicated().sum()),
        "fechas_repetidas": int(fechas.duplicated().sum()),
        "dias_sin_registro": int(len(rango_completo) - fechas.nunique()),
        "entregados_mayor_programados": int(
            np.sum(df["envios_entregados"] > df["envios_programados"])
        ),
        "cumple_sobre_umbral": int(
            np.sum((df["cumplimiento_plazo"] == "Cumple")
                   & (df["tiempo_promedio_entrega_hr"] > umbral_horas))
        ),
        "valores_negativos": int(
            (df.select_dtypes(include="number") < 0).sum().sum()
        ),
    }


def contar_outliers_iqr(serie):
    """Cuenta valores fuera de los límites Q1 - 1,5*IQR y Q3 + 1,5*IQR."""
    q1, q3 = np.percentile(serie, [25, 75])
    iqr = q3 - q1
    return int(np.sum((serie < q1 - 1.5 * iqr) | (serie > q3 + 1.5 * iqr)))
