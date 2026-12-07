export const API_URL = "http://127.0.0.1:8000/api";

export async function pedir(ruta, opciones) {
  let respuesta;
  try {
    respuesta = await fetch(API_URL + ruta, opciones);
  } catch {
    throw new Error("No se pudo conectar con el backend (puerto 8000).");
  }
  const cuerpo = await respuesta.json().catch(() => ({}));
  if (!respuesta.ok) {
    throw new Error(typeof cuerpo.detail === "string" ? cuerpo.detail : "Revisa los valores capturados.");
  }
  return cuerpo;
}

export const enviarJSON = (ruta, datos) =>
  pedir(ruta, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(datos) });
