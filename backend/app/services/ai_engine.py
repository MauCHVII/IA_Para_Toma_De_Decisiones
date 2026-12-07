import json
import os

import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434/api/chat")
MODEL_NAME = os.getenv("MODEL_NAME", "qwen3.5:4b")

PROMPT = """Eres analista de logística y finanzas de una florería mayorista.
Recibes cifras ya calculadas. NO inventes ni recalcules números: cita solo los recibidos.
Responde en español y EXCLUSIVAMENTE con un JSON con esta estructura:
{
  "resumen_ejecutivo": "2 o 3 líneas",
  "recomendaciones": [
    {"prioridad": "Alta|Media|Baja", "area": "Compras|Cámara fría|Ventas B2B|Gerencia",
     "accion": "...", "impacto_esperado": "..."}
  ]
}
Da entre 3 y 5 recomendaciones."""


def generar_analisis_ia(contexto: dict, objetivo: str) -> dict:
    payload = {
        "model": MODEL_NAME,
        "stream": False,
        "format": "json",
        "think": False,
        "keep_alive": "20m",
        "options": {"temperature": 0.2, "num_ctx": 4096, "num_thread": 8},
        "messages": [
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": json.dumps(
                {"objetivo": objetivo, "datos": contexto}, ensure_ascii=False)},
        ],
    }
    resp = requests.post(OLLAMA_URL, json=payload, timeout=240)
    resp.raise_for_status()
    salida = json.loads(resp.json()["message"]["content"])
    recomendaciones = [r for r in salida["recomendaciones"] if isinstance(r, dict)]
    if not recomendaciones:
        raise ValueError("sin recomendaciones")
    return {"resumen_ejecutivo": str(salida["resumen_ejecutivo"]), "recomendaciones": recomendaciones}
