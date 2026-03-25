def top_generos(df):
    return df.groupby('Genre')['Global_Sales'].sum().sort_values(ascending=False)

def top_plataformas(df):
    return df.groupby('Platform')['Global_Sales'].sum().sort_values(ascending=False).head(10)

def top_publishers(df):
    return df.groupby('Publisher')['Global_Sales'].sum().sort_values(ascending=False).head(10)

def ventas_por_anio(df):
    return df.groupby('Year')['Global_Sales'].sum().sort_values(ascending=True)

def comparacion_regiones(df):
    regiones = {
        'Norte America': df['NA_Sales'].sum(),
        'Europa': df['EU_Sales'].sum(),
        'Japon': df['JP_Sales'].sum(),
        'Otros': df['Other_Sales'].sum()
    }
    return regiones

def resumen_ejecutivo(df):
    print("\n===== RESUMEN EJECUTIVO =====")
    print(f"Total de juegos analizados: {len(df):,}")
    print(f"Total de ventas globales: {df['Global_Sales'].sum():,.2f} millones")
    print(f"Género más vendido: {df.groupby('Genre')['Global_Sales'].sum().idxmax()}")
    print(f"Plataforma más exitosa: {df.groupby('Platform')['Global_Sales'].sum().idxmax()}")
    print(f"Publisher dominante: {df.groupby('Publisher')['Global_Sales'].sum().idxmax()}")
    print(f"Año pico de ventas: {df.groupby('Year')['Global_Sales'].sum().idxmax()}")
    print(f"Juego más vendido: {df.loc[df['Global_Sales'].idxmax(), 'Name']}")