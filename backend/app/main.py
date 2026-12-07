import io
import pandas as pd
from fastapi import FastAPI, File, Form, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from app.services.ai_engine import generar_analisis_ia

app = FastAPI(title="IA Toma de Decisiones")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/salud")
def verificar_salud():
    return {"estado": "ok"}


@app.post("/api/analizar")
async def analizar_csv(
    objetivo: str = Form("Proyectar ventas a 6 meses y sugerir mejoras de rentabilidad"),
    archivo: UploadFile = File(...),
):
    df = pd.read_csv(io.BytesIO(await archivo.read()))
    columnas_num = df.select_dtypes(include="number").columns.tolist()

    resumen = {
        "total_registros": int(len(df)),
        "columnas": list(df.columns),
        "totales": {col: round(float(df[col].sum()), 2) for col in columnas_num},
        "promedios": {col: round(float(df[col].mean()), 2) for col in columnas_num},
        "ultimos_3_registros": df.tail(3).to_dict(orient="records"),
    }

    resultado_ia = generar_analisis_ia(resumen, objetivo)
    return {"metricas": resumen, "analisis_ia": resultado_ia}