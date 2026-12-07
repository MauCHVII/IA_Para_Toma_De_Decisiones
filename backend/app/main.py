from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import ai, scenarios, upload

app = FastAPI(title="Flori d'amore - Take Decisions by AI")

# Solo el frontend local puede consultar la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/api/salud")
def verificar_salud():
    return {"estado": "ok"}


for modulo in (upload, scenarios, ai):
    app.include_router(modulo.router, prefix="/api")
