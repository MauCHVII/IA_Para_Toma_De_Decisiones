import { $, crear, tarjeta, dinero } from "./navigation.js";
import { dibujar } from "./charts.js";

export function mostrarKpis(destino, datos) {
  const k = datos.kpis;
  destino.replaceChildren(
    tarjeta("Ingreso del periodo", dinero(k.ingreso), `${datos.dias_periodo} días`),
    tarjeta("Utilidad bruta", dinero(k.utilidad), `Margen ${k.margen_pct} %`),
    tarjeta("Capital en inventario", dinero(k.valor_stock_costo), `${k.productos} productos`),
    tarjeta("Costo en riesgo de merma", dinero(k.costo_en_riesgo), `Al ${datos.fecha_corte}`),
    tarjeta("Productos por comprar", String(k.por_reordenar), "Según punto de reorden"),
  );
}

export function mostrarPanel(datos) {
  $("#contenido").hidden = false;
  $("#avisos").replaceChildren(...datos.avisos.map((a) => crear("li", a)));
  mostrarKpis($("#kpis"), datos);
  const estados = ["Vencido", "Urgente", "Reordenar", "Sobrestock", "OK"];
  const conteo = estados.map((e) => datos.productos.filter((p) => p.estado === e).length);
  dibujar($("#graficoEstados"), "bar", estados,
    [{ label: "Lotes", data: conteo, backgroundColor: ["#d9534f", "#ef9a4a", "#a98bd0", "#e6c24a", "#5f8a4b"], borderRadius: 6 }],
    { plugins: { legend: { display: false } }, scales: { y: { ticks: { precision: 0 } } } });
}
