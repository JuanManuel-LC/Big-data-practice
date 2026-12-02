# DataFrame vs Series: la diferencia clave

# Un DataFrame es una tabla (2D). Una Series es una columna (1D). 
# Cuando seleccionas una sola columna de un DataFrame, obtienes una Series. 
# Cuando seleccionas varias, obtienes otro DataFrame. 
# Es como la diferencia entre una fila de Excel y la hoja entera.

from dataframe1 import ventas

# Esto devuelve una Series (1D)
precios = ventas['precio']
print(type(precios))

# Esto devuelve un DataFrame (2D)
subset = ventas[['producto', 'precio']] 
print(type(subset))

# Las series tienen metodos numericos directos
print(f"Media: {precios.mean()}")
print(f"Maximo: {precios.max()}")
print(f"Minimo: {precios.min()}")