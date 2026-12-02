import pandas as pd

empleados = pd.DataFrame({
    'nombre': ['Ana', 'Carlos', 'Lucía', 'Pedro', 'María', 'Jorge'],
    'departamento': ['Ingeniería', 'Marketing', 'Ingeniería', 'Ventas', 'Ingeniería', 'Marketing'],
    'salario': [55000, 38000, 62000, 45000, 48000, 41000],
    'antiguedad_anios': [3, 5, 7, 2, 4, 6]
})

# Calcula bonus = salario * 0.10 * antiguedad_anios
# Muestra top 3 por bonus descendente
empleados['bonus'] = empleados['salario'] * 0.10 * empleados['antiguedad_anios']                      # <- salario * 0.10 * antiguedad_anios
top3 = empleados.nlargest(3, 'bonus')[['nombre', 'bonus']]       # <- quédate con el top 3 usando nlargest
print(top3)