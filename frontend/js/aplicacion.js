import { obtenerTareas, crearTarea, actualizarTarea, eliminarTarea } from './api/api_tareas.js';
import { renderizarListaTareas } from './componentes/lista_tareas.js';

document.addEventListener('DOMContentLoaded', () => {
    const formulario = document.getElementById('formulario-tarea');
    const inputTitulo = document.getElementById('input-titulo');
    const inputDescripcion = document.getElementById('input-descripcion');
    const selectPrioridad = document.getElementById('select-prioridad');
    const inputVencimiento = document.getElementById('input-vencimiento');
    const contenedorLista = document.getElementById('contenedor-lista-tareas');
    const botonRecargar = document.getElementById('boton-recargar');
    const indicadorBD = document.getElementById('indicador-bd');

    const estTotal = document.getElementById('est-total');
    const estPendientes = document.getElementById('est-pendientes');
    const estCompletadas = document.getElementById('est-completadas');

    const actualizarIndicadorBD = (conectado, mensaje = '') => {
        if (conectado) {
            indicadorBD.className = 'insignia-bd estado-conectado';
            indicadorBD.innerHTML = `<span class="punto-estado"></span>🟢 BD Conectada (SQL Server)`;
        } else {
            indicadorBD.className = 'insignia-bd estado-error';
            indicadorBD.innerHTML = `<span class="punto-estado"></span>🔴 Sin Conexión a BD`;
        }
    };

    const actualizarEstadisticas = (tareas) => {
        const total = tareas.length;
        const completadas = tareas.filter(t => t.Estado === 'Completada').length;
        const pendientes = total - completadas;

        estTotal.textContent = total;
        estPendientes.textContent = pendientes;
        estCompletadas.textContent = completadas;
    };

    const cargarTareas = async () => {
        try {
            const respuesta = await obtenerTareas();
            if (respuesta.exito) {
                actualizarIndicadorBD(true);
                actualizarEstadisticas(respuesta.datos);
                renderizarListaTareas(
                    contenedorLista, 
                    respuesta.datos, 
                    manejarCambiarEstado, 
                    manejarEliminarTarea
                );
            } else {
                actualizarIndicadorBD(false);
                contenedorLista.innerHTML = `<div class="mensaje-error">Error al cargar tareas: ${respuesta.error}</div>`;
            }
        } catch (error) {
            actualizarIndicadorBD(false);
            console.error(error);
            contenedorLista.innerHTML = `
                <div class="mensaje-error">
                    <strong>⚠️ No se pudo conectar con el Backend o la Base de Datos.</strong><br>
                    Asegúrate de haber ejecutado <code>python backend/ejecutar.py</code> en la consola y que SQL Server Express esté iniciado.<br>
                    <small>Detalle: ${error.message}</small>
                </div>
            `;
        }
    };

    const manejarCrearTarea = async (e) => {
        e.preventDefault();
        const titulo = inputTitulo.value.trim();
        const descripcion = inputDescripcion.value.trim();
        const prioridad = selectPrioridad.value;
        const fecha_vencimiento = inputVencimiento.value || null;

        if (!titulo) return;

        const botonGuardar = document.getElementById('boton-guardar');
        const textoOriginal = botonGuardar.innerHTML;
        botonGuardar.disabled = true;
        botonGuardar.innerHTML = '<span>⏳ Guardando y generando IA...</span>';

        try {
            await crearTarea({ titulo, descripcion, prioridad, fecha_vencimiento });
            formulario.reset();
            await cargarTareas();
        } catch (error) {
            alert(`Error al crear la tarea: ${error.message}`);
        } finally {
            botonGuardar.disabled = false;
            botonGuardar.innerHTML = textoOriginal;
        }
    };

    const manejarCambiarEstado = async (idTarea, nuevoEstado) => {
        try {
            await actualizarTarea(idTarea, { estado: nuevoEstado });
            await cargarTareas();
        } catch (error) {
            alert(`Error al cambiar el estado: ${error.message}`);
        }
    };

    const manejarEliminarTarea = async (idTarea) => {
        if (confirm('¿Estás seguro de que deseas eliminar esta tarea de la base de datos?')) {
            try {
                await eliminarTarea(idTarea);
                await cargarTareas();
            } catch (error) {
                alert(`Error al eliminar: ${error.message}`);
            }
        }
    };

    formulario.addEventListener('submit', manejarCrearTarea);
    botonRecargar.addEventListener('click', cargarTareas);

    // Carga inicial al cargar la página
    cargarTareas();
});
