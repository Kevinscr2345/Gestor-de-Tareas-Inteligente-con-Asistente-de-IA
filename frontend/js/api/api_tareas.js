/**
 * Módulo de API Frontend - cliente HTTP para los endpoints Flask de Tareas.
 */
const URL_BASE = window.location.origin.startsWith('http') 
    ? `${window.location.origin}/api/tareas` 
    : 'http://localhost:5000/api/tareas';

export const obtenerTareas = async () => {
    const respuesta = await fetch(URL_BASE);
    if (!respuesta.ok) {
        throw new Error('Error al obtener la lista de tareas desde la base de datos.');
    }
    return await respuesta.json();
};

export const crearTarea = async (datosTarea) => {
    const respuesta = await fetch(URL_BASE, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(datosTarea)
    });
    if (!respuesta.ok) {
        const errorJson = await respuesta.json();
        throw new Error(errorJson.error || 'Error al crear la tarea en la base de datos.');
    }
    return await respuesta.json();
};

export const actualizarTarea = async (idTarea, datosTarea) => {
    const respuesta = await fetch(`${URL_BASE}/${idTarea}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(datosTarea)
    });
    if (!respuesta.ok) {
        const errorJson = await respuesta.json();
        throw new Error(errorJson.error || 'Error al actualizar la tarea.');
    }
    return await respuesta.json();
};

export const eliminarTarea = async (idTarea) => {
    const respuesta = await fetch(`${URL_BASE}/${idTarea}`, {
        method: 'DELETE'
    });
    if (!respuesta.ok) {
        throw new Error('Error al eliminar la tarea.');
    }
    return await respuesta.json();
};
