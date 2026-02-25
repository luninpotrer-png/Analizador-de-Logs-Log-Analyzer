from reporte import guardar_reporte
from reporte import mostrar_datos
from analizador import cargar_datos,analizador

logs = cargar_datos()
resultado = analizador(logs)
mostrar_datos(resultado)
guardar_reporte(resultado)