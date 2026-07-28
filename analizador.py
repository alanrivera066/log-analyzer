from datetime import datetime


with open("logs.txt", "r") as archivo:
    conteo = {}
    conteo_={}

    for linea in archivo:
        if "FAILED" in linea:
            ip = linea.split()[0]
            if ip in conteo:
                conteo[ip] +=1
            else:
                conteo[ip] = 1
        if "SUCCESS" in linea:
                    ip = linea.split()[0]
                    if ip in conteo_:
                        conteo_[ip] +=1
                    else:
                        conteo_[ip] = 1
    ahora = datetime.now()
    print(f"Reporte generado: {ahora}")
    for ip in conteo:
        if conteo[ip] > 3:
            print(f"IP SOSPECHOSA: {ip} tuvo {conteo[ip]} intentos fallidos")
        elif conteo[ip] <=3:
            print(f"{ip} tuvo {conteo[ip]} intentos fallidos")
    print("Accesos exitosos:")
    for ip in conteo_:
        print(f"{ip} tuvo {conteo_[ip]} accesos exitosos")
            