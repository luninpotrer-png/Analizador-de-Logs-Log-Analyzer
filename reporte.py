from datetime import datetime
import json

def mostrar_datos(analisis):
        print("\n========== REPORTE DE DATOS =================")
        print(f"Fecha : {datetime.now().strftime("%Y-%m-%d")}")
        print(f"Total de Eventos : {analisis['total_de_eventos']}")
        print(f"Accesos Exitosos : {analisis['accesos_exitosos']}")
        print(f"Intentos Fallidos : {analisis['intentos_fallidos']}")
        print(f"Cuentas Bloqueadas : {analisis['cuentas_bloqueadas']}")
        print(f"Cuentas Inexistentes : {analisis['cuentas_inexistentes']}")
        print("================================================")

def guardar_reporte(analisis):
    reporte = {
        "fecha" : datetime.now().strftime("%Y-%m-%d | %H-%M-%S"),
        "total_de_eventos" : analisis["total_de_eventos"],
        "acceso_exitoso" : analisis["accesos_exitosos"],
        "intentos_fallidos" : analisis["intentos_fallidos"],
        "cuentas_bloqueadas" : analisis["cuentas_bloqueadas"],
        "cuentas_inexistentes" : analisis["cuentas_inexistentes"],
        "alertas" : []
    }
    if analisis["intentos_fallidos"] > 3:
        reporte["alertas"].append("ALERTA POR MULTIPLES INTENTOS FALLIDOS")
    if analisis["cuentas_bloqueadas"] > 0:
        reporte["alertas"].append("ALERTA EXISTEN CUENTAS BLOQUEADAS")
    if analisis["cuentas_inexistentes"] > 0:
        reporte["alertas"].append("ALERTA INTENTO DE ACCEDER DESDE UNA CUENTAS NO EXISTENTE")

    with open("reporte.json", "w") as r:
        json.dump(reporte, r, indent=4)
    print("reporte guardado en reporte.json!")