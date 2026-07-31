-- 1. Crear la Base de Datos si no existe
IF NOT EXISTS (SELECT * FROM sys.databases WHERE name = 'GestorTareasIA_DB')
BEGIN
    CREATE DATABASE GestorTareasIA_DB;
END
GO

USE GestorTareasIA_DB;
GO

-- 2. Eliminar la tabla Tareas si ya existe para reestructuración limpia
IF OBJECT_ID('dbo.Tareas', 'U') IS NOT NULL
BEGIN
    DROP TABLE dbo.Tareas;
END
GO

-- 3. Crear la Tabla Principal de Tareas
CREATE TABLE dbo.Tareas (
    IdTarea INT IDENTITY(1,1) PRIMARY KEY,
    Titulo NVARCHAR(150) NOT NULL,
    Descripcion NVARCHAR(MAX) NULL,
    Estado NVARCHAR(50) NOT NULL CONSTRAINT DF_Tareas_Estado DEFAULT 'Pendiente',
    Prioridad NVARCHAR(20) NOT NULL CONSTRAINT DF_Tareas_Prioridad DEFAULT 'Media',
    FechaCreacion DATETIME NOT NULL CONSTRAINT DF_Tareas_FechaCreacion DEFAULT GETDATE(),
    FechaVencimiento DATETIME NULL,
    SugerenciaIA NVARCHAR(MAX) NULL,
    
    -- Restricciones de Dominio
    CONSTRAINT CK_Tareas_Estado CHECK (Estado IN ('Pendiente', 'En Progreso', 'Completada')),
    CONSTRAINT CK_Tareas_Prioridad CHECK (Prioridad IN ('Alta', 'Media', 'Baja'))
);
GO

-- Índice para optimizar búsquedas por Estado y Prioridad
CREATE NONCLUSTERED INDEX IX_Tareas_Estado_Prioridad ON dbo.Tareas (Estado, Prioridad);
GO
