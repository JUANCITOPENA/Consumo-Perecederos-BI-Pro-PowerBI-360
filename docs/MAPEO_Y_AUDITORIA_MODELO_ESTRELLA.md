# Mapeo Completo del Excel Origen, Auditoría Técnica y Nuevo Modelo Estrella Pro (2024–2026)

> **Proyecto:** `Consumo_Perecederos_BI_Pro`
> **Ubicación:** `C:\Users\User\Desktop\CARPETA DE TRABAJO DE ANTIGRAVITY CLI-JPV\Consumo_Perecederos_BI_Pro`
> **Archivo Origen Auditado:** `C:\Users\User\Desktop\PROYECTO PRUEBA TECBICA'\Ventas_Consumo_Perecederos_PowerBI_2024_2026_3.xlsx` (intacto, solo lectura)
> **Nuevo Modelo Estrella Generado:** `data\Modelo_Estrella_Consumo_Perecederos_PowerBI_2024_2026.xlsx` (`9.12 MB`)
> **Script Generador Optimizado:** `scripts\generar_modelo_estrella_pro.py`

---

## 1. Mapeo Completo del Excel Origen (`Ventas_Consumo_Perecederos_PowerBI_2024_2026_3.xlsx`)

El archivo original pesaba `0.97 MB` y contenía **4 hojas** con estructura semi-plana (versión previa al modelo estrella de 8 hojas del script):

| Hoja Original | Filas | Columnas | Grano / Propósito | Observación Principal |
| :--- | :---: | :---: | :--- | :--- |
| `Ventas` | 2,500 | 46 | Línea de factura (1,224 facturas únicas) | Mezcla atributos de cliente, producto, vendedor, finanzas, meta artificial y snapshot de almacén (`Stock_Disponible` = `Inventario_Nuevo` duplicados). |
| `Movimientos_Almacen` | 3,582 | 16 | Movimiento de kardex por lote | `Fecha_Movimiento` inicia el `2023-12-21` (antes de `2024-01-01`). Presenta 531 bajas por vencimiento masivas. |
| `Resumen_Inventario` | 20 | 20 | Consolidado por SKU | **Crítico:** Merma por vencimiento del **61% al 93.3%** en 14 de 20 productos (`RD$ 21.9M` en merma vs `RD$ 2.1M` de margen neto). |
| `Dim_Productos` | 20 | 10 | Catálogo maestro de SKUs | 7 categorías, 20 productos. Sin clasificación fiscal DGII ni clasificación de vida útil. |

---

## 2. Auditoría de Hallazgos Críticos (Excel Origen + Script Python Pegado)

Se identificaron **11 brechas de realismo, ingeniería de datos y rendimiento** que fueron resueltas en el nuevo script:

