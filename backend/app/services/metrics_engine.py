import math
from datetime import date

import pandas as pd

# SUPUESTOS de vida útil en días (el CSV no la trae). Validar con cámara fría.
VIDA_UTIL = {
    "rosa": 7, "girasol": 7, "tulipan": 5, "clavel": 14, "gerbera": 7, "peonia": 5,
    "crisantemo": 14, "cisantemo": 14, "nube": 10, "margarita": 7, "orquidea": 10,
    "lirio": 8, "azalea": 7, "hortencia": 6, "horencia": 6, "anturio": 14,
    "ave del paraiso": 12, "alcatraz": 7, "amapola": 4, "cempas": 7, "gardenia": 4,
    "dalia": 5, "lavanda": 10, "astromelia": 12,
}
VIDA_MACETA = 30
VIDA_DEFECTO = 7


def _normalizar(texto: str) -> str:
    return texto.lower().translate(str.maketrans("áéíóú", "aeiou"))


def vida_util(descripcion: str) -> int:
    nombre = _normalizar(descripcion)
    if "maceta" in nombre:
        return VIDA_MACETA
    return next((d for clave, d in VIDA_UTIL.items() if clave in nombre), VIDA_DEFECTO)


def calcular_metricas(df: pd.DataFrame, fecha_corte: date | None,
                      lead_time: int, dias_seguridad: int) -> dict:
    ultima = max(x for x in (df["fecha_entrada"].max(), df["fecha_salida"].max()) if pd.notna(x))
    corte = pd.Timestamp(fecha_corte) if fecha_corte else ultima
    inicio = df["fecha_entrada"].min()
    dias_periodo = max((ultima - inicio).days + 1, 1)

    productos = []
    for f in df.itertuples():
        demanda = f.cantidad_salida / dias_periodo
        vida = vida_util(str(f.descripcion))
        restantes = vida - (corte - f.fecha_entrada).days
        stock = int(f.stock_actual)
        vendible = demanda * max(restantes, 0)
        riesgo = max(math.ceil(stock - vendible), 0)
        reorden = math.ceil(demanda * (lead_time + dias_seguridad))
        # No comprar más de lo que alcanza a venderse antes de caducar
        objetivo = math.ceil(demanda * min(lead_time + 7, vida))
        util = max(stock - riesgo, 0)
        comprar = max(objetivo - util, 0) if util <= reorden else 0
        if stock and restantes <= 0:
            estado = "Vencido"
        elif stock and restantes <= 2:
            estado = "Urgente"
        elif util <= reorden:
            estado = "Reordenar"
        elif riesgo:
            estado = "Sobrestock"
        else:
            estado = "OK"
        productos.append({
            "codigo": str(f.codigo), "descripcion": str(f.descripcion),
            "fecha_entrada": f.fecha_entrada.date().isoformat(),
            "vida_util": vida, "dias_restantes": int(restantes), "stock": stock,
            "demanda_diaria": round(demanda, 2), "punto_reorden": reorden,
            "compra_sugerida": int(comprar), "unidades_en_riesgo": int(min(riesgo, stock)),
            "costo_en_riesgo": round(float(min(riesgo, stock) * f.costo_compra_unitario), 2),
            "margen_pct": round(float((f.precio_venta_unitario - f.costo_compra_unitario)
                                      / f.precio_venta_unitario * 100), 1) if f.precio_venta_unitario else 0,
            "ingreso": round(float(f.precio_venta_unitario * f.cantidad_salida), 2),
            "utilidad": round(float((f.precio_venta_unitario - f.costo_compra_unitario) * f.cantidad_salida), 2),
            "valor_stock_costo": round(float(stock * f.costo_compra_unitario), 2),
            "estado": estado,
        })
    productos.sort(key=lambda p: (p["dias_restantes"], -p["costo_en_riesgo"]))  # FEFO

    ingreso = sum(p["ingreso"] for p in productos)
    utilidad = sum(p["utilidad"] for p in productos)
    factor_mes = 30 / dias_periodo

    avisos = []
    repetidos = sorted(set(df.loc[df["codigo"].duplicated(), "codigo"].astype(str)))
    if repetidos:
        avisos.append("Códigos repetidos: " + ", ".join(repetidos))
    descuadre = int((df["stock_actual"] != df["cantidad_inicial"] + df["cantidad_entrada"]
                     - df["cantidad_salida"]).sum())
    if descuadre:
        avisos.append(f"En {descuadre} filas stock_actual no es igual a inicial + entrada - salida. "
                      "Se usa stock_actual tal como viene; confirma si cantidad_entrada ya está en cantidad_inicial.")
    vencidos = sum(p["estado"] == "Vencido" for p in productos)
    if vencidos:
        avisos.append(f"{vencidos} lotes con stock superan su vida útil supuesta al {corte.date()}. "
                      "Revisa la fecha de corte.")

    return {
        "fecha_corte": corte.date().isoformat(),
        "dias_periodo": dias_periodo,
        "kpis": {
            "productos": len(productos),
            "ingreso": round(ingreso, 2),
            "utilidad": round(utilidad, 2),
            "margen_pct": round(utilidad / ingreso * 100, 1) if ingreso else 0,
            "valor_stock_costo": round(sum(p["valor_stock_costo"] for p in productos), 2),
            "costo_en_riesgo": round(sum(p["costo_en_riesgo"] for p in productos), 2),
            "por_reordenar": sum(p["compra_sugerida"] > 0 for p in productos),
        },
        "mensual": {
            "ingreso": round(ingreso * factor_mes, 2),
            "costo": round((ingreso - utilidad) * factor_mes, 2),
        },
        "avisos": avisos,
        "productos": productos,
    }
