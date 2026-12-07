import { $, tabla, dinero } from "./navigation.js";
import { mostrarKpis } from "./dashboard.js";

function exportar(datos) {
  const columnas = Object.keys(datos.productos[0]);
  const celda = (v) => {
    let t = String(v);
    if (typeof v === "string" && /^[=+\-@]/.test(t)) t = "'" + t; // evita fórmulas en Excel
    return `"${t.replaceAll('"', '""')}"`;
  };
  const filas = [columnas, ...datos.productos.map((p) => columnas.map((c) => p[c]))];
  const blob = new Blob(["﻿" + filas.map((f) => f.map(celda).join(",")).join("\r\n")], { type: "text/csv" });
  const enlace = document.createElement("a");
  enlace.href = URL.createObjectURL(blob);
  enlace.download = `reporte_${datos.fecha_corte}.csv`;
  enlace.click();
  URL.revokeObjectURL(enlace.href);
}

export function iniciarReportes(datos) {
  mostrarKpis($("#kpis"), datos);
  const base = [["Código", "codigo"], ["Producto", "descripcion"]];
  const mayores = (campo) => datos.productos.filter((p) => p[campo] > 0).sort((a, b) => b[campo] - a[campo]);
  tabla($("#tablaRiesgo"), [...base, ["Unidades", "unidades_en_riesgo"], ["Costo", "costo_en_riesgo", dinero]],
    mayores("costo_en_riesgo").slice(0, 10));
  tabla($("#tablaCompra"), [...base, ["Cantidad", "compra_sugerida"]], mayores("compra_sugerida"));
  tabla($("#tablaMargen"), [...base, ["Margen %", "margen_pct"], ["Utilidad", "utilidad", dinero]],
    [...datos.productos].sort((a, b) => a.margen_pct - b.margen_pct).slice(0, 10));
  $("#exportar").addEventListener("click", () => exportar(datos));
  $("#imprimir").addEventListener("click", () => window.print());
}
