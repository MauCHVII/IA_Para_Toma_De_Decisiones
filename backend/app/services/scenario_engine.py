from datetime import date

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


def proyectar(ingreso, costo, fecha_corte, optimista, pesimista, temporada) -> dict:
    corte = date.fromisoformat(fecha_corte)
    etiquetas = []
    for i in range(1, 7):
        n = corte.month - 1 + i
        etiquetas.append(f"{MESES[n % 12]} {corte.year + n // 12}")

    escenarios = []
    for nombre, factor in (("Optimista", 1 + optimista / 100), ("Base", 1.0),
                           ("Pesimista", 1 - pesimista / 100)):
        ingresos = [round(ingreso * factor * t, 2) for t in temporada]
        utilidades = [round((ingreso - costo) * factor * t, 2) for t in temporada]
        escenarios.append({
            "nombre": nombre, "ingresos": ingresos,
            "total_ingreso": round(sum(ingresos), 2),
            "total_utilidad": round(sum(utilidades), 2),
        })
    return {"etiquetas": etiquetas, "escenarios": escenarios}
