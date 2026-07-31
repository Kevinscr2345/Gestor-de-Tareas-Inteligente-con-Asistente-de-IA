/**
 * Módulo para Renderizado Dinámico de Tareas en formato Tabla HTML.
 */
export const renderizarListaTareas = (contenedor, tareas, alCambiarEstado, alEliminar) => {
    contenedor.innerHTML = '';

    if (!tareas || tareas.length === 0) {
        contenedor.innerHTML = `
            <div class="mensaje-vacio">
                <span>📭</span>
                <p>No hay tareas registradas en la base de datos actualmente.</p>
                <small>Crea una nueva tarea utilizando el formulario de arriba.</small>
            </div>
        `;
        return;
    }

    const tabla = document.createElement('table');
    tabla.className = 'tabla-tareas';

    tabla.innerHTML = `
        <thead>
            <tr>
                <th style="width: 60px;">ID</th>
                <th>Tarea y Descripción</th>
                <th style="width: 110px;">Prioridad</th>
                <th style="width: 130px;">Estado</th>
                <th style="width: 130px;">Vencimiento</th>
                <th style="width: 250px;">Sugerencia IA</th>
                <th style="width: 120px; text-align: center;">Acciones</th>
            </tr>
        </thead>
        <tbody></tbody>
    `;

    const tbody = tabla.querySelector('tbody');

    tareas.forEach(tarea => {
        const fila = document.createElement('tr');
        const esCompletada = tarea.Estado === 'Completada';
        if (esCompletada) fila.classList.add('fila-completada');

        const fechaVenc = tarea.FechaVencimiento 
            ? new Date(tarea.FechaVencimiento).toLocaleDateString('es-ES', { day: '2-digit', month: 'short', year: 'numeric' })
            : 'Sin fecha';

        fila.innerHTML = `
            <td class="col-id">#${tarea.IdTarea}</td>
            <td class="col-tarea">
                <div class="titulo-tarea-tabla ${esCompletada ? 'texto-tachado' : ''}">${escapeHTML(tarea.Titulo)}</div>
                ${tarea.Descripcion ? `<div class="desc-tarea-tabla">${escapeHTML(tarea.Descripcion)}</div>` : ''}
            </td>
            <td>
                <span class="insignia-prioridad prioridad-${(tarea.Prioridad || 'Media').toLowerCase()}">
                    ${tarea.Prioridad || 'Media'}
                </span>
            </td>
            <td>
                <button class="boton-estado estado-${esCompletada ? 'completada' : 'pendiente'}" data-id="${tarea.IdTarea}" title="Haz clic para cambiar estado">
                    ${esCompletada ? '✓ Completada' : '⏳ Pendiente'}
                </button>
            </td>
            <td class="col-fecha">${fechaVenc}</td>
            <td>
                ${tarea.SugerenciaIA ? `
                    <div class="caja-sugerencia-ia">
                        <strong>💡 IA:</strong> ${escapeHTML(tarea.SugerenciaIA)}
                    </div>
                ` : '<span class="sin-sugerencia">-</span>'}
            </td>
            <td class="col-acciones">
                <button class="boton-eliminar-tarea" data-id="${tarea.IdTarea}" title="Eliminar tarea">
                    🗑️ Eliminar
                </button>
            </td>
        `;

        // Event Listeners
        const btnEstado = fila.querySelector('.boton-estado');
        btnEstado.addEventListener('click', () => {
            const nuevoEstado = esCompletada ? 'Pendiente' : 'Completada';
            alCambiarEstado(tarea.IdTarea, nuevoEstado);
        });

        const btnEliminar = fila.querySelector('.boton-eliminar-tarea');
        btnEliminar.addEventListener('click', () => alEliminar(tarea.IdTarea));

        tbody.appendChild(fila);
    });

    contenedor.appendChild(tabla);
};

function escapeHTML(str) {
    if (!str) return '';
    return str.replace(/[&<>'"]/g, 
        tag => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[tag] || tag)
    );
}
