import { $, leer } from "./modules/navigation.js";
import { iniciarCarga } from "./modules/file-upload.js";
import { mostrarPanel } from "./modules/dashboard.js";
import { iniciarAnalisis } from "./modules/analysis.js";
import { iniciarEscenarios } from "./modules/scenarios.js";
import { iniciarRecomendaciones } from "./modules/recommendations.js";
import { iniciarReportes } from "./modules/reports.js";

const pagina = $("main").dataset.pagina;
const datos = leer("datos");
const iniciar = {
  index: mostrarPanel, analisis: iniciarAnalisis, escenarios: iniciarEscenarios,
  recomendaciones: iniciarRecomendaciones, reportes: iniciarReportes,
};

if (pagina === "index") iniciarCarga();
if (datos) {
  $("#contenido").hidden = false;
  iniciar[pagina](datos);
} else if (pagina !== "index") {
  $("#sinDatos").hidden = false;
}
