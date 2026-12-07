// Datos compartidos entre páginas; se borran al cerrar la pestaña
export const guardar = (clave, valor) => sessionStorage.setItem(clave, JSON.stringify(valor));
export const leer = (clave) => JSON.parse(sessionStorage.getItem(clave));

export const $ = (selector) => document.querySelector(selector);
export const dinero = (n) => n.toLocaleString("es-MX", { style: "currency", currency: "MXN" });

// Siempre textContent: el contenido del CSV y de la IA no se interpreta como HTML
export function crear(etiqueta, texto = "", clase = "") {
  const el = document.createElement(etiqueta);
  el.textContent = texto;
  if (clase) el.className = clase;
  return el;
}

export function tarjeta(titulo, valor, detalle = "") {
  const el = crear("div", "", "tarjeta");
  el.append(crear("span", titulo), crear("b", valor), crear("small", detalle));
  return el;
}

export function tabla(destino, columnas, filas) {
  const cabecera = crear("tr");
  cabecera.append(...columnas.map(([titulo]) => crear("th", titulo)));
  const cuerpo = filas.map((fila) => {
    const tr = crear("tr");
    for (const [, clave, formato] of columnas) {
      const td = crear("td");
      if (clave === "estado") td.append(crear("span", fila[clave], `estado ${fila[clave]}`));
      else td.textContent = formato ? formato(fila[clave]) : fila[clave];
      tr.append(td);
    }
    return tr;
  });
  destino.replaceChildren(cabecera, ...cuerpo);
}

export async function conEstado(formulario, mensaje, tarea) {
  const boton = formulario.querySelector("button");
  const estado = formulario.querySelector("#estado");
  boton.disabled = true;
  estado.textContent = mensaje;
  try {
    await tarea();
    estado.textContent = "";
  } catch (error) {
    estado.textContent = error.message;
  } finally {
    boton.disabled = false;
  }
}
