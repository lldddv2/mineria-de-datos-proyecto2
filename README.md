# Arqueología Galáctica y el Misterio de Omega Centauri

## Enunciado
Omega Centauri no es un cúmulo globular ordinario. Muchos astrónomos creen que es el núcleo remanente de una galaxia enana que fue devorada por nuestra Vía Láctea hace miles de millones de años. Para probar esto, debemos separar las estrellas que pertenecen al cúmulo de las estrellas de la Vía Láctea que simplemente se cruzan visualmente frente a él. Lo haremos usando "Cinemática" (su movimiento en el cielo).

## Desarrollo
### Definición de coordenadas
Empezaremos por definir las coordenadas de Omega Centauri (NGC 5139). Consultando en la interfaz web de SIMBAD las coordenadas de [Omega Centauri (NGC 5139)](https://simbad.cds.unistra.fr/simbad/sim-id?Ident=Omega+Centauri), obtenemos en J2000, que: RA = 13h 26m 47.28s y DEC = -47° 28' 46.1". Sin embargo, no es posible hacer una consulta partiendo de aquí, debemos convertirlo a grados decimales para hacer las consultas en las bases de datos.


coordenada | Original (De [SIMBAD](https://simbad.cds.unistra.fr/simbad/sim-id?Ident=Omega+Centauri)) | Forma decimal | Grados decimales
--- | --- | --- | --- 
RA | 13h 26m 47.28s | 13.446467h | 201.6968
DEC | -47° 28' 46.1" | -47.479472° | -47.479472

Los grados decimales son los que nos sirven para la consulta. 

### Consulta, limpieza y persistencia de la información

Teniendo las coordenadas del centro de la región que queremos estudiar, mediante ADQL podemos realizar una consulta de la información, consideramos una apertura de 0.5 grados. En este caso, hacemos uso de VIZIER para consultar la información, en particular, la base de datos de Gaia DR3, que es la que nos proporciona la información de las estrellas. La consulta es la siguiente:

```SQL
SELECT Source, RA_ICRS, DE_ICRS, pmRA, pmDE, Gmag, BPmag, RPmag 
FROM \"I/355/gaiadr3\" 
WHERE 1=CONTAINS(
    POINT('ICRS', RA_ICRS, DE_ICRS), 
    CIRCLE('ICRS', 201.6968, -47.479472, 0.5)
    )
```

Esta información se guarda en un archivo CSV para su posterior análisis. (ver código en `1_descarga_omega_sh.py`)

Luego de haber realizado la consulta, creamos un script de Python que nos permite limpiar la información obtenida eliminando las filas con valores nulos, y luego guardando en un archivo llamado `arqueologia.db` para facilitar consultas SQL. La información se guardó en una tabla llamada `estrellas`. (ver código en `2_crear_db.py`) 

### Análisis

#### Identificación de las estrellas de interés mediante su movimiento propio

La figura 1 muestra los resultados obtenidos, aunque hay que tomar en cuenta que, por la dispersión, se limitaron los ejes a un rango de $[-15, 5]$ en ambos ejes. Dado que queremos identificar la región más densa, determinamos de forma visual que la región de interés (Racimo) se encuentra en el recuadro delimitado por $\text{pmRA} \in [-6.5, 0]$ y $\text{pmDE} \in [-10, -3.5]$.

![Proper motion](figures/proper_motion.jpg)
***Figura 1**: Movimiento propio de las estrellas de la región de Omega Centauri. El recuadro indica la región interior de interés (Racimo) de movimiento propio (pm), $\text{pmRA} \in [-6.5, 0]$ y $\text{pmDE} \in [-10, -3.5]$. La $X$ roja indica el origen.*

Aunque a priori se observa una tendencia circular, y parece una opción más natural hacer dicha demarcación, como ya se ha creado la base de datos, no es posible hacer consultas ADQL con regiones circulares; por ende, se optó por hacer una demarcación rectangular. Dado que se exigía explícitamente el uso de una consulta SQL, no se filtró con ninguna otra regla aparte de la demarcación rectangular.

La consulta SQL para obtener las estrellas del racimo es la siguiente:

```SQL
SELECT * FROM estrellas WHERE 
pmRA >= -6.5 AND 
pmRA <= 0 AND 
pmDE >= -10 AND 
pmDE <= -3.5
```

#### Diagramas color magnitud
Con la primera consulta, sin filtrar el racimo, procedemos a graficar el diagrama color-magnitud (HR) de las estrellas del racimo (ver el código en `3_analisis.py`). La figura 2 da cuenta de los resultados. 

![HR](figures/HR.jpg)
***Figura 2**: Diagrama color-magnitud (HR) de las estrellas del racimo. El eje $X$ es el índice de color (BP - RP) y el eje $Y$ es la magnitud G.* 

Dada la dispersión observada por el movimiento propio, es entendible que la figura tenga tanta variabilidad en los datos, pues la naturaleza de las estrellas es muy diversa.

![HR_filtered](figures/HR_filtered.jpg)
***Figura 3**: Diagrama color-magnitud (HR) de las estrellas del racimo filtrando por el movimiento propio. El eje $X$ es el índice de color (BP - RP) y el eje $Y$ es la magnitud G.*

Por lo tanto, es de esperar, como se ve en la figura 3, que al filtrar por el movimiento propio, se reduzca la dispersión y se pueda observar una tendencia más clara.

Más aún, podemos ver en una misma gráfica las estrellas filtradas y las no filtradas, en el diagrama color-magnitud, para comparar la diferencia entre ambas. 

![HR_comparison](figures/HR_comparison.jpg)
***Figura 4**: Diagrama color-magnitud (HR) de las estrellas del racimo sin filtrar (en rojo) y filtrando por el movimiento propio (en negro). El eje $X$ es el índice de color (BP - RP) y el eje $Y$ es la magnitud G.*

Las diferencias se ven muy claras. De hecho, haciendo esta distinción, parece ser incluso posible determinar dos distribuciones diferentes, que pueden ser interpretadas como poblaciones distintas. Aunque, por la pobreza de un filtro tan simple, también se observan estrellas que podrían pertenecer a nuestro conjunto de estudio con mayor o menor probabilidad.

# Declaración de uso de IA
NO SE USO IA PARA LA CREACIÓN DE ESTE TRABAJO.

Se uso para:
- Aclarar dudas de porqué no funcionaban partes del código.
- Consultas.
- Corregir errores de ortografía en el README.md