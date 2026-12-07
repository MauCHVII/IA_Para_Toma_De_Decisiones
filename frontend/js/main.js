import { API_BASE_URL } from "./config/api.js";
import { renderizarGrafico } from "./modules/charts.js";

const form = document.getElementById("formAnalisis");
const btn = document.getElementById("btnAnalizar");
const estado = document.getElementById("estado");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const archivo = document.getElementById("archivoCsv").files[0];
  const objetivo = document.getElementById("objetivo").value;
  if (!archivo) return alert("Selecciona un archivo CSV primero.");

  btn.disabled = true;
  estado.textContent = "Calculando métricas y consultando a Qwen 3.5 local...";

  try {
    const formData = new FormData();
    formData.append("archivo", archivo);
    formData.append("objetivo", objetivo);

    const resp = await fetch(`${API_BASE_URL}/api/analizar`, { method: "POST", body: formData });
    const data = await resp.json();
    const ia = data.analisis_ia;

    document.getElementById("resumen").textContent = ia.resumen_ejecutivo;
    renderizarGrafico(document.getElementById("graficoEscenarios"), ia.grafico);

    document.getElementById("listaEscenarios").innerHTML = ia.escenarios
      .map((s) => `<div class="tarjeta"><strong>${s.nombre} (${s.probabilidad})</strong><p>${s.descripcion}</p></div>`)
      .join("");

    document.getElementById("listaRecomendaciones").innerHTML = ia.recomendaciones
      .map((r) => `<div class="tarjeta"><strong>Prioridad ${r.prioridad}</strong><p>${r.accion}</p><small>Impacto: ${r.impacto_esperado}</small></div>`)
      .join("");

    estado.textContent = "Análisis completado en local.";
  } catch (err) {
    estado.textContent = "Error al conectar con el motor de IA. Revisa la ventana del backend.";
  } finally {
    btn.disabled = false;
  }
});