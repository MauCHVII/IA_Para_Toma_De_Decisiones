from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.scenario_engine import proyectar

router = APIRouter()


class Parametros(BaseModel):
    ingreso_mensual: float = Field(ge=0)
    costo_mensual: float = Field(ge=0)
    fecha_corte: str
    optimista: float = Field(20, ge=0, le=200)
    pesimista: float = Field(20, ge=0, le=100)
    temporada: list[float] = Field(default_factory=lambda: [1.0] * 6, min_length=6, max_length=6)


@router.post("/escenarios")
def escenarios(p: Parametros):
    return proyectar(p.ingreso_mensual, p.costo_mensual, p.fecha_corte,
                     p.optimista, p.pesimista, p.temporada)
