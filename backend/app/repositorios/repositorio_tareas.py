from app.repositorios.conexion_bd import obtener_conexion_bd

class RepositorioTareas:
    """
    Capa de Acceso a Datos / Infraestructura.
    Maneja la ejecución de Stored Procedures y consultas en SQL Server Express.
    """

    def obtener_todas(self):
        conexion = obtener_conexion_bd()
        cursor = conexion.cursor()
        try:
            cursor.execute("EXEC dbo.sp_ObtenerTareas")
            filas = cursor.fetchall()
            columnas = [columna[0] for columna in cursor.description]
            tareas = [dict(zip(columnas, fila)) for fila in filas]
            return tareas
        finally:
            cursor.close()
            conexion.close()

    def obtener_por_id(self, id_tarea):
        conexion = obtener_conexion_bd()
        cursor = conexion.cursor()
        try:
            cursor.execute("EXEC dbo.sp_ObtenerTareaPorId @IdTarea=?", (id_tarea,))
            fila = cursor.fetchone()
            if not fila:
                return None
            columnas = [columna[0] for columna in cursor.description]
            return dict(zip(columnas, fila))
        finally:
            cursor.close()
            conexion.close()

    def crear(self, titulo, descripcion=None, prioridad='Media', fecha_vencimiento=None, sugerencia_ia=None):
        conexion = obtener_conexion_bd()
        cursor = conexion.cursor()
        try:
            cursor.execute(
                "EXEC dbo.sp_CrearTarea @Titulo=?, @Descripcion=?, @Prioridad=?, @FechaVencimiento=?, @SugerenciaIA=?",
                (titulo, descripcion, prioridad, fecha_vencimiento, sugerencia_ia)
            )
            nuevo_id = cursor.fetchone()[0]
            conexion.commit()
            return int(nuevo_id)
        finally:
            cursor.close()
            conexion.close()

    def actualizar(self, id_tarea, titulo, descripcion, estado, prioridad, fecha_vencimiento=None, sugerencia_ia=None):
        conexion = obtener_conexion_bd()
        cursor = conexion.cursor()
        try:
            cursor.execute(
                "EXEC dbo.sp_ActualizarTarea @IdTarea=?, @Titulo=?, @Descripcion=?, @Estado=?, @Prioridad=?, @FechaVencimiento=?, @SugerenciaIA=?",
                (id_tarea, titulo, descripcion, estado, prioridad, fecha_vencimiento, sugerencia_ia)
            )
            conexion.commit()
            return True
        finally:
            cursor.close()
            conexion.close()

    def eliminar(self, id_tarea):
        conexion = obtener_conexion_bd()
        cursor = conexion.cursor()
        try:
            cursor.execute("EXEC dbo.sp_EliminarTarea @IdTarea=?", (id_tarea,))
            conexion.commit()
            return True
        finally:
            cursor.close()
            conexion.close()
