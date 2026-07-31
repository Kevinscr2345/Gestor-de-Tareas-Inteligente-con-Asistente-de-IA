# 🤖 Gestor de Tareas Inteligente con Asistente de IA y SQL Server Express

Aplicación web full-stack construida bajo una **Arquitectura en N-Capas (N-Tier Architecture)** desacoplada, utilizando **Python (Flask)**, **SQL Server Express** y un **Frontend Web Interactivo** con asistencia de Inteligencia Artificial para la optimización de tareas.

## 📐 Arquitectura del Sistema (N-Capas)

### Detalle de Capas:

1. **Capa de Presentación (Frontend)**:
   - Construida con HTML5 semántico, CSS3 moderno (diseño responsivo con tokens HSL y glassmorphism) y JavaScript modular (ES6 Modules).
   - Componente dinamizado en formato de **Tabla HTML (`<table>`)** con estados, insignias de prioridad y panel de estadísticas.
   - Indicador en tiempo real del estado de la conexión a la Base de Datos.

2. **Capa de Controladores / API (Backend - Flask)**:
   - Expone la API RESTful estructurada con Blueprints de Flask en `/api/tareas`.
   - Manejo de CORS (Cross-Origin Resource Sharing) y respuestas estandarizadas en formato JSON.
   - Servidor unificado que entrega los recursos estáticos del Frontend en la raíz `/`.

3. **Capa de Lógica de Negocio (Domain Services)**:
   - **`ServicioTareas`**: Maneja las reglas de negocio, validaciones de prioridad y coordinación de flujos.
   - **`ServicioIA`**: Subservicio inteligente que analiza el título, descripción y prioridad para generar planes de acción sugeridos en 3 pasos clave. Soporta análisis contextual local y conexión con **OpenAI API (GPT)**.

4. **Capa de Acceso a Datos e Infraestructura (Repository & DB)**:
   - **`RepositorioTareas`**: Ejecuta las transacciones utilizando `pyodbc` y **Procedimientos Almacenados (Stored Procedures)** en **SQL Server Express**, garantizando rendimiento y seguridad contra inyecciones SQL.

---

## 📁 Estructura del Proyecto

```text
Gestor de Tareas Inteligente con Asistente de IA/
├── backend/
│   ├── app/
│   │   ├── controladores/
│   │   │   └── controlador_tareas.py    # Endpoints REST API (GET, POST, PUT, DELETE)
│   │   ├── repositorios/
│   │   │   ├── conexion_bd.py           # Conexión ODBC a SQL Server Express
│   │   │   └── repositorio_tareas.py    # Ejecución de Stored Procedures
│   │   ├── servicios/
│   │   │   ├── servicio_ia.py           # Motor de análisis dinámico e integración OpenAI
│   │   │   └── servicio_tareas.py       # Reglas de negocio y coordinación
│   │   ├── configuracion.py             # Carga de variables de entorno (.env)
│   │   └── __init__.py                  # Factory de la aplicación Flask y servidor estático
│   ├── base_datos/
│   │   ├── esquema.sql                  # Script DDL de creación de Base de Datos y Tabla
│   │   └── procedimientos_almacenados.sql # Script DML de Stored Procedures
│   ├── .env.example                     # Plantilla de configuración de entorno
│   ├── ejecutar.py                      # Punto de entrada principal del backend
│   └── requirements.txt                 # Dependencias Python
├── frontend/
│   ├── css/
│   │   ├── principal.css                # Estilos globales, layout e indicador BD
│   │   └── tareas.css                   # Estilos de la tabla HTML, botones e insignias
│   ├── js/
│   │   ├── api/
│   │   │   └── api_tareas.js            # Cliente HTTP (fetch) para consumir la API
│   │   ├── componentes/
│   │   │   └── lista_tareas.js          # Renderizador dinámico de la Tabla de Tareas
│   │   └── aplicacion.js                # Lógica principal del cliente web
│   └── public/
│       └── index.html                   # Documento HTML principal
├── .gitignore                           # Archivos excluidos del control de versiones
└── README.md                            # Documentación general del proyecto
```

