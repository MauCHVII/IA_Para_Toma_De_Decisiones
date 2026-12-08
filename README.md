# Flori d'amore - IA para toma de decisiones

Aplicación web para apoyar la gestión de inventario y las decisiones comerciales de una florería mayorista. Permite cargar un archivo CSV, analizar ventas y existencias, calcular indicadores FEFO, proyectar escenarios a seis meses y obtener recomendaciones mediante un modelo de IA ejecutado localmente con Ollama.

Todo el procesamiento puede realizarse sin enviar los datos a servicios externos.

## Funciones

- Clasificación de lotes según su vida útil y fecha de entrada.
- Identificación de lotes vencidos, urgentes, reordenables, con sobrestock o en estado OK.
- Cálculo de demanda diaria, punto de reorden y compra sugerida.
- Cálculo de ingreso, utilidad, margen y costo en riesgo de merma.
- Panel de inventario FEFO con filtros por estado y búsqueda.
- Proyección optimista, pesimista y base para los siguientes seis meses.
- Recomendaciones generadas por el modelo local de Ollama.
- Exportación de reportes a CSV e impresión o generación de PDF desde el navegador.

## Tecnologías

- Frontend: HTML, CSS y JavaScript sin framework.
- Backend: Python, FastAPI y Pandas.
- Inteligencia artificial: Ollama con el modelo `qwen3.5:4b`.
- Gráficas: Chart.js incluido localmente.

## Requisitos

- Windows.
- Python 3.10 o superior.
- Ollama instalado.
- Dependencias de Python indicadas en `backend/requirements.txt`.

## Instalación

1. Abre una terminal en la carpeta del proyecto.

2. Instala las dependencias de Python:

```bat
py -m pip install -r backend\requirements.txt
```

3. Asegúrate de que el modelo de Ollama esté disponible. Si no está instalado, ejecuta:

```bat
ollama pull qwen3.5:4b
```

Si Ollama ya usa una instalación existente, el archivo `run.bat` configura `OLLAMA_MODELS` con la carpeta `models` incluida en este proyecto.

## Inicio rápido

Desde la carpeta principal del proyecto, ejecuta:

```bat
run.bat
```

El archivo inicia:

- Ollama en el puerto `11434`.
- La API de FastAPI en `http://127.0.0.1:8000`.
- El servidor web en `http://127.0.0.1:5500`.

También abre automáticamente la aplicación en el navegador.

## Ejecución manual

En una primera terminal, inicia Ollama:

```bat
set OLLAMA_MODELS=%cd%\models
ollama serve
```

En una segunda terminal, inicia el backend:

```bat
cd backend
py -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

En una tercera terminal, inicia el frontend:

```bat
cd frontend
py -m http.server 5500 --bind 127.0.0.1
```

Después abre `http://127.0.0.1:5500/index.html`.

## Preparación del CSV

El archivo debe utilizar UTF-8 o CP1252 y contener estas columnas obligatorias:

| Columna | Descripción |
|---|---|
| `codigo` | Código del producto o lote |
| `descripcion` | Nombre o descripción del producto |
| `fecha_entrada` | Fecha de entrada en formato `AAAA-MM-DD` |
| `fecha_salida` | Fecha de salida o registro |
| `costo_compra_unitario` | Costo unitario de compra |
| `cantidad_inicial` | Cantidad disponible al inicio |
| `cantidad_entrada` | Cantidad recibida |
| `precio_venta_unitario` | Precio unitario de venta |
| `cantidad_salida` | Cantidad vendida |
| `stock_actual` | Existencia actual |

Las cantidades y costos deben ser números no negativos. La aplicación conserva la estructura completa de los cálculos, pero no guarda el archivo CSV en una carpeta del servidor.

Hay dos ejemplos disponibles:

- `data\samples\flori_damore_maestro_ia.csv`
- `data\samples\ventas_ejemplo.csv`

Los datos de inventario se cargan desde la pantalla **Inicio**. Las columnas adicionales no obligatorias no afectan el análisis básico.

## Uso de la aplicación

1. Carga el CSV y selecciona la fecha de corte.
2. Ajusta el lead time y los días de seguridad si lo necesitas.
3. Revisa los indicadores y la clasificación FEFO.
4. Consulta las proyecciones de escenarios a seis meses.
5. Solicita recomendaciones al modelo local.
6. Exporta el reporte en CSV o usa la opción de impresión del navegador.

Los datos se conservan en el navegador mediante almacenamiento local mientras no se cambie o limpie su contenido.

## Endpoints principales

Método | Ruta              | Descripción 
`GET`  | `/api/salud`      | Comprueba que la API esté activa
`POST` | `/api/analizar`   | Analiza el archivo CSV
`POST` | `/api/escenarios` | Genera escenarios a seis meses
`POST` | `/api/ia`         | Solicita recomendaciones al modelo local
La documentación interactiva de FastAPI está disponible en `http://127.0.0.1:8000/docs` mientras el backend esté en ejecución.

## Solución de problemas

### Ollama no responde

- Ejecuta `ollama serve`.
- Confirma que `OLLAMA_MODELS` apunta a la carpeta `models` del proyecto si deseas reutilizar sus modelos.
- Verifica que el modelo esté instalado con `ollama list`.
- La primera ejecución o el uso en CPU puede tardar varios minutos.

### El backend no inicia

- Instala las dependencias con `py -m pip install -r backend\requirements.txt`.
- Confirma que el puerto `8000` no esté ocupado.
- Ejecuta el servidor desde la carpeta `backend`.

### El frontend no carga

- Confirma que el servidor está activo en `http://127.0.0.1:5500`.
- Ejecuta `run.bat` nuevamente para reiniciar el servidor web.
- Usa `http://127.0.0.1:5500/index.html`; no abras el archivo HTML directamente con `file://`.

### El CSV es rechazado

- Verifica las columnas obligatorias.
- Usa fechas con el formato `AAAA-MM-DD`.
- No uses valores vacíos, negativos ni textos en las columnas numéricas.

## Limitaciones

- Las vidas útiles son supuestos definidos por tipo de flor y pueden requerir validación operativa.
- La proyección es una simulación basada en el periodo registrado; no reemplaza un pronóstico estadístico.
- Las recomendaciones deben ser revisadas por personal responsable antes de utilizarlas.
- OTIF y rutas no se calculan porque el formato CSV no incluye pedidos ni entregas.