"""
Flujo principal reproducible para el análisis operacional de UrbanFast Logistics S. A.
Integra carga, evaluación de calidad, cálculo de métricas (NumPy/SciPy),
persistencia con Joblib, exportación de reportes Excel por área y gráficos.
"""
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "src"))

from calidad_datos import contar_outliers_iqr, evaluar_calidad
from carga_datos import cargar_datos
from graficos import crear_dashboard, crear_grafico_calidad
from metricas import (
    agregar_indicadores,
    cargar_resultados,
    guardar_resultados,
    intervalo_confianza,
    pruebas_estadisticas,
    resumen_por_grupo,
)
from reportes import exportar_reportes_excel, marcar_alertas


def main():
    ruta_datos = BASE_DIR / "data" / "dataset_set_C_logistica_ultima_milla.xlsx"
    carpeta_salidas = BASE_DIR / "outputs"
    carpeta_salidas.mkdir(parents=True, exist_ok=True)

    # 1. Carga y validación de columnas
    df = cargar_datos(ruta_datos)
    print(f"Dataset cargado: {df.shape[0]} filas, {df.shape[1]} columnas")
    print(f"Rango de fechas: {df['fecha_registro'].min().date()} a {df['fecha_registro'].max().date()}")

    # 2. Evaluación de calidad e inconsistencias
    calidad = evaluar_calidad(df, umbral_horas=8)
    print("\n--- EVALUACIÓN DE CALIDAD ---")
    for clave, valor in calidad.items():
        print(f"  {clave}: {valor}")

    # 3. Indicadores derivados y alertas operativas
    df = marcar_alertas(agregar_indicadores(df))
    outliers = {
        col: contar_outliers_iqr(df[col])
        for col in df.select_dtypes(include="number").columns
    }
    print("\nOutliers por IQR:")
    for col, cant in outliers.items():
        if cant > 0:
            print(f"  {col}: {cant}")

    # 4. Resúmenes por centro y por zona
    resumen_centros = resumen_por_grupo(df, "centro_distribucion")
    resumen_zonas = resumen_por_grupo(df, "zona_reparto")
    print("\n--- RESUMEN POR CENTRO DE DISTRIBUCIÓN ---")
    print(resumen_centros.round(2).to_string())
    print("\n--- RESUMEN POR ZONA DE REPARTO ---")
    print(resumen_zonas.round(2).to_string())

    # 5. Inferencia estadística con SciPy
    ic_global = intervalo_confianza(df["tiempo_promedio_entrega_hr"])
    ic_centros = {
        centro: intervalo_confianza(grupo["tiempo_promedio_entrega_hr"])
        for centro, grupo in df.groupby("centro_distribucion")
    }
    pruebas = pruebas_estadisticas(df)
    print("\n--- INTERVALOS DE CONFIANZA 95% (TIEMPO DE ENTREGA EN HORAS) ---")
    print(f"  Global: media={ic_global[0]:.2f} h, IC95%=[{ic_global[1]:.2f}, {ic_global[2]:.2f}]")
    for centro, (m, li, ls) in ic_centros.items():
        print(f"  {centro}: media={m:.2f} h, IC95%=[{li:.2f}, {ls:.2f}]")

    print("\n--- PRUEBAS ESTADÍSTICAS (SCIPY) ---")
    for nombre, res in pruebas.items():
        print(f"  {nombre}: estadístico={res['estadistico']:.4f}, p={res['p_valor']:.4f}")

    # 6. Persistencia con Joblib y verificación de lectura
    ruta_joblib = carpeta_salidas / "resultados_urbanfast.joblib"
    paquete_resultados = {
        "calidad": calidad,
        "outliers_iqr": outliers,
        "resumen_centros": resumen_centros.to_dict(),
        "resumen_zonas": resumen_zonas.to_dict(),
        "ic95_global_tiempo": ic_global,
        "ic95_centros_tiempo": ic_centros,
        "pruebas_estadisticas": pruebas,
        "total_alertas": int((df["alerta_operativa"] == "Sí").sum()),
    }
    guardar_resultados(paquete_resultados, ruta_joblib)
    verificacion = cargar_resultados(ruta_joblib)
    print(f"\nArtefacto Joblib guardado y recargado: {ruta_joblib.name} (alertas={verificacion['total_alertas']})")

    # 7. Exportación de reportes Excel por área
    rutas_excel = exportar_reportes_excel(df, carpeta_salidas)
    for area, ruta in rutas_excel.items():
        print(f"Reporte Excel ({area}): {ruta.name}")

    # 8. Generación de visualizaciones
    ruta_dash = crear_dashboard(df, carpeta_salidas / "dashboard_urbanfast.png")
    ruta_calidad = crear_grafico_calidad(df, carpeta_salidas / "calidad_datos_urbanfast.png")
    print(f"Gráficos guardados: {ruta_dash.name}, {ruta_calidad.name}")


if __name__ == "__main__":
    main()
