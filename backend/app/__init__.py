import os
from flask import Flask, send_from_directory
from flask_cors import CORS

def crear_aplicacion():
    """
    Factory de la Aplicación Flask.
    Configura extensiones, sirve el frontend desacoplado y registra Blueprints.
    """
    directorio_frontend = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'frontend'))
    directorio_publico = os.path.join(directorio_frontend, 'public')

    app = Flask(__name__, static_folder=directorio_frontend, static_url_path='')
    CORS(app)

    @app.route('/')
    def index():
        return send_from_directory(directorio_publico, 'index.html')

    # Registro de Blueprints (Controladores / Capa de Presentación)
    from app.controladores.controlador_tareas import rutas_tareas
    app.register_blueprint(rutas_tareas)

    return app
