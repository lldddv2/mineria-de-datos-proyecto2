import numpy as np
import pandas as pd
import sqlite3 as sql

# -------  Leemos el .csv ---------
df = pd.read_csv("omega_bruto.csv")
df = df.dropna()
# ---------------------------------

# -------- Base de datos ----------
### Conexion
db_name = "arqueologia.db"

connection = sql.connect(db_name)
cursor = connection.cursor()

### Creación de la base de dato
df.to_sql("estrellas", connection, if_exists="replace", index=False)

### Fin de conexión
connection.close()
# ----------------------------------
