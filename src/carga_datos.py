"""
Archivo: carga_datos.py
Carga y validación del dataset operacional de UrbanFast Logistics.
"""
import pandas as pd

COLUMNAS_ESPERADAS = [
    "fecha_registro",
    "centro_distribucion",
    "zona_reparto",
    "envios_programados",
    "envios_entregados",
    "tiempo_promedio_entrega_hr",
    "incidencias",
    "costo_operativo_diario",
    "vehiculos_en_ruta",
    "cumplimiento_plazo",
]


def validar_columnas(df):
    """Revisa que el DataFrame tenga todas las columnas del caso."""
    faltantes = [col for col in COLUMNAS_ESPERADAS if col not in df.columns]
    if faltantes:
        raise ValueError(f"Faltan columnas en el dataset: {faltantes}")
    return True


def cargar_datos(ruta_archivo):
    """Lee el Excel, valida columnas y deja los registros ordenados por fecha."""
    df = pd.read_excel(ruta_archivo)
    validar_columnas(df)
    df["fecha_registro"] = pd.to_datetime(df["fecha_registro"])
    return df[COLUMNAS_ESPERADAS].sort_values("fecha_registro").reset_index(drop=True)
