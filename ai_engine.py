import json
import urllib.request
import urllib.error

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:7b"


def build_prompt(tema, duracion, estilo, publico):
    return f"""
    Actúa como un guionista profesional de YouTube
    especializado en tecnología e inteligencia artificial.

    Crea un guion en español con estos requisitos:

    Temática: {tema}
    Duración: {duracion}
    Estilo: {estilo}
    Público objetivo: {publico}

    Incluye:

    1. Título atractivo.
    2. Introducción que capte la atención.
    3. Desarrollo dividido en escenas.
    4. Narración de cada escena.
    5. Sugerencias de recursos visuales.
    6. Conclusión.
    7. Descripción para YouTube.
    8. Palabras clave.

    Evita inventar datos y noticias.
    Señala las afirmaciones que necesiten verificación.
    """


def generate_script(tema, duracion, estilo, publico):

    prompt = build_prompt(
        tema, duracion, estilo, publico
    )

    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(
            request, timeout=600
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

            return {
                "success": True,
                "script": result.get("response", "")
            }

    except (urllib.error.URLError, TimeoutError):

        return {
            "success": False,
            "error": "El motor de inteligencia artificial no está disponible."
        }