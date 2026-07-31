import os
from dotenv import load_dotenv

load_dotenv()

class Configuracion:
    PUERTO = int(os.getenv('PUERTO', 5000))
    SERVIDOR_BD = os.getenv('SERVIDOR_BD', r'WIN-000FQFG8401\SQLEXPRESS')
    NOMBRE_BD = os.getenv('NOMBRE_BD', 'GestorTareasIA_DB')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

    