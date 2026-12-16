# Proyecto Power BI Enterprise 360° (PBIP / PBIR / TMDL) — ERP + CRM + Supply Chain RD

> **Archivo Principal:** `ERP_CRM_Consumo_RD_360.pbip`
> **Lanzador Rápido:** `ABRIR_DASHBOARD_POWERBI.bat`
> **Conexión SQL Server Centralizada:** `localhost` → Base de Datos **`ERP_CRM_CONSUMO_RD_PRO`** (`definition/expressions.tmdl`)
> **Auditoría QA Gate:** **8 / 8 CHECKS APROBADOS** (`0` missing fields · `0` rutas ambiguas · `488` GUIDs únicos · `80` JSON válidos)

---

## 1. Inicio Rápido en Power BI Desktop

1. Ejecuta **`ABRIR_DASHBOARD_POWERBI.bat`** (o haz doble clic en **`ERP_CRM_Consumo_RD_360.pbip`**).
2. En el primer arranque, haz clic en **Actualizar (Refresh)** en la cinta superior para importar los `166,756` registros desde SQL Server `ERP_CRM_CONSUMO_RD_PRO` (si pide credenciales, selecciona **Windows** o usuario SQL **`JUANCITO`**).
3. Si Power BI pide autorización para cargar el objeto visual certificado **HTML Content** de AppSource, haz clic en **Habilitar / Permitir** (ya está registrado en `definition/report.json` bajo `publicCustomVisuals`).
4. **Cambio de servidor en 1 línea (si llevas el proyecto a otra PC):** Edita `ERP_CRM_Consumo_RD_360.SemanticModel\definition\expressions.tmdl` y cambia `"localhost"` por `"10.0.0.15"` o `"192.168.2.22"`.

---

## 2. Arquitectura del Reporte (9 Páginas · 62 Visuales · 119 Medidas DAX)

Todas las páginas operan en **1920×1080 sin scroll (`FitToPage`)** con **Menú Vertical (`pageNavigator` `orientation: 1D`)** y **5 Segmentadores Dropdown** en el sidebar izquierdo (`x: 12..216`):

| Página | Tipo | Contenido Principal |
| :--- | :---: | :--- |
| **`📊 01. Ejecutivo & Ventas`** | Reporte | KPI Board 1x6 YoY (`HTML_KPI_Comercial_1x6`) · Banner Storytelling · Ventas vs Meta (Línea) · Ranking 32 Provincias (Barras) · Cuota Segmento (Donut) · Categorías Ventas/Margen · Tabla Maestra ABC Pareto Productos con DGII y Semáforo Stock. |
| **`🛰️ 02. CRM Preventa & GPS`** | Reporte | KPI Board 1x6 CRM/GPS (`HTML_KPI_CRM_Logistica_1x6`) · Banner Auditoría GPS · Tendencia Pedidos→Facturación (85–110%) vs Fill Rate · Ranking Vendedores vs Meta · Ranking OTIF Choferes · 2 Tablas Auditoría GPS con **Fotos HD RandomUser** y semáforos `🟢🟡🔴`. |
| **`🏭 03. Supply Chain & CxC`** | Reporte | KPI Board 1x6 Supply/CxC (`HTML_KPI_Supply_CxC_1x6`) · Banner Diagnóstico · Producción Plan vs Real · Aging Cartera CxC · Donut Stock Cierre · Tabla FEFO/Merma/Reorden + Tabla Morosidad CxC por Cliente. |
| **`🧠 04. Finanzas, ML & OKRs`** | Reporte | KPI Board 1x6 EBITDA/ROI/ROE/ROAS/OKR (`HTML_KPI_Finanzas_ML_1x6`) · Banner Financiero · **Panel ML Clustering K-Means/RFM & Pareto ABC 80/20 (`HTML_ML_Cluster_Pareto_SVG`)** · **Cascada P&L & OKRs (`HTML_OKR_PnL_Waterfall_SVG`)** · Nómina/Comisiones/HE por Departamento · Tabla Clustering ML & ABC Clientes. |
| **`🏛️ 05. Acerca del Autor`** | Institucional | Presentación oficial canónica del **Ing. Juancito Peña Vizcaíno** (`HTML_Perfil_Autor_JPV`) + Menú Vertical persistente. |
| **`💼 Tooltip Vendedor HD`** | Tooltip 520×340 | Foto RandomUser, Ruta, Ventas, % Meta, Efectividad, GPS Presencial y Semáforos. |
| **`🚛 Tooltip Chofer HD`** | Tooltip 520×340 | Foto RandomUser, Licencia, Ruta CEDIS, Despachos, OTIF %, GPS Entrega %, Km y Carga. |
| **`📦 Tooltip Producto HD`** | Tooltip 520×340 | SKU, Categoría, DGII, Vida Útil, Ventas, Margen %, Ped→Fac, Stock, Merma % y ABC. |
| **`🏢 Tooltip Cliente HD`** | Tooltip 520×340 | Cliente, Negocio, RNC/Cédula DGII, e-CF, Provincia, Cluster ML, ABC, Cartera y Mora. |

---

## 3. Estructura Modular Editable (PBIR + TMDL)
- **Visuales individuales:** `ERP_CRM_Consumo_RD_360.Report\definition\pages\<pagina>\visuals\<visual>\visual.json`
- **Medidas DAX y HTML/SVG:** `ERP_CRM_Consumo_RD_360.SemanticModel\definition\tables\_Medidas.tmdl`
- **Relaciones Estrella Pura (40 activas):** `ERP_CRM_Consumo_RD_360.SemanticModel\definition\relationships.tmdl`
- **Regenerar y Re-auditar todo en 1 comando:** `python ..\scripts\construir_y_auditar_pbip.py`
