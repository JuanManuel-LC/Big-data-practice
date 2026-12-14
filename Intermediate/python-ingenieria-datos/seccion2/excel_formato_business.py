import pandas as pd

# Leer la primera hoja
df = pd.read_excel('informe_financiero.xlsx')

# Leer una hoja especifica
df = pd.read_excel('informe_financiero.xlsx', sheet_name='Q4_2024')

# Leer todas las hojas ---> devuelve un diccionario {nombre_hoja: DataFrame}
todas = pd.read_excel('informe_financiero.xlsx', sheet_name=None)
for nombre, datos in todas.items():
    print(f"Hoja '{nombre}': {datos.shape}")

# Saltas filas de cabecera decorativa
df = pd.read_excel(
    'informe_financiero.xlsx',
    header=2,   # La fila 3 es la cabecera real (0-index)
    usecols='B:F'   # Solo columnas B a F
)