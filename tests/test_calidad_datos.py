from calidad_datos import evaluar_calidad


def test_detecta_entregas_mayores_a_lo_programado(df_ejemplo):
    calidad = evaluar_calidad(df_ejemplo)
    # Solo la fila de CD Norte del 03-02 tiene 80 entregados de 50 programados
    assert calidad["entregados_mayor_programados"] == 1


def test_cuenta_nulos_duplicados_y_dias_faltantes(df_ejemplo):
    calidad = evaluar_calidad(df_ejemplo)
    assert calidad["nulos_totales"] == 0
    assert calidad["filas_duplicadas"] == 0
    # Entre el 01-02 y el 05-02 falta el 04-02
    assert calidad["dias_sin_registro"] == 1


def test_detecta_cumple_con_tiempo_sobre_umbral(df_ejemplo):
    calidad = evaluar_calidad(df_ejemplo, umbral_horas=4)
    # CD Norte 03-02 marca "Cumple" con 5 horas
    assert calidad["cumple_sobre_umbral"] == 1
