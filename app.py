from flask import Flask, render_template, request, jsonify, send_file
import json
import os
from datetime import datetime
from modules.horarios_generador import generar_horario_desde_csv, parsear_csv
from modules.horarios_html import guardar_horario_archivo
from modules.horarios_memoria import guardar_memoria, obtener_memoria
from modules.config import ARCHIVO_HTML, ARCHIVO_JSON

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

# Rutas principales
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload_csv():
    if request.method == 'POST':
        if 'archivo' not in request.files:
            return jsonify({'success': False, 'message': 'No se seleccionó archivo'})
        
        archivo = request.files['archivo']
        if archivo.filename == '':
            return jsonify({'success': False, 'message': 'Archivo vacío'})
        
        if not archivo.filename.endswith('.csv'):
            return jsonify({'success': False, 'message': 'Solo se permiten archivos CSV'})
        
        try:
            contenido = archivo.read().decode('utf-8')
            datos_csv = parsear_csv(contenido)
            
            if not datos_csv:
                return jsonify({'success': False, 'message': 'CSV inválido'})
            
            # Validar que tenga las columnas requeridas
            columnas_requeridas = {'Curso', 'Profesor', 'Aula', 'Duracion', 'Dias'}
            if not columnas_requeridas.issubset(set(datos_csv[0].keys())):
                return jsonify({'success': False, 'message': f'CSV debe contener columnas: {columnas_requeridas}'})
            
            # Generar horario
            horario = generar_horario_desde_csv(datos_csv)
            
            # Guardar en memoria
            guardar_memoria({
                'tipo': 'horario',
                'contenido': horario,
                'fecha': datetime.now().isoformat(),
                'archivo': archivo.filename
            })
            
            # Guardar HTML
            guardar_horario_archivo(horario, ARCHIVO_HTML)
            
            return jsonify({'success': True, 'message': 'Horario generado', 'horario': horario})
        
        except Exception as e:
            return jsonify({'success': False, 'message': f'Error: {str(e)}'})
    
    return render_template('upload.html')

@app.route('/horario')
def horario_view():
    try:
        with open(ARCHIVO_JSON, 'r', encoding='utf-8') as f:
            memoria = json.load(f)
            if memoria and len(memoria) > 0:
                ultimo = memoria[-1]
                return render_template('horario.html', horario=ultimo.get('contenido', ''))
    except:
        pass
    return render_template('horario.html', horario=None)

@app.route('/descargar_horario', methods=['GET'])
def descargar_horario():
    try:
        if os.path.exists(ARCHIVO_HTML):
            return send_file(ARCHIVO_HTML, as_attachment=True, download_name='horario.html')
        else:
            return 'No se encontró el archivo de horario', 404
    except Exception as e:
        return str(e), 500

@app.route('/api/historial', methods=['GET'])
def api_historial():
    memoria = obtener_memoria()
    horarios = [item for item in memoria if item.get('tipo') == 'horario']
    return jsonify({'historial': horarios[-10:]})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
