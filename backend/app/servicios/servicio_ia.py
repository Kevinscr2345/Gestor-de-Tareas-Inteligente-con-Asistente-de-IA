import json
import urllib.request
import urllib.error
from app.configuracion import Configuracion

class ServicioIA:
    """
    Capa de Negocio - Subservicio de Inteligencia Artificial.
    Genera sugerencias y planes de acción dinámicos y contextuales para las tareas.
    Soporta integración con OpenAI API y motor de inteligencia analítica integrado.
    """

    def __init__(self):
        self.api_key = Configuracion.OPENAI_API_KEY

    def generar_sugerencia_tarea(self, titulo: str, descripcion: str = "", prioridad: str = "Media") -> str:
        """
        Analiza el título, la descripción y la prioridad de una tarea para ofrecer una sugerencia accionable y diferenciada.
        """
        # Si se cuenta con una clave API real de OpenAI configurada en .env
        if self.api_key and self.api_key.strip() and self.api_key != "tu_api_key_aqui":
            try:
                return self._consultar_openai(titulo, descripcion, prioridad)
            except Exception as e:
                print(f"[ServicioIA] Error llamando a OpenAI API: {e}. Usando motor interno.")

        # Motor de Análisis Contextual Inteligente (para generación dinámica sin API Key requerida)
        return self._generar_sugerencia_contextual(titulo, descripcion, prioridad)

    def _consultar_openai(self, titulo: str, descripcion: str, prioridad: str) -> str:
        """
        Realiza una llamada a la API de OpenAI (GPT) mediante la librería estándar de Python.
        """
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        prompt = (
            f"Eres un asistente experto en productividad y gestión de proyectos.\n"
            f"Proporciona una sugerencia breve y accionable (máximo 30 palabras) para abordar la siguiente tarea:\n"
            f"Título: {titulo}\n"
            f"Descripción: {descripcion or 'Sin descripción'}\n"
            f"Prioridad: {prioridad}\n"
            f"Responde en español de forma concisa y directa."
        )

        payload = {
            "model": "gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": "Asistente conciso de gestión de tareas."},
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 100,
            "temperature": 0.7
        }

        req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers=headers, method='POST')
        with urllib.request.urlopen(req, timeout=10) as response:
            res_data = json.loads(response.read().decode('utf-8'))
            return res_data['choices'][0]['message']['content'].strip()

    def _generar_sugerencia_contextual(self, titulo: str, descripcion: str, prioridad: str) -> str:
        """
        Analiza sintácticamente el contenido de la tarea y genera planes de acción diferenciados según el tema.
        """
        texto_completo = f"{titulo} {descripcion or ''}".lower()

        # Matriz de Categorías y Sugerencias de Acción Específicas
        categorias = [
            (
                ['autenticacion', 'login', 'auth', 'jwt', 'contraseña', 'usuario', 'seguridad'],
                "Paso 1: Definir modelo de credenciales y hashing. Paso 2: Implementar endpoints de token (JWT). Paso 3: Validar seguridad y renovaciones."
            ),
            (
                ['bd', 'base de datos', 'sql', 'tabla', 'migracion', 'consulta', 'sp', 'procedimiento', 'query', 'index'],
                "Paso 1: Diseñar esquema con llaves primarias/foráneas. Paso 2: Crear índices para optimizar búsquedas. Paso 3: Probar los Stored Procedures."
            ),
            (
                ['api', 'backend', 'flask', 'endpoint', 'servidor', 'controlador', 'rest', 'json'],
                "Paso 1: Especificar estructura de requests/responses JSON. Paso 2: Crear el Blueprint y rutas. Paso 3: Manejar código de estados HTTP y excepciones."
            ),
            (
                ['diseño', 'css', 'frontend', 'ui', 'ux', 'maquetacion', 'pantalla', 'interfaz', 'componente', 'tabla', 'estilo'],
                "Paso 1: Crear estructura HTML semántica. Paso 2: Aplicar paleta de colores y variables CSS. Paso 3: Asegurar adaptabilidad en pantallas móviles."
            ),
            (
                ['informe', 'documento', 'reporte', 'tesis', 'practica', 'manual', 'redactar', 'pdf', 'universidad', 'entregable'],
                "Paso 1: Estructurar el índice con objetivos principales. Paso 2: Redactar los borradores por capítulo. Paso 3: Revisar ortografía y formato final."
            ),
            (
                ['reunion', 'cliente', 'correo', 'llamada', 'presentacion', 'avance', 'demostrar', 'cita'],
                "Paso 1: Preparar temarios y minutos previas. Paso 2: Resumir avances clave con datos cuantitativos. Paso 3: Enviar correo con acuerdos asignados."
            ),
            (
                ['bug', 'error', 'fix', 'fallo', 'depurar', 'problema', 'excepcion', 'crash'],
                "Paso 1: Reproducir el error aislándolo en entorno de pruebas. Paso 2: Inspeccionar stack trace y logs. Paso 3: Aplicar corrección y test de regresión."
            ),
            (
                ['test', 'prueba', 'qa', 'testing', 'unitario', 'cobertura'],
                "Paso 1: Diseñar casos de prueba para flujos principales. Paso 2: Incluir casos de borde e insumos inválidos. Paso 3: Automatizar ejecución en CI/CD."
            ),
            (
                ['deploy', 'despliegue', 'servidor', 'docker', 'hosting', 'git', 'produccion', 'env'],
                "Paso 1: Verificar archivo .env y credenciales de producción. Paso 2: Hacer backup preventivo. Paso 3: Desplegar y validar endpoints clave."
            ),
            (
                ['estudio', 'examen', 'aprender', 'curso', 'practicar', 'leer', 'libro'],
                "Paso 1: Dividir el temario en bloques de 30 min (Pomodoro). Paso 2: Resumir conceptos clave. Paso 3: Resolver ejercicios prácticos de autoevaluación."
            )
        ]

        sugerencia_base = None
        for palabras_clave, sugerencia in categorias:
            if any(kw in texto_completo for kw in palabras_clave):
                sugerencia_base = sugerencia
                break

        # Si no coincide con ninguna categoría específica, generar consejo dinámico basado en la prioridad y longitud
        if not sugerencia_base:
            if prioridad == "Alta":
                sugerencia_base = "Paso 1: Asignar máxima prioridad y bloquear 45 min sin interrupciones. Paso 2: Ejecutar el núcleo del trabajo. Paso 3: Revisar entrega."
            elif prioridad == "Baja":
                sugerencia_base = "Paso 1: Agrupar con tareas similares de baja prioridad. Paso 2: Resolver en bloques de tiempo secundarios. Paso 3: Confirmar cierre."
            else:
                sugerencia_base = f"Paso 1: Analizar requerimientos de '{titulo}'. Paso 2: Ejecutar en 2 o 3 sub-actividades. Paso 3: Validar resultado."

        # Retornar sugerencia bien formateada
        return f"💡 Recomendación ({prioridad}): {sugerencia_base}"
