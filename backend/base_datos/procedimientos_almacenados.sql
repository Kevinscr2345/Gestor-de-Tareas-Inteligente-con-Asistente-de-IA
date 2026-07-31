USE GestorTareasIA_DB;
GO

-- 1. SP: Obtener todas las tareas
IF OBJECT_ID('dbo.sp_ObtenerTareas', 'P') IS NOT NULL
    DROP PROCEDURE dbo.sp_ObtenerTareas;
GO

CREATE PROCEDURE dbo.sp_ObtenerTareas
AS
BEGIN
    SET NOCOUNT ON;
    
    SELECT 
        IdTarea,
        Titulo,
        Descripcion,
        Estado,
        Prioridad,
        FechaCreacion,
        FechaVencimiento,
        SugerenciaIA
    FROM dbo.Tareas
    ORDER BY 
        CASE Prioridad 
            WHEN 'Alta' THEN 1 
            WHEN 'Media' THEN 2 
            WHEN 'Baja' THEN 3 
            ELSE 4 
        END,
        FechaCreacion DESC;
END
GO

-- 2. SP: Obtener tarea por ID
IF OBJECT_ID('dbo.sp_ObtenerTareaPorId', 'P') IS NOT NULL
    DROP PROCEDURE dbo.sp_ObtenerTareaPorId;
GO

CREATE PROCEDURE dbo.sp_ObtenerTareaPorId
    @IdTarea INT
AS
BEGIN
    SET NOCOUNT ON;

    SELECT 
        IdTarea,
        Titulo,
        Descripcion,
        Estado,
        Prioridad,
        FechaCreacion,
        FechaVencimiento,
        SugerenciaIA
    FROM dbo.Tareas
    WHERE IdTarea = @IdTarea;
END
GO

-- 3. SP: Crear una nueva tarea
IF OBJECT_ID('dbo.sp_CrearTarea', 'P') IS NOT NULL
    DROP PROCEDURE dbo.sp_CrearTarea;
GO

CREATE PROCEDURE dbo.sp_CrearTarea
    @Titulo NVARCHAR(150),
    @Descripcion NVARCHAR(MAX) = NULL,
    @Prioridad NVARCHAR(20) = 'Media',
    @FechaVencimiento DATETIME = NULL,
    @SugerenciaIA NVARCHAR(MAX) = NULL
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO dbo.Tareas (Titulo, Descripcion, Estado, Prioridad, FechaVencimiento, SugerenciaIA)
    VALUES (@Titulo, @Descripcion, 'Pendiente', @Prioridad, @FechaVencimiento, @SugerenciaIA);

    -- Retorna el ID generado para la capa de datos
    SELECT SCOPE_IDENTITY() AS IdTareaGenerado;
END
GO

-- 4. SP: Actualizar estado, prioridad o detalles de una tarea
IF OBJECT_ID('dbo.sp_ActualizarTarea', 'P') IS NOT NULL
    DROP PROCEDURE dbo.sp_ActualizarTarea;
GO

CREATE PROCEDURE dbo.sp_ActualizarTarea
    @IdTarea INT,
    @Titulo NVARCHAR(150),
    @Descripcion NVARCHAR(MAX) = NULL,
    @Estado NVARCHAR(50),
    @Prioridad NVARCHAR(20),
    @FechaVencimiento DATETIME = NULL,
    @SugerenciaIA NVARCHAR(MAX) = NULL
AS
BEGIN
    SET NOCOUNT ON;

    UPDATE dbo.Tareas
    SET 
        Titulo = @Titulo,
        Descripcion = @Descripcion,
        Estado = @Estado,
        Prioridad = @Prioridad,
        FechaVencimiento = @FechaVencimiento,
        SugerenciaIA = COALESCE(@SugerenciaIA, SugerenciaIA)
    WHERE IdTarea = @IdTarea;

    SELECT @@ROWCOUNT AS FilasAfectadas;
END
GO

-- 5. SP: Eliminar una tarea por ID
IF OBJECT_ID('dbo.sp_EliminarTarea', 'P') IS NOT NULL
    DROP PROCEDURE dbo.sp_EliminarTarea;
GO

CREATE PROCEDURE dbo.sp_EliminarTarea
    @IdTarea INT
AS
BEGIN
    SET NOCOUNT ON;

    DELETE FROM dbo.Tareas
    WHERE IdTarea = @IdTarea;

    SELECT @@ROWCOUNT AS FilasAfectadas;
END
GO
