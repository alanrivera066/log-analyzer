# Log Analyzer

Script en Python para analizar logs de acceso y detectar IPs con comportamiento sospechoso.

## ¿Qué hace?
- Lee logs desde un archivo externo
- Detecta intentos fallidos de login
- Cuenta intentos por IP
- Genera alerta para IPs con más de 3 intentos fallidos
- Reporta con fecha y hora del análisis

## Tecnologías
- Python 3.x

## Uso
```bash
python analizador.py
```

## Ejemplo de output
```
Reporte generado: 2026-07-27 16:09:06
⚠️ IP SOSPECHOSA: 192.168.1.1 tuvo 4 intentos fallidos
185.220.101.5 tuvo 3 intentos fallidos
```
