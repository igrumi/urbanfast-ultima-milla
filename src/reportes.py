"""
Archivo: reportes.py
Marcado de alertas operativas y exportación de reportes Excel por área.
"""
from pathlib import Path

import numpy as np

UMBRAL_TASA_ENTREGA = 0.85
UMBRAL_INCIDENCIAS = 18
UMBRAL_HORAS = 9

COLUMNAS_OPERACIONES = [
    "fecha_registro", "centro_distribucion", "zona_reparto",
    "envios_programados", "envios_entregados", "tasa_entrega",
    "tiempo_promedio_entrega_hr", "incidencias", "vehiculos_en_ruta",
    "senales_criticas", "alerta_operativa",
]

COLUMNAS_GESTION = [
    "fecha_registro", "centro_distribucion", "costo_operativo_diario",
    "cumplimiento_plazo", "envios_entregados", "costo_por_entrega",
]


def marcar_alertas(df):
    """Marca con 'Sí' los días que acumulan 2 o más señales críticas."""
    df = df.copy()
    senales = (
        (df["tasa_entrega"] < UMBRAL_TASA_ENTREGA).astype(int)
        + (df["incidencias"] >= UMBRAL_INCIDENCIAS).astype(int)
        + (df["tiempo_promedio_entrega_hr"] >= UMBRAL_HORAS).astype(int)
    )
    df["senales_criticas"] = senales
    df["alerta_operativa"] = np.where(senales >= 2, "Sí", "No")
    return df


def exportar_reportes_excel(df, carpeta_salida):
    """Genera un Excel para Operaciones y otro para Gestión y Control."""
    carpeta = Path(carpeta_salida)
    carpeta.mkdir(parents=True, exist_ok=True)
    rutas = {
        "operaciones": carpeta / "reporte_area_operaciones.xlsx",
        "gestion_control": carpeta / "reporte_area_gestion_control.xlsx",
    }
    df[COLUMNAS_OPERACIONES].round(3).to_excel(rutas["operaciones"], index=False)
    df[COLUMNAS_GESTION].round(1).to_excel(rutas["gestion_control"], index=False)
    return rutas
