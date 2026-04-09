def guardar_horario_archivo(horario_texto, archivo="horario.html"):
    """Guarda horario en archivo HTML para descargar"""
    html = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Horario Generado</title>
    <style>
        body {{ font-family: Arial; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 900px; margin: 0 auto; background: white; padding: 20px; border-radius: 8px; }}
        h1 {{ color: #4CAF50; text-align: center; }}
        pre {{ background: #f9f9f9; padding: 15px; border-left: 4px solid #4CAF50; font-family: monospace; white-space: pre-wrap; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Horario Generado</h1>
        <pre>{}</pre>
    </div>
</body>
</html>""".format(horario_texto)
    
    with open(archivo, "w", encoding="utf-8") as f:
        f.write(html)
    return archivo
