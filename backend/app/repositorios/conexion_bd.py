import pyodbc
from app.configuracion import Configuracion

def obtener_conexion_bd():
    """
    Establece y retorna una conexión a la base de datos SQL Server Express
    utilizando pyodbc y autenticación de Windows.
    """
    cadena_conexion = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={Configuracion.SERVIDOR_BD};"
        f"DATABASE={Configuracion.NOMBRE_BD};"
        f"Trusted_Connection=yes;"
    )
    return pyodbc.connect(cadena_conexion)
