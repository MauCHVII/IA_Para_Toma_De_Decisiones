import io

import pandas as pd

NUMERICAS = [
    "costo_compra_unitario", "cantidad_inicial", "cantidad_entrada",
    "precio_venta_unitario", "cantidad_salida", "stock_actual",
]
REQUERIDAS = ["codigo", "descripcion", "fecha_entrada", "fecha_salida", *NUMERICAS]


def leer_csv(contenido: bytes) -> pd.DataFrame:
    try:
        try:
            df = pd.read_csv(io.BytesIO(contenido), encoding="utf-8-sig")
        except UnicodeDecodeError:  # CSV guardado desde Excel en Windows
            df = pd.read_csv(io.BytesIO(contenido), encoding="cp1252")
    except (pd.errors.ParserError, pd.errors.EmptyDataError):
        raise ValueError("El archivo no es un CSV válido.")

    faltan = [c for c in REQUERIDAS if c not in df.columns]
    if faltan:
        raise ValueError("Faltan columnas: " + ", ".join(faltan))
    df = df.dropna(how="all")
    if df.empty:
        raise ValueError("El CSV no tiene registros.")

    for col in NUMERICAS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        if df[col].isna().any() or (df[col] < 0).any():
            raise ValueError(f"La columna {col} tiene valores vacíos, negativos o no numéricos.")
    df["fecha_entrada"] = pd.to_datetime(df["fecha_entrada"], errors="coerce", format="%Y-%m-%d")
    df["fecha_salida"] = pd.to_datetime(df["fecha_salida"], errors="coerce", format="%Y-%m-%d")
    if df["fecha_entrada"].isna().any():
        raise ValueError("fecha_entrada debe tener formato AAAA-MM-DD en todas las filas.")
    return df
