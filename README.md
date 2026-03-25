# 🎮 Analizador de Videojuegos (Video Games Sales from Kaggle)

Proyecto de análisis de datos desarrollado en Python que permite visualizar y entender patrones sobre las ventas y entidades que controlan el mundo de los videojuegos.

## 🛠️ Tecnologías utilizadas
- Python 3
- Pandas
- Matplotlib

## 📂 Fuente de datos
- Dataset: [Video Game Sales - Kaggle](https://www.kaggle.com/datasets/gregorut/videogamesales)

## 📁 Estructura del proyecto
analisis-videojuegos/
├── data/                   # Datos en formato CSV
├── src/
│   ├── carga_datos.py      # Carga y limpieza de datos
│   ├── analisis.py         # Cálculos y métricas
│   ├── visualizaciones.py  # Generación de gráficas
│   └── __init__.py
├── outputs/                # Gráficas exportadas
├── assets/
├── main.py                 # Punto de entrada
└── README.md

## 📈 ¿Qué hace este proyecto?
- Carga y limpia un dataset real de 16,598 videojuegos de Kaggle
- Calcula métricas clave: publisher dominante, género más vendido, año pico
- Genera un dashboard con 6 visualizaciones simultáneas
- Analiza ventas por región, plataforma, género y evolución temporal
- Exporta las gráficas automáticamente como imágenes

## 🚀 Cómo ejecutarlo
1. Instalar dependencias
pip install pandas matplotlib
2. Ejecutar
python main.py

## 💡 Conclusiones
- Nintendo domina el mercado casi duplicando en ventas a su competidor más cercano, Electronic Arts
- El pico histórico de ventas fue entre 2006 y 2010, alcanzando ~700 millones de copias vendidas
- Norteamérica representa la región con mayor consumo, con amplia diferencia sobre Europa y Japón
- Wii Sports es el juego más vendido, impulsado por su inclusión con la consola Wii, no por mérito propio

## 📸 Vista previa
![Dashboard videojuegos](assets/dashboard_videojuegos.png)