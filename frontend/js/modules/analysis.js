import { $, tabla, dinero } from "./navigation.js";

export function iniciarAnalisis(datos) {
  const pintar = () => {
    const texto = $("#buscar").value.toLowerCase();
    const estado = $("#filtroEstado").value;
    const filas = datos.productos.filter((p) =>
      (!estado || p.estado === estado) && `${p.codigo} ${p.descripcion}`.toLowerCase().includes(texto));
    tabla($("#tabla"), [
      ["Código", "codigo"], ["Producto", "descripcion"], ["Entrada", "fecha_entrada"],
      ["Días restantes", "dias_restantes"], ["Stock", "stock"], ["Venta/día", "demanda_diaria"],
      ["Reorden", "punto_reorden"], ["Comprar", "compra_sugerida"],
      ["En riesgo", "costo_en_riesgo", dinero], ["Estado", "estado"],
    ], filas);
  };
  $("#buscar").addEventListener("input", pintar);
  $("#filtroEstado").addEventListener("change", pintar);
  pintar();
}
