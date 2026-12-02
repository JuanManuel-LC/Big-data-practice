import pandas as pd

empleados = pd.DataFrame({
    'nombre': ['Ana', 'Carlos', 'Lucía', 'Pedro', 'María', 'Jorge'],
    'departamento': ['Ingeniería', 'Marketing', 'Ingeniería', 'Ventas', 'Ingeniería', 'Marketing'],
    'salario': [55000, 38000, 62000, 45000, 48000, 41000],
    'antiguedad_anios': [3, 5, 7, 2, 4, 6]
})

# Agrupa por departamento y calcula media de salario y antigüedad
resumen = empleados.groupby('departamento')[['salario', 'antiguedad_anios']].mean().sort_values('salario', ascending=False)  # <- .groupby(...)[[...]].mean().sort_values(...)

print(resumen)