from flask import Blueprint, jsonify, request
from app.servicios.servicio_tareas import ServicioTareas

rutas_tareas = Blueprint('rutas_tareas', __name__, url_prefix='/api/tareas')
servicio_tareas = ServicioTareas()

@rutas_tareas.route('', methods=['GET'])
def obtener_tareas():
    """
    Endpoint GET /api/tareas
    Retorna la lista completa de tareas procesadas por la Capa de Negocio.
    """
    try:
        tareas = servicio_tareas.obtener_todas_las_tareas()
        return jsonify({"exito": True, "datos": tareas}), 200
    except Exception as error:
        return jsonify({"exito": False, "error": str(error)}), 500

@rutas_tareas.route('/<int:id_tarea>', methods=['GET'])
def obtener_tarea(id_tarea):
    """
    Endpoint GET /api/tareas/<id>
    """
    try:
        tarea = servicio_tareas.obtener_tarea_por_id(id_tarea)
        return jsonify({"exito": True, "datos": tarea}), 200
    except ValueError as error_validacion:
        return jsonify({"exito": False, "error": str(error_validacion)}), 404
    except Exception as error:
        return jsonify({"exito": False, "error": str(error)}), 500

@rutas_tareas.route('', methods=['POST'])
def crear_tarea():
    """
    Endpoint POST /api/tareas
    Recibe payload JSON para crear una nueva tarea.
    """
    try:
        datos = request.get_json()
        if not datos:
            return jsonify({"exito": False, "error": "No se proporcionó cuerpo en formato JSON."}), 400

        nueva_tarea = servicio_tareas.crear_nueva_tarea(datos)
        return jsonify({"exito": True, "datos": nueva_tarea, "mensaje": "Tarea creada exitosamente."}), 201
    except ValueError as error_validacion:
        return jsonify({"exito": False, "error": str(error_validacion)}), 400
    except Exception as error:
        return jsonify({"exito": False, "error": str(error)}), 500

@rutas_tareas.route('/<int:id_tarea>', methods=['DELETE'])
def eliminar_tarea(id_tarea):
    """
    Endpoint DELETE /api/tareas/<id>
    """
    try:
        servicio_tareas.eliminar_tarea(id_tarea)
        return jsonify({"exito": True, "mensaje": f"Tarea con ID {id_tarea} eliminada correctamente."}), 200
    except ValueError as error_validacion:
        return jsonify({"exito": False, "error": str(error_validacion)}), 404
    except Exception as error:
        return jsonify({"exito": False, "error": str(error)}), 500

@rutas_tareas.route('/<int:id_tarea>', methods=['PUT'])
def actualizar_tarea(id_tarea):
    """
    Endpoint PUT /api/tareas/<id>
    """
    try:
        datos = request.get_json()
        if not datos:
            return jsonify({"exito": False, "error": "No se proporcionó cuerpo JSON."}), 400
        tarea_actualizada = servicio_tareas.actualizar_tarea(id_tarea, datos)
        return jsonify({"exito": True, "datos": tarea_actualizada, "mensaje": "Tarea actualizada."}), 200
    except ValueError as error_validacion:
        return jsonify({"exito": False, "error": str(error_validacion)}), 400
    except Exception as error:
        return jsonify({"exito": False, "error": str(error)}), 500

