import pandas as pd

# Crea el DataFrame con 6 empleados: sustituye los ? y los 0
# por los valores que da el enunciado
empleados = pd.DataFrame({
    'nombre': ['Ana', 'Carlos', 'Lucía', 'Pedro', 'María', 'Jorge'],
    'departamento': ['Ingeniería', 'Marketing', 'Ingeniería', 'Ventas', 'Ingeniería', 'Marketing'],
    'salario': [55000, 38000, 62000, 35000, 48000, 41000],
    'antiguedad_anios': [3, 5, 7, 2, 4, 6],
})

# Filtra: departamento == 'Ingeniería' AND salario > 40000
filtrados = empleados[
    (empleados['departamento'] == 'Ingeniería') & 
    (empleados['salario'] >40000)
] # <- añade el filtro aquí

print(filtrados)