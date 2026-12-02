## Resumen: lo que te llevas de aquí
1. Un DataFrame son tres cosas: índice, columnas y datos. Cada columna es una Series, y una Series es lo que obtienes al seleccionar una sola columna. Si te acuerdas de esto, la mitad de los errores de pandas se explican solos: casi siempre es que tenías una Series donde creías tener un DataFrame, o al revés.

2. Lo que sabes de SQL se traduce casi entero. Seleccionar es df["columna"], filtrar es df[df["col"] > x], agrupar y agregar es df.groupby("col")["otra"].mean(). La lógica es la misma; solo cambia cómo se escribe.

3. Los cinco comandos de inspección van siempre primero, antes de calcular nada: .head(), .shape, .dtypes, .describe() y .isnull().sum(). Son treinta segundos y te ahorran presentar un informe con una columna de números que en realidad era texto.

4. Pandas lo carga todo en memoria. Es su gran ventaja — por eso es rápido — y su límite. Con ficheros de más de uno o dos gigas, toca otra herramienta.