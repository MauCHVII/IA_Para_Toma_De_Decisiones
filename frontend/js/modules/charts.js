let instanciaGrafico = null;

export function renderizarGrafico(canvas, grafico) {
  if (instanciaGrafico) instanciaGrafico.destroy();

  instanciaGrafico = new Chart(canvas, {
    type: "line",
    data: {
      labels: grafico.etiquetas,
      datasets: [
        { label: "Optimista", data: grafico.escenario_optimista, borderColor: "#16a34a", tension: 0.3 },
        { label: "Base", data: grafico.escenario_base, borderColor: "#2563eb", tension: 0.3 },
        { label: "Pesimista", data: grafico.escenario_pesimista, borderColor: "#dc2626", tension: 0.3 },
      ],
    },
    options: { responsive: true },
  });
}