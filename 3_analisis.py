import numpy as np
import pandas as pd
import sqlite3 as sql
import matplotlib.pyplot as plt
import os, sys

# Path de las figuras
if not os.path.exists("figures"):
    os.mkdir("figures")

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$ Funciones auxiliares $$$$$$$$$$$$$$$$$$$$$$$$$$
def get_df_from_query(query, db_name="arqueologia.db"):
    connection = sql.connect(db_name)
    df = pd.read_sql_query(query, connection)
    connection.close()
    return df


def plot_HR_diagram(
    ax,
    color_index,
    mag,
    x_label="Color index (BP - RP) [mag]",
    y_label="G magnitude [mag]",
    color="k",
    invert=True,
    label=""
):
    ax.plot(color_index, mag, ".", c=color, markersize=0.5, label=label)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    if invert: ax.invert_yaxis()


# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$ Etapa exploratoria $$$$$$$$$$$$$$$$$$$$$$$$$$$$

# -------- Base de datos ----------
df_proper_motion = get_df_from_query("SELECT * FROM estrellas")
# ---------------------------------

# ---------- Analisis -------------
color_index1 = df_proper_motion["BPmag"] - df_proper_motion["RPmag"]

# ---------- Gráfica --------------
fig0, axs0 = plt.subplots(figsize=(6, 6))
plot_HR_diagram(axs0, color_index1, df_proper_motion["Gmag"])
fig0.savefig("figures/HR.jpg", dpi=300)

# ---------- Gráfica --------------
fig1, ax1 = plt.subplots(figsize=(6, 6))
### datos
ax1.scatter(
    df_proper_motion["pmRA"],
    df_proper_motion["pmDE"],
    s=0.1,
    c="k",
    marker="o",
    alpha=0.5,
)

### Analisis
##### Encerramos las estrellas del racimo a "OJO"
x_min, x_max = -15, 5
y_min, y_max = -15, 5

##### Coordenadas de los máximos
x1, x2 = -6.5, 0
y1, y2 = -3.5, -10


rectangle = np.array(
    [
        [x1, y1],
        [x2, y1],
        [x2, y2],
        [x1, y2],
        [x1, y1],
    ]
)
ax1.plot(rectangle[:, 0], rectangle[:, 1], "-b", label="Racimo")

ax1.plot([x_min, x_max], [y1, y1], "--b", alpha=0.5)
ax1.plot([x_min, x_max], [y2, y2], "--b", alpha=0.5)
ax1.plot([x1, x1], [y_min, y_max], "--b", alpha=0.5)
ax1.plot([x2, x2], [y_min, y_max], "--b", alpha=0.5)

ax1.text(x1, x_max + 0.1, f"{x1:.2f}", fontsize=8, color="b", ha="center")
ax1.text(x2, x_max + 0.1, f"{x2:.2f}", fontsize=8, color="b", ha="center")

ax1.text(y_max + 0.1, y1, f"{y1:.2f}", fontsize=8, color="b", va="center")
ax1.text(y_max + 0.1, y2, f"{y2:.2f}", fontsize=8, color="b", va="center")

##### (0, 0)
ax1.scatter([0], [0], marker="x", c="r", s=50, zorder=99)

### Aspecto
ax1.set_xlabel("Proper motion in RA [mas/yr]")
ax1.set_ylabel("Proper motion in DE [mas/yr]")

ax1.legend()

ax1.axis("equal")
ax1.set_xlim(x_min, x_max)
ax1.set_ylim(y_min, y_max)


### Guardamos la figura
fig1.savefig("figures/proper_motion.jpg", dpi=600)

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$

# $$$$$$$$$$$$$$$$$$$$$$$$$$$$ Filtro SQL  $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# -------- Base de datos ----------
df_stars = get_df_from_query(f"""
SELECT * FROM estrellas WHERE 
pmRA >= {x1} AND 
pmRA <= {x2} AND 
pmDE >= {y2} AND 
pmDE <= {y1}
""")
# ---------------------------------

# ---------- Analisis -------------
color_index2 = df_stars["BPmag"] - df_stars["RPmag"]

# ---------- Gráfica --------------
fig2, axs2 = plt.subplots(figsize=(6, 6))
plot_HR_diagram(axs2, color_index2, df_stars["Gmag"])
fig2.savefig("figures/HR_filtered.jpg", dpi=300)


#### Comparacion
fig3, axs3 = plt.subplots(figsize=(6, 6))
plot_HR_diagram(axs3, color_index1, df_proper_motion["Gmag"], color="r", label="All stars")
plot_HR_diagram(axs3, color_index2, df_stars["Gmag"], color="k", invert=False, label="Filtered stars")
axs3.legend()
fig3.savefig("figures/HR_comparison.jpg", dpi=300)