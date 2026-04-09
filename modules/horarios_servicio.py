import requests
from .config import URL_OLLAMA, MODELO_OLLAMA

def consultar_ollama(prompt):
    """Hace consulta a Ollama sin duplicar código de requests"""
    try:
        response = requests.post(
            URL_OLLAMA,
            json={"model": MODELO_OLLAMA, "prompt": prompt, "stream": False}
        )
        return response.json()["response"]
    except Exception as e:
        return f"Error con Ollama: {e}"
