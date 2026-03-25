from src.carga_datos import cargar_datos
from src.analisis import (top_generos, top_plataformas,
                           top_publishers, ventas_por_anio,
                           comparacion_regiones,
                           resumen_ejecutivo)
from src.visualizaciones import dashboard_videojuegos

df = cargar_datos('data/vgsales.csv')

generos = top_generos(df)
plataformas = top_plataformas(df)
publishers = top_publishers(df)
anio = ventas_por_anio(df)
regiones = comparacion_regiones(df)

dashboard_videojuegos(generos, plataformas, publishers, anio, regiones, df)

print(resumen_ejecutivo(df))