---

## 🛠️ Requisitos Previos

Antes de ejecutar el proyecto, asegúrate de contar con los siguientes elementos instalados en tu sistema:

1. **Python 3.10+**: [Descargar Python](https://www.python.org/downloads/)
2. **SQL Server Express**: Instancia de SQL Server Express (ej. `.\SQLEXPRESS` o `localhost\SQLEXPRESS`).
3. **ODBC Driver for SQL Server**:
   - `ODBC Driver 17 for SQL Server` o `ODBC Driver 18 for SQL Server`.

---

## 🚀 Guía de Instalación y Configuración

### 1. Configurar la Base de Datos (SQL Server Express)

1. Abre **SQL Server Management Studio (SSMS)** o la extensión de SQL Server en tu editor.
2. Ejecuta en orden los scripts SQL incluidos en el proyecto:
   - Ejecutar [backend/base_datos/esquema.sql](file:///c:/Users/kevin/OneDrive/Escritorio/Universidad/Practicas/Python/Gestor%20de%20Tareas%20Inteligente%20con%20Asistente%20de%20IA/backend/base_datos/esquema.sql) para crear la base de datos `GestorTareasIA_DB` y la tabla `dbo.Tareas`.
   - Ejecutar [backend/base_datos/procedimientos_almacenados.sql](file:///c:/Users/kevin/OneDrive/Escritorio/Universidad/Practicas/Python/Gestor%20de%20Tareas%20Inteligente%20con%20Asistente%20de%20IA/backend/base_datos/procedimientos_almacenados.sql) para registrar los Stored Procedures (`sp_ObtenerTareas`, `sp_CrearTarea`, `sp_ActualizarTarea`, `sp_EliminarTarea`).

### 2. Configurar el Entorno Backend (Python)

1. Navega a la carpeta `backend`:
   ```bash
   cd backend
   ```
2. Instala las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```
3. Crea el archivo de configuración `.env` copiando la plantilla:
   ```bash
   copy .env.example .env
   ```
4. Edita el archivo `backend/.env` indicando el nombre de tu servidor SQL Express:
   ```env
   PUERTO=5000
   SERVIDOR_BD=.\SQLEXPRESS
   NOMBRE_BD=GestorTareasIA_DB
   OPENAI_API_KEY=tu_api_key_opcional
   ```

---

## 🖥️ Ejecución de la Aplicación

Para iniciar el servidor unificado (Backend + Frontend):

```bash
cd backend
python ejecutar.py
```

Abre tu navegador web e ingresa a:
👉 **[http://localhost:5000](http://localhost:5000)**

---

## 📡 Documentación de la API REST (`/api/tareas`)

| Método | Endpoint | Descripción | Body (JSON) | Respuesta Exitosa |
| :--- | :--- | :--- | :--- | :--- |
| **GET** | `/api/tareas` | Obtiene la lista completa de tareas registradas. | *Ninguno* | `200 OK` + Lista de Tareas |
| **GET** | `/api/tareas/<id>` | Obtiene los detalles de una tarea por su ID. | *Ninguno* | `200 OK` + Tarea |
| **POST** | `/api/tareas` | Crea una nueva tarea y genera sugerencia por IA. | `{"titulo": "...", "descripcion": "...", "prioridad": "Alta"}` | `201 Created` + Tarea Creada |
| **PUT** | `/api/tareas/<id>` | Actualiza el estado, prioridad o campos de una tarea. | `{"estado": "Completada"}` | `200 OK` + Tarea Actualizada |
| **DELETE** | `/api/tareas/<id>` | Elimina una tarea de la base de datos por su ID. | *Ninguno* | `200 OK` + Mensaje |

---

## 📄 Licencia

Este proyecto fue desarrollado como práctica profesional y académica para la gestión inteligente de tareas con arquitectura limpia en Python y SQL Server Express.
