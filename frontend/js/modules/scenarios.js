import { enviarJSON } from "../config/api.js";
import { $, crear, tarjeta, dinero, guardar, leer, conEstado } from "./navigation.js";
import { dibujar } from "./charts.js";

export function iniciarEscenarios(datos) {
  const form = $("#formEscenarios");
  for (let i = 1; i <= 6; i++) {
    const label = crear("label", `Mes ${i}`);
    const input = crear("input");
    Object.assign(input, { type: "number", min: 0, max: 10, step: 0.1, value: 1, required: true });
    label.append(input);
    $("#temporada").append(label);
  }
  const simular = () => conEstado(form, "Simulando…", async () => {
    const r = await enviarJSON("/escenarios", {
      ingreso_mensual: datos.mensual.ingreso,
      costo_mensual: datos.mensual.costo,
      fecha_corte: datos.fecha_corte,
      optimista: Number($("#optimista").value),
      pesimista: Number($("#pesimista").value),
      temporada: [...form.querySelectorAll("#temporada input")].map((i) => Number(i.value)),
    });
    guardar("escenarios", r);
    const colores = ["#2e8b57", "#8e2450", "#c0392b"];
    dibujar($("#graficoEscenarios"), "line", r.etiquetas, r.escenarios.map((e, i) => (
      { label: e.nombre, data: e.ingresos, borderColor: colores[i], backgroundColor: colores[i] })));
    $("#resumenEscenarios").replaceChildren(...r.escenarios.map((e) =>
      tarjeta(e.nombre, dinero(e.total_ingreso), `Utilidad bruta: ${dinero(e.total_utilidad)}`)));
  });
  form.addEventListener("submit", (evento) => { evento.preventDefault(); simular(); });
  simular();
}
