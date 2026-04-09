import json
from .config import ARCHIVO_JSON

def guardar_memoria(datos):
    """Guarda datos en memoria sin duplicación"""
    try:
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
    except:
        data = []
    
    data.append(datos)
    with open(ARCHIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def obtener_memoria():
    """Lee memoria guardada"""
    try:
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []
