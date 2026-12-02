# Operaciones básicas: seleccionar, filtrar, agregar
import pandas as pd
from dataframe1 import ventas

# SELECCIONAR una columna (como SELECT columna FROM tabla)
#print(ventas['producto'])

# FILTRAR filas (como WHERE)
caros = ventas[ventas['precio'] > 100]
#print(caros)

# AGREGAR (como GROUP BY + SUM)
por_categoria = ventas.groupby('categoria')['precio'].mean()
#print(por_categoria)


# Crear columna calculada
ventas['ingresos'] = ventas['precio'] * ventas['unidades_vendidas']
print(ventas[['producto', 'ingresos']].sort_values('ingresos', ascending=False))

print(ventas)