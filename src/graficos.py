"""
Archivo: graficos.py
Dashboard exploratorio del desempeño de los centros de distribución.
"""
import matplotlib.pyplot as plt
import seaborn as sns

ORDEN_ZONAS = ["Urbana", "Suburbana", "Rural"]


def crear_dashboard(df, ruta_salida):
    """Arma un tablero 2x3 con los indicadores principales y lo guarda como PNG."""
    fig, ejes = plt.subplots(2, 3, figsize=(16, 9))
    fig.suptitle("UrbanFast Logistics - Dashboard exploratorio de entregas de última milla", fontsize=14)

    # 1. Cumplimiento de plazo por centro
    cumplimiento = df.groupby("centro_distribucion")["cumple"].mean() * 100
    ejes[0, 0].bar(cumplimiento.index, cumplimiento.values, color="#4C72B0")
    ejes[0, 0].axhline(50, color="gray", linestyle="--", linewidth=1)
    ejes[0, 0].set_title("% de días que cumplen plazo por centro")
    ejes[0, 0].set_ylabel("% de días")
    ejes[0, 0].set_ylim(0, 100)

    # 2. Tiempo de entrega por zona
    sns.boxplot(data=df, x="zona_reparto", y="tiempo_promedio_entrega_hr",
                order=ORDEN_ZONAS, ax=ejes[0, 1])
    ejes[0, 1].set_title("Tiempo promedio de entrega por zona")
    ejes[0, 1].set_xlabel("")
    ejes[0, 1].set_ylabel("Horas")

    # 3. Incidencias por centro y zona
    sns.barplot(data=df, x="centro_distribucion", y="incidencias", hue="zona_reparto",
                hue_order=ORDEN_ZONAS, errorbar=None, ax=ejes[0, 2])
    ejes[0, 2].set_title("Incidencias promedio por centro y zona")
    ejes[0, 2].set_xlabel("")
    ejes[0, 2].legend(title="Zona", fontsize=8)

    # 4. Vehículos en ruta vs tiempo de entrega
    sns.scatterplot(data=df, x="vehiculos_en_ruta", y="tiempo_promedio_entrega_hr",
                    hue="cumplimiento_plazo", ax=ejes[1, 0])
    ejes[1, 0].set_title("Vehículos en ruta vs tiempo de entrega")
    ejes[1, 0].set_xlabel("Vehículos en ruta")
    ejes[1, 0].set_ylabel("Horas")

    # 5. Tendencia mensual de costo y cumplimiento
    mensual = df.set_index("fecha_registro").resample("ME").agg(
        {"costo_operativo_diario": "mean", "cumple": "mean"})
    etiquetas = mensual.index.strftime("%b")
    ejes[1, 1].plot(etiquetas, mensual["costo_operativo_diario"] / 1e6, marker="o", color="#C44E52")
    ejes[1, 1].set_title("Costo diario promedio y % de cumplimiento por mes")
    ejes[1, 1].set_ylabel("Costo (millones $)", color="#C44E52")
    eje_dos = ejes[1, 1].twinx()
    eje_dos.plot(etiquetas, mensual["cumple"] * 100, marker="s", color="#55A868")
    eje_dos.set_ylabel("% cumplimiento", color="#55A868")
    eje_dos.set_ylim(0, 100)

    # 6. Alertas operativas por centro
    alertas = df.groupby("centro_distribucion")["alerta_operativa"].apply(lambda s: (s == "Sí").sum())
    ejes[1, 2].bar(alertas.index, alertas.values, color="#DD8452")
    ejes[1, 2].set_title("Días con alerta operativa (2 o más señales)")
    ejes[1, 2].set_ylabel("N° de días")

    plt.tight_layout()
    fig.savefig(ruta_salida, dpi=150)
    plt.close(fig)
    return ruta_salida


def crear_grafico_calidad(df, ruta_salida):
    """Grafica las dos inconsistencias principales detectadas en el dataset."""
    fig, ejes = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle("UrbanFast Logistics - Evaluación de calidad e inconsistencias de datos", fontsize=13)

    # Panel izquierdo: programados vs entregados
    inconsistente = df["envios_entregados"] > df["envios_programados"]
    ejes[0].scatter(
        df.loc[~inconsistente, "envios_programados"],
        df.loc[~inconsistente, "envios_entregados"],
        color="#4C72B0", alpha=0.75, label="Consistente (entregados <= programados)"
    )
    ejes[0].scatter(
        df.loc[inconsistente, "envios_programados"],
        df.loc[inconsistente, "envios_entregados"],
        color="#C44E52", alpha=0.8, label=f"Inconsistente ({int(inconsistente.sum())} días)"
    )
    lim = max(df["envios_programados"].max(), df["envios_entregados"].max()) + 20
    ejes[0].plot([0, lim], [0, lim], color="black", linestyle="--", linewidth=1, label="Línea y = x")
    ejes[0].set_title("Envíos programados vs entregados")
    ejes[0].set_xlabel("Envíos programados")
    ejes[0].set_ylabel("Envíos entregados")
    ejes[0].legend(fontsize=8)

    # Panel derecho: tiempo de entrega según cumplimiento declarado
    sns.boxplot(
        data=df, x="cumplimiento_plazo", y="tiempo_promedio_entrega_hr",
        order=["Cumple", "No cumple"], ax=ejes[1], color="#DDE8F0"
    )
    sns.stripplot(
        data=df, x="cumplimiento_plazo", y="tiempo_promedio_entrega_hr",
        order=["Cumple", "No cumple"], ax=ejes[1], color="#2B5B84", alpha=0.5, size=4
    )
    ejes[1].axhline(8, color="#C44E52", linestyle="--", linewidth=1.2, label="Umbral referencia (8 h)")
    ejes[1].set_title("Tiempo de entrega según cumplimiento declarado")
    ejes[1].set_xlabel("")
    ejes[1].set_ylabel("Tiempo promedio de entrega (horas)")
    ejes[1].legend(fontsize=8)

    plt.tight_layout()
    fig.savefig(ruta_salida, dpi=150)
    plt.close(fig)
    return ruta_salida
