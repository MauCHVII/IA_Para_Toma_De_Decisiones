import json
import os
import requests

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434/api/chat")
MODEL_NAME = os.getenv("MODEL_NAME", "qwen3.5:4b")


def generar_analisis_ia(metricas: dict, objetivo: str) -> dict:
    prompt_sistema = """Eres un analista financiero empresarial.
Recibes métricas reales ya calculadas en JSON. NO inventes datos históricos; úsalos para proyectar 6 meses.
Responde EXCLUSIVAMENTE con un JSON válido con esta estructura exacta:
{
  "resumen_ejecutivo": "Resumen breve en 2 o 3 líneas en español.",
  "grafico": {
    "etiquetas": ["Mes +1", "Mes +2", "Mes +3", "Mes +4", "Mes +5", "Mes +6"],
    "escenario_optimista": [0, 0, 0, 0, 0, 0],
    "escenario_base": [0, 0, 0, 0, 0, 0],
    "escenario_pesimista": [0, 0, 0, 0, 0, 0]
  },
  "escenarios": [
    {"nombre": "Optimista", "probabilidad": "30%", "descripcion": "..."},
    {"nombre": "Base", "probabilidad": "50%", "descripcion": "..."},
    {"nombre": "Pesimista", "probabilidad": "20%", "descripcion": "..."}
  ],
  "recomendaciones": [
    {"prioridad": "Alta", "accion": "...", "impacto_esperado": "..."}
  ]
}"""

    payload = {
        "model": MODEL_NAME,
        "stream": False,
        "format": "json",
        "think": False,
        "keep_alive": "20m",
        "options": {"temperature": 0.2, "num_ctx": 4096, "num_thread": 8},
        "messages": [
            {"role": "system", "content": prompt_sistema},
            {
                "role": "user",
                "content": json.dumps(
                    {"objetivo": objetivo, "metricas_reales": metricas},
                    ensure_ascii=False,
                ),
            },
        ],
    }

    resp = requests.post(OLLAMA_URL, json=payload, timeout=180)
    resp.raise_for_status()
    return json.loads(resp.json()["message"]["content"])