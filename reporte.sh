echo "=== Reporte del Sistema ==="
echo "Fecha y hora actual:"
date
echo "Directorio actual:"
pwd
echo "Archivos en este directorio:"
ls
echo "Total de archivos:"
ls | wc -l
echo "=== Accesos fallidos ==="
grep "FAILED" logs.txt