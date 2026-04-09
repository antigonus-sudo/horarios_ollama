from .horarios_dataset import dataset_horarios
from .horarios_servicio import consultar_ollama
import json
import csv
from io import StringIO

def generar_prompt_desde_csv(datos_csv):
    """Genera prompt para Ollama a partir de datos de CSV"""
    items = []
    for row in datos_csv:
        detalle = []
        if row.get('Alumno'):
            detalle.append(f"Alumno: {row['Alumno']}")
        if row.get('Curso'):
            detalle.append(f"Curso: {row['Curso']}")
        if row.get('Profesor'):
            detalle.append(f"Profesor: {row['Profesor']}")
        if row.get('Aula'):
            detalle.append(f"Aula: {row['Aula']}")
        if row.get('Duracion'):
            detalle.append(f"Duracion: {row['Duracion']} horas")
        if row.get('Dias'):
            detalle.append(f"Dias: {row['Dias']}")
        if row.get('Grupo'):
            detalle.append(f"Grupo: {row['Grupo']}")
        items.append("; ".join(detalle))

    tareas = "\n".join([f"- {item}" for item in items])
    prompt = f"""Genera un horario semanal optimizado usando estos datos.
Cada fila puede representar un alumno, un curso o un profesor.
Si el registro contiene Alumno, genera el mejor horario semanal para ese alumno.
Si contiene Profesor, evita solapamientos del profesor.
Si contiene ambos Alumno y Profesor, considera ambos para que el horario no choque.
Si contiene Grupo, respeta ese grupo.
Empieza a las 8:00 AM con pausas de 15 minutos entre clases.
Formato final: Día: Curso (hora inicio-fin), Profesor, Aula, Alumno/Grupo si aplica.

Datos:
{tareas}

Horario completo para la semana:"""
    return prompt

def generar_horario_desde_csv(datos_csv):
    """Genera horario usando Ollama a partir de datos CSV"""
    prompt = generar_prompt_desde_csv(datos_csv)
    return consultar_ollama(prompt)

def parsear_csv(contenido_csv):
    """Parsea contenido CSV a lista de diccionarios"""
    try:
        lineas = contenido_csv.strip().split('\n')
        reader = csv.DictReader(lineas)
        datos = list(reader)
        return datos
    except Exception as e:
        return None
