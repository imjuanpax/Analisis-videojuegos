import pandas as pd

def cargar_datos(ruta):
    df = pd.read_csv(ruta, encoding='utf-8')
    print("✅ Datos cargados correctamente")
    print(f"Filas: {df.shape[0]}")
    print(f"Columnas: {df.shape[1]}")
    print(f"\nColumnas disponibles:\n{df.columns.tolist()}")
    print(f"\nPrimeros 5 registros:")
    print(df.head())
    
    # ¿Cuántos datos faltantes hay?
    print(f"\nDatos faltantes por columna:")
    print(df.isnull().sum())

    # Eliminar filas con datos faltantes
    df = df.dropna()
    print(f"\nFilas después de limpiar: {df.shape[0]}")
    return df