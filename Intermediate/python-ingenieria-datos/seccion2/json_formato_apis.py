import pandas as pd

#JSON plano (cada elemento = una fila) - facil
df = pd.read_json('usuario.json')

# JSON anidado - necesitas aplanarlo
import json

with open('pedidos_api.json') as f:
    data = json.load(f)

# Si la estructura es [{"id": 1, "cliente": {"nombre": "Ana", "ciudad": "Madrid"}, "total": 150}]
df = pd.json_normalize(
    data,
    sep='_' # cliente.nombre ---> cliente_nombre
)

print(df.columns.tolist())
# ['id', 'total', 'cliente_nombre', 'cliente_ciudad']