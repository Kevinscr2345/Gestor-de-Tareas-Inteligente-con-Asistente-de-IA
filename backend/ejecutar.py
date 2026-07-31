from app import crear_aplicacion
from app.configuracion import Configuracion

aplicacion = crear_aplicacion()

if __name__ == '__main__':
    print("==========================================================")
    print(" Gestor de Tareas Inteligente con Asistente de IA")
    print(f" Servidor BD: {Configuracion.SERVIDOR_BD}")
    print(f" Base de Datos: {Configuracion.NOMBRE_BD}")
    print("==========================================================")
    aplicacion.run(host='0.0.0.0', port=Configuracion.PUERTO, debug=True)
