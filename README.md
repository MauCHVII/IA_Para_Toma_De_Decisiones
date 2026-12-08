# Flori d'amore

Aplicación para revisar las ventas y el inventario de una florería mayorista. Carga un archivo CSV para ver el estado de los productos, calcular indicadores y revisar posibles escenarios y recomendaciones.

El análisis y las recomendaciones se hacen localmente. Los archivos CSV no se guardan en el servidor.

## Qué incluye

- Clasificación del inventario por fecha de vencimiento y entrada (FEFO).
- Avisos de productos vencidos, próximos a vencer, con poco stock, con exceso o en buen estado.
- Cálculo de demanda diaria, punto de reorden y cantidad sugerida para comprar.
- Indicadores de ingresos, utilidad, margen y costo en riesgo de merma.
- Panel de inventario con búsqueda y filtros.
- Proyecciones optimistas, pesimistas y base para seis meses.
- Recomendaciones generadas con Ollama en el equipo.
- Exportación de reportes a CSV e impresión o guardado en PDF desde el navegador.

## Requisitos

- Windows.
- Python 3.10 o posterior.
- Ollama.

Las dependencias de Python están en `backend\requirements.txt`.

## Instalación e inicio

Abre una terminal en la carpeta del proyecto e instala las dependencias:

```bat
py -m pip install -r backend\requirements.txt
```

Si el modelo no está instalado, ejecuta:

```bat
ollama pull qwen3.5:4b
```

Después inicia la aplicación con:

```bat
run.bat
```

Se abrirá en el navegador. El archivo inicia Ollama, el backend en `http://127.0.0.1:8000` y la página en `http://127.0.0.1:5500`. También configura Ollama para usar la carpeta `models` del proyecto.

## Inicio manual

Si prefieres iniciar cada parte por separado, abre tres terminales desde la carpeta del proyecto.

En la primera, inicia Ollama:

```bat
set OLLAMA_MODELS=%cd%\models
ollama serve
```

En la segunda, inicia el backend:

```bat
cd backend
py -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

En la tercera, inicia la página:

```bat
cd frontend
py -m http.server 5500 --bind 127.0.0.1
```

Luego abre `http://127.0.0.1:5500/index.html`.

## Archivo CSV

El archivo debe estar en formato UTF-8 o CP1252 e incluir estas columnas:

| Columna | Para qué se usa |
|---|---|
| `codigo` | Código del producto o lote |
| `descripcion` | Nombre o descripción |
| `fecha_entrada` | Fecha de entrada (`AAAA-MM-DD`) |
| `fecha_salida` | Fecha de salida o registro |
| `costo_compra_unitario` | Costo de compra por unidad |
| `cantidad_inicial` | Cantidad inicial |
| `cantidad_entrada` | Cantidad recibida |
| `precio_venta_unitario` | Precio de venta por unidad |
| `cantidad_salida` | Cantidad vendida |
| `stock_actual` | Existencia actual |

Las cantidades y los costos deben ser números iguales o mayores que cero. Hay archivos de ejemplo en `data\samples`. Las columnas adicionales no afectan el análisis básico.

## Uso

1. Carga el CSV desde la pantalla **Inicio** y elige una fecha de corte.
2. Si hace falta, cambia el lead time y los días de seguridad.
3. Revisa los indicadores y el inventario.
4. Consulta los escenarios y las recomendaciones.
5. Exporta el reporte o imprímelo desde el navegador.

Los datos se guardan en el almacenamiento local del navegador hasta que se cambien o se borren.

## API

La documentación de FastAPI está disponible en `http://127.0.0.1:8000/docs` mientras el backend esté activo.

| Método | Ruta | Uso |
|---|---|---|
| `GET` | `/api/salud` | Comprueba que la API esté activa |
| `POST` | `/api/analizar` | Analiza un CSV |
| `POST` | `/api/escenarios` | Genera escenarios a seis meses |
| `POST` | `/api/ia` | Pide recomendaciones a Ollama |

## Si algo no funciona

**Ollama no responde:** comprueba que esté instalado y ejecuta `ollama serve`. Puedes revisar los modelos con `ollama list`. La primera ejecución puede tardar, especialmente si el equipo usa CPU.

**El backend no inicia:** instala las dependencias con el comando de arriba y revisa que el puerto `8000` esté libre.

**La página no abre:** comprueba que el puerto `5500` esté libre e inicia de nuevo `run.bat`. Abre `http://127.0.0.1:5500/index.html`; no abras el archivo HTML directamente.

**El CSV da error:** revisa que tenga las columnas indicadas, que las fechas usen el formato `AAAA-MM-DD` y que las cantidades y costos no estén vacíos, sean numéricos y no sean negativos.

## Consideraciones

- La vida útil se estima según el tipo de flor; conviene revisar esos valores con el equipo de la florería.
- Las proyecciones usan los datos del periodo cargado y son una referencia, no un pronóstico estadístico.
- Revisa las recomendaciones antes de tomar decisiones.
- No se calculan OTIF ni rutas porque el CSV no incluye datos de pedidos y entregas.
