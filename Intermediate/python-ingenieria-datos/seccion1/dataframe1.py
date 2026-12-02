import pandas as pd

# Crear un Dataframe desde un diccionario
ventas = pd.DataFrame({
    'producto': ['Laptop', 'Mouse', 'Teclado', 'Monitor', 'Webcam'],
    'categoria': ['Electronica', 'Perifericos', 'Perifericos', 'Electronica', 'Perifericos'],
    'precio': [1200, 25, 46, 360, 60],
    'unidades_vendidas': [150, 2000, 800, 300, 500]
})

# Ver las primeras filas
print(ventas)
print(f"\nForma: {ventas.shape}") # (filas, columnas)
print(f"\nColumnas: {list(ventas.columns)}")