from app.repositorios.repositorio_tareas import RepositorioTareas
from app.servicios.servicio_ia import ServicioIA

class ServicioTareas:
    """
    Capa de Negocio (Domain Services).
    Contiene la lógica de negocio, validaciones, coordinación de IA y llamadas al repositorio.
    """

    def __init__(self, repositorio=None, servicio_ia=None):
        self.repositorio = repositorio or RepositorioTareas()
        self.servicio_ia = servicio_ia or ServicioIA()

    def obtener_todas_las_tareas(self):
        return self.repositorio.obtener_todas()

    def obtener_tarea_por_id(self, id_tarea):
        tarea = self.repositorio.obtener_por_id(id_tarea)
        if not tarea:
            raise ValueError(f"No se encontró la tarea con ID {id_tarea}.")
        return tarea

    def crear_nueva_tarea(self, datos):
        titulo = datos.get('titulo')
        descripcion = datos.get('descripcion', '')
        prioridad = datos.get('prioridad', 'Media')
        fecha_vencimiento = datos.get('fecha_vencimiento')

        if not titulo or not titulo.strip():
            raise ValueError("El título de la tarea es obligatorio.")

        prioridades_validas = ['Alta', 'Media', 'Baja']
        if prioridad not in prioridades_validas:
            raise ValueError(f"La prioridad debe ser una de las siguientes: {', '.join(prioridades_validas)}.")

        # Generar sugerencia de IA
        sugerencia_ia = self.servicio_ia.generar_sugerencia_tarea(titulo.strip(), descripcion, prioridad)

        id_generado = self.repositorio.crear(
            titulo=titulo.strip(),
            descripcion=descripcion.strip() if descripcion else None,
            prioridad=prioridad,
            fecha_vencimiento=fecha_vencimiento,
            sugerencia_ia=sugerencia_ia
        )

        return self.obtener_tarea_por_id(id_generado)

    def eliminar_tarea(self, id_tarea):
        # Validar existencia antes de eliminar
        self.obtener_tarea_por_id(id_tarea)
        return self.repositorio.eliminar(id_tarea)

    def actualizar_tarea(self, id_tarea, datos):
        tarea_existente = self.obtener_tarea_por_id(id_tarea)
        titulo = datos.get('titulo', tarea_existente['Titulo'])
        descripcion = datos.get('descripcion', tarea_existente['Descripcion'])
        estado = datos.get('estado', tarea_existente['Estado'])
        prioridad = datos.get('prioridad', tarea_existente['Prioridad'])
        fecha_vencimiento = datos.get('fecha_vencimiento', tarea_existente['FechaVencimiento'])
        sugerencia_ia = datos.get('sugerencia_ia', tarea_existente['SugerenciaIA'])

        self.repositorio.actualizar(
            id_tarea=id_tarea,
            titulo=titulo,
            descripcion=descripcion,
            estado=estado,
            prioridad=prioridad,
            fecha_vencimiento=fecha_vencimiento,
            sugerencia_ia=sugerencia_ia
        )
        return self.obtener_tarea_por_id(id_tarea)

