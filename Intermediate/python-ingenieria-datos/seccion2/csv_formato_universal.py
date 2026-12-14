import pandas as pd

# Lectura basica - funciona si tienes suerte
df = pd.read_csv('ventas.csv')

# Lectura defesiva - para el mundo real
df = pd.read_csv(
    'ventas_europa.csv',
    sep=';',
    encoding='latin-1',
    parse_dates=['fecha'],
    decimals=',',
    thousands='.',
    na_values=['N/A', '-', ''],
    dtype={'codigo_postal': str}
)

print(df.head())
print(df.dtypes)

# Para tener en cuenta

#Trampa clásica: códigos postales, teléfonos y 
# IDs que empiezan por 0 (como 08001 Barcelona). Si Pandas los 
# interpreta como números, el 0 desaparece y 08001 se convierte en 
# 8001. SIEMPRE usa dtype={"columna": str} para columnas con ceros a la 
# izquierda.

#Cuidado al combinar parámetros. thousands="." le dice a Pandas que 
# el punto separa los miles. Si tus fechas también 
# llevan puntos — 05.03.2024, como en media Europa — y te olvidas de 
# meter esa columna en parse_dates, Pandas se come los puntos y te 
# deja 5032024. Un número entero donde debía haber una fecha, sin un 
# solo error por medio. Cuando un CSV lleva puntos en las fechas Y en 
# los números, parse_dates no es opcional.