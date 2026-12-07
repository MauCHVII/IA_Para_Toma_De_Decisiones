import { enviarJSON } from "../config/api.js";
import { $, crear, guardar, leer, conEstado } from "./navigation.js";

// Resumen compacto para no exceder num_ctx = 4096
function contexto(datos) {
  const top = (campo) => datos.productos.filter((p) => p[campo] > 0)
    .sort((a, b) => b[campo] - a[campo]).slice(0, 6)
    .map((p) => ({ producto: p.descripcion, [campo]: p[campo], dias_restantes: p.dias_restantes }));
  return {
    fecha_corte: datos.fecha_corte,
    kpis: datos.kpis,
    mayor_riesgo_merma: top("costo_en_riesgo"),
    compra_sugerida: top("compra_sugerida"),
    escenarios: leer("escenarios")?.escenarios.map(({ ingresos, ...resto }) => resto),
  };
}

function pintar(r) {
  $("#resumen").textContent = r.resumen_ejecutivo;
  $("#lista").replaceChildren(...r.recomendaciones.map((x) => {
    const el = crear("article", "", "tarjeta");
    el.append(crear("small", `Prioridad ${x.prioridad ?? "-"} · ${x.area ?? "General"}`),
      crear("p", x.accion ?? ""), crear("small", x.impacto_esperado ?? ""));
    return el;
  }));
}

export function iniciarRecomendaciones(datos) {
  const form = $("#formIA");
  if (leer("ia")) pintar(leer("ia"));
  form.addEventListener("submit", (evento) => {
    evento.preventDefault();
    conEstado(form, "El modelo está pensando. En CPU puede tardar uno o varios minutos…", async () => {
      const r = await enviarJSON("/ia", { objetivo: $("#objetivo").value, contexto: contexto(datos) });
      guardar("ia", r);
      pintar(r);
    });
  });
}
