import matplotlib.pyplot as plt

def dashboard_videojuegos(generos, plataformas, publishers, ventas_anio, regiones, df):
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    fig.suptitle('Análisis Global de Videojuegos', fontsize=18)

    # Gráfica 1 - Géneros
    generos.plot(kind='bar', ax=axes[0, 0], color='steelblue')
    axes[0, 0].set_title('Ventas por Género')
    axes[0, 0].set_xlabel('')
    axes[0, 0].set_ylabel('Millones de copias')
    axes[0, 0].tick_params(axis='x', rotation=45)

    # Gráfica 2 - Plataformas
    plataformas.plot(kind='bar', ax=axes[0, 1], color='coral')
    axes[0, 1].set_title('Top 10 Plataformas')
    axes[0, 1].set_xlabel('')
    axes[0, 1].set_ylabel('Millones de copias')
    axes[0, 1].tick_params(axis='x', rotation=45)

    # Gráfica 3 - Publishers
    publishers.plot(kind='bar', ax=axes[0, 2], color='green')
    axes[0, 2].set_title('Top 10 Publishers')
    axes[0, 2].set_xlabel('')
    axes[0, 2].set_ylabel('Millones de copias')
    axes[0, 2].tick_params(axis='x', rotation=45)

    # Gráfica 4 - Ventas por año
    ventas_anio.plot(kind='line', ax=axes[1, 0], color='purple', marker='o')
    axes[1, 0].set_title('Evolución de Ventas por Año')
    axes[1, 0].set_xlabel('Año')
    axes[1, 0].set_ylabel('Millones de copias')

    # Gráfica 5 - Regiones (torta)
    axes[1, 1].pie(regiones.values(), labels=regiones.keys(), autopct='%1.1f%%')
    axes[1, 1].set_title('Ventas por Región')

    # Gráfica 6 - Top 10 juegos más vendidos
    top10 = df.nlargest(10, 'Global_Sales').set_index('Name')['Global_Sales']
    top10.plot(kind='barh', ax=axes[1, 2], color='orange')
    axes[1, 2].set_title('Top 10 Juegos más Vendidos')
    axes[1, 2].set_xlabel('Millones de copias')

    plt.tight_layout()
    plt.savefig('outputs/dashboard_videojuegos.png')
    plt.show()