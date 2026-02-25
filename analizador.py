import json
from json import JSONDecodeError

def cargar_datos():
    try:
        with open("logs.json", "r") as logs:
           return json.load(logs)
    except (FileNotFoundError,JSONDecodeError):
        return []

def analizador(logs):
    analisis = {
        "total_de_eventos" : len(logs),
        "accesos_exitosos" : 0,
        "intentos_fallidos" : 0,
        "cuentas_bloqueadas" : 0,
        "cuentas_inexistentes" : 0
    }
    for eventos in logs:
        if eventos["tipo_evento"] == "ACCESO_EXITOSO":
            analisis["accesos_exitosos"] += 1
        elif eventos["tipo_evento"] == "INTENTO_ACCEDER":
            analisis["intentos_fallidos"] += 1
        elif eventos["tipo_evento"] == "CUENTA_BLOQUEADA":
            analisis["cuentas_bloqueadas"] += 1
        elif eventos["tipo_evento"] == "CUENTA_INEXISTENTE":
            analisis["cuentas_inexistentes"] += 1

    return analisis