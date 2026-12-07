import { pedir } from "../config/api.js";
import { $, guardar, conEstado } from "./navigation.js";
import { mostrarPanel } from "./dashboard.js";

export function iniciarCarga() {
  const form = $("#formCarga");
  form.addEventListener("submit", (evento) => {
    evento.preventDefault();
    conEstado(form, "Calculando métricas…", async () => {
      const datos = new FormData();
      datos.append("archivo", $("#archivo").files[0]);
      if ($("#fechaCorte").value) datos.append("fecha_corte", $("#fechaCorte").value);
      datos.append("lead_time", $("#leadTime").value);
      datos.append("dias_seguridad", $("#seguridad").value);
      const resultado = await pedir("/analizar", { method: "POST", body: datos });
      sessionStorage.clear(); // descarta escenarios e IA del archivo anterior
      guardar("datos", resultado);
      $("#fechaCorte").value = resultado.fecha_corte;
      mostrarPanel(resultado);
    });
  });
}
