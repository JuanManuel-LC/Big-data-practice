## ¿Qué es DuckDB y por qué lo usamos aquí?
DuckDB es un motor de base de datos analítico creado en 2019 en el CWI (Centrum Wiskunde & Informatica) de Ámsterdam. A diferencia de PostgreSQL o MySQL — que necesitan un servidor corriendo, puertos abiertos, usuarios configurados — DuckDB es embebido: se ejecuta dentro de tu proceso. Cero configuración, cero servidor, cero dolores de cabeza. En esta plataforma, se ejecuta directamente en tu navegador gracias a WebAssembly.

¿Por qué no empezamos con PostgreSQL, como hace todo el mundo? Porque PostgreSQL es un motor transaccional (OLTP): está optimizado para que un cajero registre una venta, no para que un analista procese millones de filas. DuckDB es un motor analítico (OLAP): está optimizado exactamente para lo que tú vas a hacer — explorar datos, agregar, filtrar, cruzar tablas. Y habla el mismo SQL. Lo que aprendas aquí funciona casi igual en PostgreSQL, BigQuery, Redshift o cualquier otro motor — y cuando haya una diferencia que importa, te avisaré.


# Consejo de SENIOR!!

Consejo de senior: SELECT * es para explorar. En código que va a producción, siempre lista las columnas explícitamente. He visto pipelines romperse porque alguien añadió una columna de 10MB y el SELECT * empezó a devolver gigas de datos inesperados.

# Consejo de SENIOR!!

Error típico que verás al principio: poner comillas dobles en un texto ("Madrid" en vez de 'Madrid'). SQL interpreta las dobles como un nombre de columna, y el mensaje de error empieza por «Referenced column "Madrid"». En cuanto veas tu texto entre comillas dentro de un mensaje que habla de columnas, ya sabes: cambia las dobles por simples. Aprovecha además la línea de debajo: cuando el error ocurre dentro de un WHERE, DuckDB añade «Candidate bindings:» y te lista las columnas que SÍ existen en la tabla. Esa línea te va a sacar de casi todos los errores de nombre que cometas de aquí en adelante, no solo de éste.

## ¿Qué es una base de datos relacional?

Una base de datos relacional organiza la información en tablas. Cada tabla tiene columnas (los campos — nombre, email, edad) y filas (los registros — cada cliente individual). Las tablas se relacionan entre sí mediante claves. Piénsalo como un Excel con superpoderes: cada pestaña es una tabla, cada columna tiene un tipo fijo (texto, número, fecha) y puedes cruzar pestañas instantáneamente.

01. Tabla: una colección de datos sobre un tema (clientes, pedidos, productos).
02. Fila (registro): un elemento individual. Un cliente concreto, un pedido concreto.
03. Columna (campo): una propiedad. El nombre del cliente, la fecha del pedido.
04. Clave primaria (PK): el identificador único de cada fila. Nunca se repite.
05. Clave foránea (FK): una columna que apunta a la PK de otra tabla. Es el enlace entre tablas.

## Anatomía de una consulta SQL

▹ SELECT — lista las columnas que quieres ver en el resultado. Puedes poner * para "todas".
▹ FROM — indica de qué tabla lees los datos. Solo una tabla por ahora (luego veremos JOINs).
▹ WHERE — filtra filas que cumplen una condición. Es opcional: sin WHERE, obtienes TODAS las filas.
▹ El punto y coma (;) al final indica que la consulta terminó.

# Consejo de SENIR!!

Cuando ordenas por una columna que tiene huecos (valores que faltan), cada motor decide dónde los coloca. Aquí, con DuckDB, van al final. En PostgreSQL, cuando pides DESC los huecos van PRIMERO — la misma consulta que aquí te da los 5 pedidos más grandes, allí te devuelve pedidos sin importe. La solución: ORDER BY importe DESC NULLS LAST. Funciona igual en todos los motores. Cógelo como costumbre: siempre que ordenes por una columna que pueda tener huecos, escribe NULLS LAST.

## LIKE, BETWEEN e IN: filtros avanzados

- LIKE busca patrones dentro de un texto. El símbolo % significa «aquí puede haber cualquier cosa, o nada», y el _ significa «aquí hay exactamente un carácter». Así, 'A%' es «empieza por A», '%SQL%' es «contiene SQL en algún sitio» y '_a%' es «la segunda letra es una a».

- BETWEEN es un rango, y los dos extremos entran. precio BETWEEN 25 AND 80 incluye los productos que cuestan exactamente 25 y los que cuestan exactamente 80. Es lo mismo que escribir precio >= 25 AND precio <= 80, pero se lee mejor. Para fechas tiene una trampa que ya viste en la lección anterior; para números es seguro.

- IN es una lista de valores válidos para la misma columna. estado IN ('cancelado', 'devuelto') es lo mismo que estado = 'cancelado' OR estado = 'devuelto', y a partir de tres o cuatro valores la diferencia de legibilidad es enorme.