| # | Hallazgo Detectado | Impacto Negativo en BI / Negocio | Solución Aplicada en `generar_modelo_estrella_pro.py` |
| :-: | :--- | :--- | :--- |
| 1 | **Merma irreal del 80%–93% en perecederos** | Se perdían `RD$ 21.9M` en vencimientos frente a `RD$ 2.1M` de margen neto (empresa quebrada). Ocurría por comprar `Stock_Maximo` (600 uds) para un pan de 8 días de vida útil. | **Motor FEFO real** con cola de lotes y compras calibradas por *Demanda Diaria × Cobertura Óptima según vida útil*. **Merma global realista: `1.92%`** (`1.4%–6.1%` en perecederos; `0%` en despensa). |
| 2 | **Bloqueo de rendimiento con `500,000` filas en Excel** | El script pegado tenía `TOTAL_REGISTROS = 500000` + `iterrows()` + `openpyxl` celda por celda (~50M celdas), lo que colapsaba RAM/CPU y generaba un `.xlsx` >200 MB. | Vectorización + `XlsxWriter`. Escala óptima para Excel + Power BI: **`30,000` líneas** (~`12,054` facturas, `9.12 MB`, generado en `1.4s` y exportado en `15.9s`). Flag `EXPORTAR_CSV = True` listo si se requiere escalar a `500K+` en CSV/SQL. |
| 3 | **Sin estacionalidad ni crecimiento YoY** | Ventas planas (~2.7M en 2024 y 2.7M en 2025); Diciembre vendía menos que Mayo. | Curva RD realista: **crecimiento YoY (+19.6% 2025 vs 2024)**, picos **Nov–Dic (+20% a +38%)**, **Semana Santa**, **Quincenas (15/30)** y **Viernes–Sábado**. |
| 4 | **Distribución uniforme (sin Pareto 80/20)** | Todos los clientes y SKUs vendían casi igual. | Pesos Pareto por SKU (Arroz, Pollo, Leche, Agua lideran) y por Cliente (Mayoristas/B2B concentran ~70% del volumen). |
| 5 | **ITBIS 18% plano a todo el catálogo** | Fiscalmente incorrecto en RD (DGII): leche, pollo fresco, pan, arroz, huevos, plátano y tomate no pagan 18%. | **Fiscalidad DGII real** en `Dim_Productos`: **0% Exento** (canasta básica), **16% Tasa Reducida** (yogurt, aceite, azúcar, café, mantequilla) y **18% Tasa General** (embutidos, queso, atún, jugos). |
| 6 | **Precios congelados 30 meses sin descuentos** | `% Margen` idéntico de enero 2024 a junio 2026. | Inflación gradual (~3.8% anual) + estacionalidad agrícola + **descuentos comerciales por canal** (Mayorista 4–8%, B2B 2–5%, Online 0–3%, Tienda 0%). |
| 7 | **Metas artificiales por línea de factura** | Calculadas "hacia atrás" por línea y forzadas entre 85–120%; antipatrón en Power BI. | Nueva tabla independiente **`Fact_Metas_Comerciales`** a grano **Mes × Vendedor** (150 filas), con vendedores reales sobre meta (`109.8%`) y bajo meta (`89.3%`). |
| 8 | **Fechas huérfanas en `Dim_Calendario`** | `Entrada Inicial` ocurría en dic-2023 y `Dim_Calendario` iniciaba en ene-2024 -> `(En blanco)` en Power BI. | `Dim_Calendario` inicia el **`2023-12-01`** hasta `2026-06-30` (0 fechas huérfanas en todas las Facts). |
| 9 | **Fechas futuras tras `FECHA_CORTE`** | Devoluciones (`+1d`) y abonos (`+15d`) superaban `2026-06-30`. | Todas las fechas operativas estrictamente acotadas `<= 2026-06-30`. |
| 10 | **Redundancia de columnas en tablas de hechos** | Las Facts repetían `Producto`, `Categoria`, `Cliente`, `Vendedor`. | **Modelo Estrella Kimball puro**: Facts limpias con Foreign Keys + Dimensiones enriquecidas (mejor compresión VertiPaq). |
| 11 | **Sin alertas reales de stock al cierre** | 19 de 20 SKUs terminaban en `Stock Óptimo`. | Al cierre `2026-06-30`: **14 Stock Óptimo, 3 Stock Bajo, 2 Stock Crítico / Reorden y 1 Agotado**. |

---

## 3. Arquitectura del Nuevo Modelo Estrella (9 Hojas — Kimball Star Schema)

### A. Tablas de Dimensiones (4)
| Tabla | Filas | Cols | PK | Atributos Clave para Slicers y Storytelling |
| :--- | :---: | :---: | :--- | :--- |
| `Dim_Calendario` | 943 | 18 | `Fecha` | `Anio`, `Semestre`, `Trimestre`, `Anio_Trimestre`, `Mes_Num`, `Mes_Nombre`, `Mes_Corto`, `Anio_Mes`, `Anio_Mes_Orden`, `Fecha_Mes`, `Dia_Semana_Num`, `Dia_Semana`, `Es_Fin_Semana`, `Es_Quincena`, `Temporada` |
| `Dim_Productos` | 20 | 14 | `Codigo_Producto` | `Producto`, `Categoria`, `Clasificacion_Perecedero`, `Vida_Util_Dias`, `Tasa_ITBIS`, `Categoria_Fiscal_DGII`, `Stock_Minimo`, `Stock_Maximo`, `Proveedor_Principal` |
| `Dim_Clientes` | 20 | 9 | `Codigo_Cliente` | `Cliente`, `Canal_Compra`, `Segmento_Cliente`, `Ciudad`, `Region`, `Limite_Credito_RD`, `Vendedor_Titular` |
| `Dim_Vendedores` | 5 | 5 | `Codigo_Vendedor` | `Vendedor`, `Zona_Asignada`, `Nivel_Comercial`, `Comision_Pct` |

