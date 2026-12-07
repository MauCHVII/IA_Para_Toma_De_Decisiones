from datetime import date

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.services.csv_processor import leer_csv
from app.services.metrics_engine import calcular_metricas

router = APIRouter()


@router.post("/analizar")
async def analizar_csv(
    archivo: UploadFile = File(...),
    fecha_corte: date | None = Form(None),
    lead_time: int = Form(3, ge=0, le=60),
    dias_seguridad: int = Form(2, ge=0, le=60),
):
    try:
        df = leer_csv(await archivo.read())
        return calcular_metricas(df, fecha_corte, lead_time, dias_seguridad)
    except ValueError as error:
        raise HTTPException(400, str(error))
