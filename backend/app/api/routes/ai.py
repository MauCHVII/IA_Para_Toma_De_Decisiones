import requests
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.ai_engine import generar_analisis_ia

router = APIRouter()


class Solicitud(BaseModel):
    objetivo: str = Field(max_length=300)
    contexto: dict


@router.post("/ia")
def analizar_con_ia(s: Solicitud):
    try:
        return generar_analisis_ia(s.contexto, s.objetivo)
    except requests.RequestException:
        raise HTTPException(503, "Ollama no respondió. Revisa que run.bat siga abierto e intenta de nuevo.")
    except (ValueError, KeyError):
        raise HTTPException(502, "El modelo devolvió una respuesta incompleta. Intenta de nuevo.")
