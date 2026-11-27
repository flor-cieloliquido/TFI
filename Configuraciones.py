import os
from datetime import datetime


RUTA_DB = "inventario.db"
CARPETA_LOGS = "logs"
RUTA_LOG = f"{CARPETA_LOGS}/inventario.log"

os.makedirs(CARPETA_LOGS,exist_ok=True)


def registrar_log(nivel, mensaje):
    """ Agrega una linea al archivo.log indicando el historial de acciones
    """
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"{fecha_hora} | {nivel} | {mensaje}\n"
    archivo = open(RUTA_LOG, "a", encoding="utf-8")
    archivo.write(linea)
    archivo.close()