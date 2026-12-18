"""
Archivo: metricas.py
Indicadores de desempeño con NumPy, inferencia con SciPy y persistencia con Joblib.
"""
import numpy as np
from joblib import dump, load
from scipy import stats


def agregar_indicadores(df):
    """Agrega columnas calculadas de eficiencia y costo a una copia del DataFrame."""
    df = df.copy()
    df["tasa_entrega"] = np.divide(df["envios_entregados"], df["envios_programados"])
    df["costo_por_entrega"] = np.divide(df["costo_operativo_diario"], df["envios_entregados"])
    df["envios_por_vehiculo"] = np.divide(df["envios_programados"], df["vehiculos_en_ruta"])
    df["incidencias_por_100"] = np.divide(df["incidencias"], df["envios_programados"]) * 100
    df["cumple"] = np.where(df["cumplimiento_plazo"] == "Cumple", 1, 0)
    return df


def intervalo_confianza(valores, nivel=0.95):
    """Calcula la media y su intervalo de confianza con la distribución t de Student."""
    valores = np.asarray(valores, dtype=float)
    media = np.mean(valores)
    li, ls = stats.t.interval(nivel, df=len(valores) - 1, loc=media, scale=stats.sem(valores))
    return float(media), float(li), float(ls)


def resumen_por_grupo(df, columna):
    """Resume los indicadores principales por centro o por zona."""
    resumen = df.groupby(columna).agg(
        registros=("cumple", "count"),
        envios_programados=("envios_programados", "sum"),
        envios_entregados=("envios_entregados", "sum"),
        tiempo_promedio_hr=("tiempo_promedio_entrega_hr", "mean"),
        incidencias_promedio=("incidencias", "mean"),
        vehiculos_promedio=("vehiculos_en_ruta", "mean"),
        costo_promedio=("costo_operativo_diario", "mean"),
        pct_cumplimiento=("cumple", "mean"),
    )
    resumen["pct_cumplimiento"] = resumen["pct_cumplimiento"] * 100
    return resumen


def pruebas_estadisticas(df):
    """Aplica pruebas no paramétricas de SciPy a las preguntas del caso."""
    tiempos_zona = [g["tiempo_promedio_entrega_hr"] for _, g in df.groupby("zona_reparto")]
    kruskal = stats.kruskal(*tiempos_zona)
    mann = stats.mannwhitneyu(
        df.loc[df["cumple"] == 1, "tiempo_promedio_entrega_hr"],
        df.loc[df["cumple"] == 0, "tiempo_promedio_entrega_hr"],
    )
    veh = stats.spearmanr(df["vehiculos_en_ruta"], df["tiempo_promedio_entrega_hr"])
    prog = stats.spearmanr(df["envios_programados"], df["tiempo_promedio_entrega_hr"])
    return {
        "tiempo_por_zona": {"estadistico": float(kruskal.statistic), "p_valor": float(kruskal.pvalue)},
        "tiempo_segun_cumplimiento": {"estadistico": float(mann.statistic), "p_valor": float(mann.pvalue)},
        "vehiculos_vs_tiempo": {"estadistico": float(veh.statistic), "p_valor": float(veh.pvalue)},
        "programados_vs_tiempo": {"estadistico": float(prog.statistic), "p_valor": float(prog.pvalue)},
    }


def guardar_resultados(resultados, ruta):
    """Guarda un diccionario de resultados para reutilizarlo en otros análisis."""
    dump(resultados, ruta)


def cargar_resultados(ruta):
    """Carga resultados guardados previamente con Joblib."""
    return load(ruta)
