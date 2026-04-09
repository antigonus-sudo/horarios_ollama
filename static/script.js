// Función para generar horario
function generarHorario() {
    fetch('/generar_horario', {
        method: 'POST'
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('Horario generado exitosamente');
            window.location.href = '/horario';
        } else {
            alert('Error: ' + data.message);
        }
    })
    .catch(error => console.error('Error:', error));
}

// Función para descargar HTML del horario
function descargarHTML() {
    const link = document.createElement('a');
    link.href = '/descargar_horario';
    link.download = 'horario.html';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

// Función para imprimir horario
function imprimirHorario() {
    window.print();
}

// Cargar tareas al inicio
document.addEventListener('DOMContentLoaded', function() {
    cargarTareas();
});

// Función para cargar tareas
function cargarTareas() {
    fetch('/api/tareas')
    .then(response => response.json())
    .then(data => {
        const tareasList = document.getElementById('tareas-list');
        if (tareasList && data.tareas) {
            if (data.tareas.length === 0) {
                tareasList.innerHTML = '<p>No hay tareas registradas</p>';
                return;
            }
            
            let html = '<div class="tareas-grid">';
            data.tareas.forEach(tarea => {
                html += `
                    <div class="tarea-card">
                        <h3>${tarea.tarea}</h3>
                        <p><strong>Responsable:</strong> ${tarea.responsable}</p>
                        <p><strong>Lugar:</strong> ${tarea.lugar}</p>
                        <p><strong>Duración:</strong> ${tarea.duracion} horas</p>
                        <p><strong>Días:</strong> ${tarea.dias.join(', ')}</p>
                    </div>
                `;
            });
            html += '</div>';
            tareasList.innerHTML = html;
        }
    })
    .catch(error => console.error('Error cargando tareas:', error));
}

// Enviar formulario de tarea
const formTarea = document.querySelector('.form-tarea');
if (formTarea) {
    formTarea.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const formData = new FormData(this);
        const dias = Array.from(document.querySelectorAll('input[name="dias"]:checked')).map(el => el.value);
        
        const datos = {
            tarea: formData.get('tarea'),
            responsable: formData.get('responsable'),
            lugar: formData.get('lugar'),
            duracion: parseFloat(formData.get('duracion')),
            dias: dias
        };
        
        fetch('/api/agregar_tarea', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(datos)
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('Tarea agregada exitosamente');
                window.location.href = '/';
            } else {
                alert('Error: ' + data.message);
            }
        })
        .catch(error => console.error('Error:', error));
    });
}

// Estilos adicionales para tareas
const style = document.createElement('style');
style.textContent = `
    .tareas-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
        gap: 20px;
        margin-top: 15px;
    }
    
    .tarea-card {
        background: white;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #ddd;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        transition: transform 0.3s;
    }
    
    .tarea-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.15);
    }
    
    .tarea-card h3 {
        color: #4CAF50;
        margin-bottom: 10px;
    }
    
    .tarea-card p {
        margin: 8px 0;
        font-size: 0.95em;
    }
`;
document.head.appendChild(style);