## Ordenar texto no es ordenar números
Fíjate en algo de los datos que tienes aquí. Hay tres cafeteras del mismo modelo, de 2, 6 y 12 tazas. Ordénalas por nombre y mira el resultado: primero sale «Cafetera Espresso 12», después la de 2 y al final la de 6. No es un fallo del motor. El nombre es texto, y el texto se ordena carácter a carácter: compara el «1» del 12 con el «2», el 1 va antes, y ahí acaba la comparación — el tamaño del número no se mira nunca. Es la razón por la que un listado de versiones ordenado alfabéticamente pone la 10 antes de la 9, y por la que un informe ordenado por un código de producto que lleva números dentro sale en un orden que nadie esperaba.

Este es el error de ordenación que más informes ha estropeado en la historia de los datos, y ahora ya lo has visto con tus ojos. Si algo tiene que ordenarse como número, tiene que estar guardado como número. Cuando te encuentres un código de factura como «F-9» y «F-10» en una columna de texto, ya sabes lo que va a pasar.

# Contar, sumar y promediar: funciones de agregación
Hasta ahora, tus consultas devuelven filas individuales: cada cliente, cada pedido, cada producto. Pero cuando el director financiero pregunta "¿cuánto vendimos este trimestre?", no quiere ver 14.000 filas de pedidos — quiere UN número. Cuando marketing pregunta "¿cuál es nuestro ticket medio?", espera una respuesta, no una tabla interminable. Las funciones de agregación son exactamente eso: toman N filas y las colapsan en un solo valor que responde una pregunta de negocio.

La analogía perfecta: imagina que tienes un montón de recibos de compra sobre la mesa. "Contar" los recibos es COUNT. "Sumar" todos los importes es SUM. "Calcular la media" es AVG. "Buscar el más alto" es MAX. Son operaciones que hacemos mentalmente con datos pequeños, pero que SQL ejecuta sobre millones de filas en milisegundos.

## Las 5 funciones de agregación fundamentales
▹ COUNT(*) — cuenta el número TOTAL de filas (incluye filas con NULLs)
▹ COUNT(columna) — cuenta filas donde esa columna NO es NULL
▹ COUNT(DISTINCT columna) — cuenta valores ÚNICOS (sin repetir)
▹ SUM(columna) — suma todos los valores numéricos de la columna
▹ AVG(columna) — media aritmética (ignora NULLs automáticamente)
▹ MAX(columna) — el valor más grande (funciona con números, fechas y texto)
▹ MIN(columna) — el valor más pequeño

## COUNT(*) vs COUNT(columna) vs COUNT(DISTINCT)
Esta es una distinción que separa a los juniors de los mids. COUNT tiene tres variantes con comportamientos muy diferentes, y confundirlas genera bugs sutiles en reportes financieros:

▹ COUNT(*): cuenta TODAS las filas, incluso las que tienen NULLs
▹ COUNT(ciudad): cuenta filas donde ciudad NO es NULL
    -- (habrá menos si hay clientes sin ciudad)
▹ COUNT(DISTINCT ciudad): ¿cuántas ciudades diferentes tenemos?

## SUM y AVG: cuidado con los tipos
SUM sube de tipo solo: si sumas una columna de enteros te devuelve un entero grande, así que no se desborda por mucho que sumes. Lo que sí desborda es forzar el resultado de vuelta a un entero normal con ::INTEGER — y eso no da un número raro, da un error y la consulta no corre. Así que no lo hagas. AVG, en cambio, devuelve un decimal con muchas cifras. Para eso está ROUND: ROUND(AVG(importe), 2) te lo deja en dos decimales. Y ojo, en dinero se redondea para MOSTRAR, nunca para calcular — redondea al final, en la última línea, no en medio.

# Consejo de SENIOR
UNION ALL: a veces necesitas apilar los resultados de varias queries en una sola tabla. UNION ALL combina dos SELECTs verticalmente (requisito: mismo número de columnas y tipos compatibles). Ejemplo: un SELECT para completados + UNION ALL + un SELECT para cancelados → una tabla con ambos. UNION ALL mantiene duplicados (más rápido); UNION sin ALL los elimina. Lo usarás en los ejercicios siguientes.


## WHERE vs HAVING: la diferencia clave
▹ WHERE filtra FILAS INDIVIDUALES antes de agrupar. Ejemplo: "solo pedidos completados".
▹ HAVING filtra GRUPOS después de agrupar. Ejemplo: "solo ciudades con más de 100 pedidos".
▹ WHERE no puede usar funciones de agregación (COUNT, SUM, AVG...).
▹ HAVING SÍ puede usar funciones de agregación — para eso existe.
▹ Puedes usar AMBOS en la misma query: WHERE reduce filas, luego HAVING reduce grupos.

## Orden de ejecución de SQL (modelo mental)
SQL NO se ejecuta en el orden en que lo escribes. El motor procesa las cláusulas en este orden interno, y entenderlo te ahorra muchos errores:

01. FROM — elige la tabla (o tablas con JOIN)
02. WHERE — filtra filas individuales
03. GROUP BY — agrupa las filas que pasaron el filtro
04. HAVING — filtra los grupos resultantes
05. SELECT — calcula las expresiones y columnas del resultado
06. ORDER BY — ordena el resultado final
07. LIMIT — recorta el número de filas devueltas