import pandas as pd

df = pd.DataFrame({
    'id': [1, 2, 3, None, 5],
    'nombre': ['Ana', 'Carlos', None, 'Pedro', 'María'],
    'ventas': [1500.0, None, 3200.0, 800.0, 2100.0],
    'activo': [True, True, False, True, None]
})

# Escribe los 5 comandos de inspección:
print(df.head())        # <- .head() para los primeros, .shape, .dtypes, .describe(), .isnull().sum()
print(f"Shape: {df.shape}")
print(df.dtypes)
print(df.describe())
print(df.isnull().sum())