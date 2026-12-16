# NPP: exploración diaria y preparación del análisis jerárquico

Esta rama contiene la primera entrega exploratoria de la línea de trabajo **daily/weekly** para la futura aplicación del **Nested Proportionality Principle (NPP)** a datos de pares de Binance. Establece una base reproducible de cobertura, concentración y selección de variables antes de desarrollar y contrastar la jerarquía diaria/semanal.

El análisis actual utiliza observaciones diarias. La agregación semanal y la aplicación posterior de NPP forman parte de la siguiente etapa. Esta entrega conserva las limitaciones detectadas y documenta las mejoras pendientes; no presenta esas correcciones como implementadas.

- **Rama:** `daily-weekly/062023-062026`.
- **Notebook:** [062023-062026_jerarquia.ipynb](062023-062026_jerarquia.ipynb).
- **Período:** junio de 2023 a junio de 2026.

## Datos y alcance

| Característica | Resultado verificado |
|---|---:|
| Observaciones diarias | 1.126 |
| Pares | 593 |
| Columnas | 7.119 |
| Meses cubiertos | 37 |
| Pares con `observed = 1` durante todo el período | 222 |
| Pares con menos de 366 días de `observed = 0` | 317 |
| Valores null / NaN / infinitos | 0 / 0 / 0 |

El esquema contiene 12 columnas por par y tres columnas generales. La cobertura temporal global abarca del 1 de junio de 2023 al 30 de junio de 2026: no faltan fechas diarias ni meses completos. Esto no implica cobertura individual completa para los 593 pares.

El notebook inspecciona el esquema y las muestras reales, analiza disponibilidad mediante `observed`, calcula distribuciones, percentiles y funciones de distribución acumulada, y compara cohortes mediante sumas diarias de `yp`. También estudia concentración histórica, anual y mensual, con rankings recalculados cada día para los tops del 1 %, 5 %, 10 %, 20 %, 30 %, 50 % y 75 %.

La reducción exploratoria utiliza Shannon en dos capas: selección de pares y selección de variables dentro de los pares retenidos. Los niveles **95 % y 99 % representan objetivos de retención de la medida**, no intervalos de confianza estadísticos. La segunda capa utiliza entropías marginales discretizadas, con 20 intervalos como referencia y sensibilidad a 10 y 50 intervalos.

## Diagnóstico de calidad

### Disponibilidad, ceros y empates

Según las notas de preparación del notebook, los NaN se sustituyeron previamente por cero y `observed` se generó antes de esa imputación. La ausencia de NaN no demuestra ausencia de faltantes. Por ejemplo, `0G_y` contiene 844 ceros y `2Z_y`, 854. La disponibilidad debe analizarse mediante los indicadores y su contrato de generación. Tampoco corresponde convertir indiscriminadamente ceros en faltantes: existen 2.804 celdas con `y = 0` y `observed = 1`.

Por ello, los rankings de faltantes basados exclusivamente en NaN no discriminan: los 593 pares empatan en cero. En el ranking de días con `observed = 0`, 222 pares empatan en cero; seleccionar 66 mediante desempate alfabético no establece una superioridad estadística de esos 66. Se hará explícito este empate en tablas, títulos y visualizaciones.

### Discrepancias concentradas en octubre de 2024

| Relación evaluada | Discrepancias | Pares afectados | Error absoluto máximo |
|---|---:|---:|---:|
| `y = par × v` | 9.125 | 381 | 388.009.388,77 |
| `turnover = buy + sell` | 9.229 | 380 | 75.837.168,98 |

Todas estas discrepancias se concentran en octubre de 2024 y afectan, en conjunto, a 381 pares. Las comparaciones utilizan `rtol = 1e-9` y `atol = 1e-8`. Las notas del notebook indican que ese mes se generó artificialmente por falta de datos originales; esta información de procedencia no se deduce de las discrepancias numéricas. La auditoría justifica revisar el proceso generador, pero no determina qué operación originó cada inconsistencia. Aunque la introducción del notebook anuncia un suavizado, el código de esta versión todavía no lo implementa.

En la siguiente versión se investigará su origen y se incorporará un tratamiento de suavizado explícito y auditable para estas anomalías. Se conservarán los valores originales, se documentarán las celdas afectadas y se compararán los resultados antes y después. La elección del método dependerá del diagnóstico; cualquier uso predictivo deberá impedir que el tratamiento incorpore información futura.

### Indicadores, orden y composición

