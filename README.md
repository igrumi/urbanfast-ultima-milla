# Proyecto de Análisis Operacional: UrbanFast Logistics S. A.

Proyecto desarrollado para la asignatura **Ciencia de Datos (`CIEDT1301`)**, Semana 8 (Instituto Profesional IACC), por **Ignacio Grumi**.

## Propósito y objetivos

UrbanFast Logistics S. A. opera entregas de última milla desde tres centros de distribución (`CD Norte`, `CD Centro` y `CD Sur`) hacia zonas urbanas, suburbanas y rurales. Este repositorio implementa un flujo reproducible, modular y documentado para evaluar el desempeño operacional y la calidad del registro diario entre el **1 de febrero y el 19 de agosto de 2025** (200 registros).

- **Objetivo general:** Examinar la información operacional de entregas de última milla para detectar diferencias de desempeño por centro y zona, evaluar la calidad de los datos y generar salidas diferenciadas para Operaciones y Gestión y Control.
- **Objetivos específicos:**
  1. Verificar integridad, consistencia y valores atípicos del dataset oficial.
  2. Calcular indicadores de eficiencia y costo con NumPy, junto con intervalos de confianza y pruebas no paramétricas con SciPy.
  3. Persistir los resultados consolidados con Joblib y exportar reportes Excel específicos para cada área.
  4. Construir un dashboard exploratorio y un diagnóstico visual de calidad de datos.
- **Preguntas de investigación:**
  1. ¿Cambian el tiempo promedio de entrega y el cumplimiento de plazos según centro de distribución o zona de reparto?
  2. ¿Influyen la cantidad de vehículos en ruta o el volumen programado sobre el tiempo de entrega?
  3. ¿Qué inconsistencias de registro limitan la interpretación directa de los indicadores?

## Estructura del proyecto

```text
urbanfast-ultima-milla/
├── data/
│   └── dataset_set_C_logistica_ultima_milla.xlsx
├── src/
│   ├── carga_datos.py        # Lectura y validación de columnas esperadas
│   ├── calidad_datos.py      # Auditoría de nulos, duplicados, brechas y outliers IQR
│   ├── metricas.py           # Indicadores NumPy, pruebas SciPy y persistencia Joblib
│   ├── reportes.py           # Alertas operativas y exportación Excel por área
│   └── graficos.py           # Dashboard exploratorio 2x3 y gráfico de calidad
├── notebooks/
│   └── analisis_principal.ipynb
├── outputs/
│   ├── dashboard_urbanfast.png
│   ├── calidad_datos_urbanfast.png
│   ├── reporte_area_operaciones.xlsx
│   ├── reporte_area_gestion_control.xlsx
│   └── resultados_urbanfast.joblib
├── tests/                    # Pruebas unitarias con pytest
├── analisis_principal.py     # Orquestador ejecutable de principio a fin
├── requirements.txt          # Versiones exactas de librerías
└── README.md
```

## Requisitos y ejecución reproducible

```bash
pip install -r requirements.txt
python analisis_principal.py
python -m pytest -q
```

El script `analisis_principal.py` ejecuta las etapas en orden fijo sin ajustes manuales: carga el Excel de `data/`, audita calidad, calcula métricas e inferencia estadística, guarda `outputs/resultados_urbanfast.joblib`, exporta los dos reportes Excel diferenciados y genera las visualizaciones en `outputs/`.

## Resumen de resultados principales

| Centro / Zona | Registros | Entregados | Tiempo prom. (h) | Incidencias prom. | Cumplimiento (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **CD Centro** | 70 | 17.484 | 6,60 | 12,46 | 47,14% |
| **CD Norte** | 72 | 18.118 | 6,18 | 12,19 | 56,94% |
| **CD Sur** | 58 | 15.269 | 6,48 | 10,34 | 44,83% |
| **Zona Rural** | 65 | 15.168 | 7,00 | 11,35 | 44,62% |
| **Zona Suburbana** | 64 | 16.765 | 6,65 | 11,62 | 54,69% |
| **Zona Urbana** | 71 | 18.938 | 5,66 | 12,23 | 50,70% |

- **Tiempo de entrega global:** media de `6,42 h` (IC 95%: `[5,99; 6,84]` h).
- **Diferencia por zona:** prueba de Kruskal-Wallis `H = 6,7763`, `p = 0,0338` (la zona Urbana promedia `5,66 h` frente a `7,00 h` en Rural).
- **Diferencia por centro:** no significativa (`p = 0,6920`).
- **Relación con flota y demanda:** correlación de Spearman cercana a cero entre vehículos en ruta y tiempo (`rho = 0,0054`, `p = 0,9392`) y entre envíos programados y tiempo (`rho = -0,0128`, `p = 0,8574`).
- **Alertas operativas:** `44` días acumulan 2 o más señales críticas (`tasa_entrega < 0,85`, `incidencias >= 18` o `tiempo >= 9 h`).

## Calidad de datos y reflexión ética

- El archivo no tiene valores nulos, filas duplicadas ni días faltantes entre febrero y agosto de 2025.
- Sin embargo, presenta **85 días (42,5%) donde `envios_entregados > envios_programados`** (lo que sugiere rezagos acumulados o falta de corte diario) y **37 días marcados como `Cumple` con tiempo promedio superior a 8 horas** (Mann-Whitney `p = 0,6122` entre `Cumple` y `No cumple`).
- Desde un enfoque ético, no corresponde asignar sanciones ni evaluar jefaturas o repartidores usando únicamente los promedios de cumplimiento o alertas sin auditar primero cómo el sistema registra el cierre diario de pedidos.

## Flujo colaborativo

El repositorio sigue una convención de trabajo en equipo basada en **Google Colab** (exploración compartida), **Git/GitHub** (control de versiones en rama `main` con mensajes descriptivos y separación de módulos en `src/`) y **Google Drive** (distribución de los Excel y figuras a áreas no técnicas).
