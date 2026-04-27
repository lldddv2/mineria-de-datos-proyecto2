ENDPONT="https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync?request=doQuery&lang=ADQL&format=csv&query="

QUERY="""
SELECT Source, RA_ICRS, DE_ICRS, pmRA, pmDE, Gmag, BPmag, RPmag FROM \"I/355/gaiadr3\" WHERE 1=CONTAINS(POINT('ICRS', RA_ICRS, DE_ICRS), CIRCLE('ICRS', 201.6968, -47.479472, 0.5))
"""
FILE_NAME="omega_bruto.csv"

QUERY_FORMAT=$(echo $QUERY | sed 's/ /+/g')

URL="$ENDPONT$QUERY_FORMAT"

wget -q -O $FILE_NAME $URL