Se identificaron 99 casos de `observed = 0` con `active_trading = 1`, en seis pares, y 130 casos de `observed = 0` con valor positivo en la columna base del par, en siete pares. Todos corresponden a octubre de 2024.

Las inconsistencias entre `observed` y `active_trading` fueron revisadas mediante un análisis de sensibilidad: reclasificar únicamente esos 99 indicadores en una copia **no cambia la composición de las cohortes de 222 y 317 pares ni sus sumas diarias de `yp`**. Son errores de consistencia sin implicación sobre esos agregados en el escenario evaluado. Sí cambian los conteos individuales de seis pares; no se concluye impacto nulo sobre cualquier análisis. La fuente permanece intacta y la revisión del contrato de indicadores sigue pendiente.

El orden físico presenta 36 retrocesos temporales y comienza en `2026-06-01`. El notebook ordena la copia de análisis cronológicamente. Además, USDC, FDUSD y USD1 aparecen en el top 1 % diario. Se compararán escenarios con stablecoins, sin ellas y como grupo separado para distinguir su participación en la concentración.

## Revisión técnica y mejoras previstas

| Área | Limitación actual y acción prevista |
|---|---|
| Shannon | Las entropías marginales sin normalizar comparan variables binarias, cuyo máximo es `ln(2)`, con continuas discretizadas en 20 intervalos, cuyo máximo es `ln(20)`. Se revisará la normalización o el tratamiento por tipo y el papel explícito de la columna base del par. La selección actual no garantiza conservar información conjunta ni capacidad predictiva. |
| Parámetros y etiquetas | Nombres como `menos366`, `completos222`, `_593_` y `top66` fijan cifras que pueden quedar desactualizadas. Las etiquetas se derivarán de parámetros y resultados reales. |
| Gráficos y comprobaciones | `make_all_figures` modifica `plt.rcParams` globalmente; se sustituirá por contexto local. Se retirará `coverage` sin uso y se reemplazará la comparación de tipos de una copia consigo misma por validaciones independientes. Los controles críticos mediante `assert` pasarán a excepciones explícitas, pues `python -O` los desactiva. |
| Memoria | Coexisten representaciones Arrow, `original`, `frame` y matrices por variable; además, la detección de duplicados recorre 7.119 columnas. Se reducirá la materialización de copias y se evaluarán lecturas selectivas o procesamiento por lotes al escalar. |
| Cálculo repetido | Se vectorizarán, cuando corresponda, los bucles de `daily_rows`, `profiles` y `detailed_months`. Se reutilizarán nombres ordenados, agrupaciones mensuales y resultados de `np.unique` entre configuraciones de intervalos. Se revisarán las comprobaciones solapadas con `math.fsum` y `via_y`, conservando los controles complementarios. |
| Mantenimiento | Se unificarán las rutas de `run_analysis`, `run_complete_analysis` y las celdas; la generación de períodos; y las estadísticas de `describe`, `_four_stats` y `basic_stats`. También se centralizarán empates del top 66, meses, retenciones, `TOPS` e imports repetidos. |

Estas mejoras prepararán un análisis más consistente y eficiente. La selección histórica actual es retrospectiva: antes de utilizarla en modelado, discretización, selección, escalado y demás transformaciones deberán ajustarse exclusivamente con el tramo de entrenamiento.

## Reproducción y trazabilidad

1. Abrir el notebook en un entorno Jupyter o Google Colab con NumPy, pandas, PyArrow y Matplotlib.
2. Configurar `RUTA_PARQUET` con la ubicación del archivo en el entorno de ejecución; la copia publicada conserva una ruta de Google Drive que debe adaptarse. El acceso a los datos se gestiona por separado.
3. Ejecutar las celdas en orden, empezando por inspección y diagnóstico. Mantener activadas las comprobaciones: la versión actual no debe ejecutarse con `python -O`.
4. Revisar tablas indispensables y gráficos dentro del notebook antes de interpretar las selecciones. Los resultados describen esta versión de la fuente y sus criterios.

Archivo de referencia: `062023-062026.parquet`, de 43.036.986 bytes. SHA-256:

```text
236c14c61ce7b6685172e387b809fb5a85f69c242d665001e982bc87837b412d
```

La siguiente entrega documentará las modificaciones del generador, el tratamiento de octubre de 2024, la revisión de Shannon y sus efectos cuantificados. Sobre esa base se desarrollará la aplicación diaria/semanal de NPP, manteniendo separación entre evidencia exploratoria, decisiones metodológicas y validación posterior.
