export function dibujar(canvas, tipo, etiquetas, series, opciones = {}) {
  window.Chart.getChart(canvas)?.destroy();
  new window.Chart(canvas, {
    type: tipo,
    data: { labels: etiquetas, datasets: series },
    options: { responsive: true, maintainAspectRatio: false, ...opciones },
  });
}
