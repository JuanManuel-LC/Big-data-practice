# Los 5 métodos de inspección que usarás siempre
# Ojo: en un cuaderno Jupyter basta escribir df.head() y se muestra sola.
# En un script hay que poner print() — un script solo escribe lo que le mandas.
import pandas as pd
from dataframe1 import ventas

df = ventas

# 1. Primeras filas — ¿qué pinta tienen los datos?
print("Desde aqui esta el Head del DataFrame")
print(df.head())
print("-" * 50)

# 2. Forma — ¿cuántas filas y columnas?
print(f"\nShape: {df.shape}")

# 3. Tipos de dato — ¿los números son números?
print(df.dtypes)

# 4. Resumen estadístico — ¿hay valores raros?
print(df.describe())

# 5. Nulos — ¿falta información?
print(df.isnull().sum())