### B. Tablas de Hechos (4) y Snapshot Agregado (1)
| Tabla | Filas | Cols | Grano | Foreign Keys (`1:*` Unidireccional) |
| :--- | :---: | :---: | :--- | :--- |
| `Fact_Ventas` | 30,000 | 35 | Línea de factura (`ID_Linea`) | `Fecha` -> `Dim_Calendario[Fecha]`<br>`Codigo_Producto` -> `Dim_Productos[Codigo_Producto]`<br>`Codigo_Cliente` -> `Dim_Clientes[Codigo_Cliente]`<br>`Codigo_Vendedor` -> `Dim_Vendedores[Codigo_Vendedor]` |
| `Fact_Gestion_Almacen` | 32,129 | 21 | Movimiento Kardex FEFO (`ID_Movimiento`) | `Fecha_Movimiento` -> `Dim_Calendario[Fecha]`<br>`Codigo_Producto` -> `Dim_Productos[Codigo_Producto]` |
| `Fact_Gestion_Cobros` | 12,054 | 23 | Factura en Cartera (`ID_Cobro` / `ID_Venta`) | `Fecha_Emision` -> `Dim_Calendario[Fecha]`<br>`Codigo_Cliente` -> `Dim_Clientes[Codigo_Cliente]`<br>`Codigo_Vendedor` -> `Dim_Vendedores[Codigo_Vendedor]` |
| `Fact_Metas_Comerciales` | 150 | 6 | Mes × Vendedor (`ID_Meta`) | `Fecha_Mes` -> `Dim_Calendario[Fecha]`<br>`Codigo_Vendedor` -> `Dim_Vendedores[Codigo_Vendedor]` |
| `Agg_Resumen_Inventario` | 20 | 22 | Snapshot al `2026-06-30` por SKU | `Codigo_Producto` -> `Dim_Productos[Codigo_Producto]` (`1:1` o uso directo en vista de cierre) |

> **Regla Anti-Ambigüedad Power BI (Kimball):** NO crear relaciones activas directas entre `Fact_Ventas`, `Fact_Gestion_Cobros` y `Fact_Gestion_Almacen`. Todas se filtran de manera unidireccional (`1:*`) desde las **4 Dimensiones Conformadas**.

---

## 4. Resultados de la Auto-Auditoría QA Gate (Cifras Verificadas)

| Indicador de Calidad / Negocio | Resultado Verificado | Estado |
| :--- | :--- | :---: |
| **Cuadre Contable `Fact_Ventas` vs `Fact_Gestion_Cobros`** | `RD$ 99,589,235.43 == RD$ 99,589,235.43` (`Diff = 0.00`) | OK |
| **Integridad `Dim_Calendario`** | `0` fechas huérfanas en las 4 tablas de hechos | OK |
| **Integridad Claves Foráneas** | `100%` FK válidas en Productos, Clientes y Vendedores | OK |
| **Ventas Netas (Subtotal Neto) 2024 -> 2025 -> 2026 H1** | `RD$ 32.46M` -> `RD$ 38.83M` (`+19.6% YoY`) -> `RD$ 20.60M` (6 meses) | OK |
| **Margen Neto Acumulado** | `RD$ 25,579,074.90` (`27.84%` sobre Subtotal Neto) | OK |
| **Tasa de Merma Global (Unidades)** | `1.92%` (`Costo Merma: RD$ 952,387.03` = `3.72%` del Margen Neto) | OK |
| **Estatus de Stock al Cierre (`2026-06-30`)** | 14 Óptimo · 3 Stock Bajo · 2 Stock Crítico · 1 Agotado | OK |
| **Cumplimiento Global de Metas** | `105.45%` (rango por vendedor: `89.3%` a `109.8%`) | OK |
| **Cartera Pendiente al Cierre** | `RD$ 3,143,758.40` (En Mora: `RD$ 1,580,356.32` = `50.3%` de la cartera abierta) | OK |
