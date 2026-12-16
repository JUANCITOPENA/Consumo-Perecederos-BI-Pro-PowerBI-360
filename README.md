<div align="center">

<img src="PowerBI_Enterprise_360/assets/logo_consumo_rd_360.png" alt="ERP/CRM Consumo RD 360° Logo" width="180" />

# 🚀 ERP / CRM Consumo & Perecederos RD 360° — Enterprise BI Suite

**Plataforma End-to-End de Inteligencia de Negocios, SQL Server Enterprise y Power BI Modular (PBIP / PBIR / TMDL)**

[![Ver en Power BI Service](https://img.shields.io/badge/🚀%20Ver%20Dashboard%20Interactivo-En%20Vivo%20(Power%20BI)-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://app.powerbi.com/view?r=eyJrIjoiZDJmNmUzZjctNWM4YS00NjA2LThmNTEtNWZjZTA5MmQ4MjM2IiwidCI6IjMwOTE4NjllLTFiNWMtNDlhNy1iZWQwLTA1ODJiMjBlYzg0NSIsImMiOjJ9)
[![Power BI](https://img.shields.io/badge/Power%20BI-PBIP%20%7C%20PBIR%20%7C%20TMDL-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](PowerBI_Enterprise_360/ERP_CRM_Consumo_RD_360.pbip)
[![DAX](https://img.shields.io/badge/DAX-153%20Medidas-0078D4?style=for-the-badge)](#-manual-completo-de-medidas-dax-153-medidas)
[![SQL Server](https://img.shields.io/badge/SQL%20Server-Enterprise%20DDL%20%26%20Vistas-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)](sql_server/)
[![Kimball](https://img.shields.io/badge/Arquitectura-Star%20Schema%20(22%20Tablas%20%7C%2040%20Rel.)-10B981?style=for-the-badge)](#-modelo-semántico-y-relaciones-22-tablas--40-relaciones)

<br />

<img src="docs/screenshots/00_portada.jpg" alt="Portada Dashboard Power BI — ERP/CRM Consumo RD 360°" width="100%" />

</div>

---

## 🎯 Visión Ejecutiva del Proyecto

**ERP / CRM Consumo & Perecederos RD 360°** es una solución analítica integral diseñada para empresas de **distribución masiva, alimentos y productos perecederos en República Dominicana** (moneda `RD$`, cobertura de las **32 provincias**, control FEFO de frescura y cumplimiento fiscal **DGII e-CF Ley 32-23**).

El proyecto cubre la arquitectura completa de Business Intelligence:
1. **🗄️ Data Warehouse en SQL Server:** Scripts SQL puros de DDL, llaves foráneas, vistas analíticas y auditoría QA (`sql_server/`).
2. **🧠 Modelo Semántico Power BI (TMDL):** Esquema en Estrella (Kimball) con **22 tablas** (10 Dimensiones, 10 Hechos, 1 Agregada, 1 Tabla de Medidas) y **40 relaciones activas**.
3. **📊 Reporte Ejecutivo Modular (PBIR):** **9 páginas ejecutivas** + **6 tooltips HD**, visuales HTML/SVG personalizados, geo-mapas de República Dominicana, análisis ABC/Pareto, clustering de clientes y cuadrante de vendedores.

---

## 🏗️ Arquitectura Analítica

```mermaid
flowchart LR
    B["🗄️ SQL Server Enterprise<br/>(DDL, FK, Vistas Analíticas)"] --> D["🧠 Modelo Semántico TMDL<br/>(22 Tablas | 40 Rel. | 153 DAX)"]
    D --> E["📊 Reporte Power BI PBIR<br/>(9 Páginas + 6 Tooltips HD)"]
```

---

## 🕸️ Modelo Semántico y Relaciones (22 Tablas • 40 Relaciones)

<p align="center">
  <img src="docs/screenshots/modelo_estrella_relaciones.jpg" alt="Diagrama del Modelo Semántico en Power BI — Esquema en Estrella" width="100%" />
</p>

- **Dimensiones (10):** `Dim_Calendario`, `Dim_Campanas_Marketing`, `Dim_Choferes`, `Dim_Clientes`, `Dim_Empleados_RRHH`, `Dim_Flota_Vehiculos`, `Dim_Geografia_RD`, `Dim_Productos`, `Dim_Supervisores`, `Dim_Vendedores`.
- **Tablas de Hechos (10):** `Fact_Entregas_Logistica`, `Fact_Gestion_Almacen`, `Fact_Gestion_Cobros`, `Fact_Marketing_Inversion`, `Fact_Metas_Comerciales`, `Fact_Nomina_RRHH`, `Fact_Pedidos`, `Fact_Produccion`, `Fact_Ventas`, `Fact_Visitas_Preventa`.
- **Agregadas y Soporte (2):** `Agg_Resumen_Inventario`, `_Medidas`.

### 📖 Explicación del Diagrama y Flujo de Relaciones (Arquitectura Kimball)
1. **Esquema en Estrella / Constelación de Hechos:** Las **10 tablas de dimensiones** rodean y filtran de forma unidireccional (`1 → *`, *One-to-Many*) a las **10 tablas de hechos**. No existen relaciones directas entre tablas de hechos, eliminando ambigüedades y filtros circulares.
2. **Ejes Maestros de Filtrado Cruzado (Conformed Dimensions):**
   - `Dim_Calendario` sincroniza en tiempo real Ventas, Metas, Pedidos, Visitas GPS, Entregas, Producción, Inventario, Cobros, Marketing y Nómina para comparativas YoY/SPLY.
   - `Dim_Geografia_RD` unifica las **32 provincias y 4 macro-regiones** de República Dominicana en todos los módulos comerciales, logísticos y de cobranza.
   - `Dim_Productos` y `Dim_Clientes` permiten cruzar rentabilidad comercial (`Fact_Ventas`) contra quiebres de pedidos (`Fact_Pedidos`), frescura FEFO (`Fact_Gestion_Almacen`) y morosidad (`Fact_Gestion_Cobros`).
3. **Capa Agregada (`Agg_Resumen_Inventario`):** Pre-calcula indicadores de stock, rotación anual y días de inventario (DOH) vinculados a `Dim_Productos` para responder en milisegundos sin penalizar el rendimiento del reporte.

<details>
<summary><strong>🗺️ Ver Diagrama ER Interactivo (Mermaid) — 40 Relaciones</strong></summary>

```mermaid
erDiagram
    Fact_Ventas }o--|| Dim_Calendario : "Fecha"
    Fact_Pedidos }o--|| Dim_Calendario : "Fecha_Pedido"
    Fact_Visitas_Preventa }o--|| Dim_Calendario : "Fecha_Visita"
    Fact_Entregas_Logistica }o--|| Dim_Calendario : "Fecha_Despacho"
    Fact_Produccion }o--|| Dim_Calendario : "Fecha_Orden"
    Fact_Gestion_Almacen }o--|| Dim_Calendario : "Fecha_Movimiento"
    Fact_Gestion_Cobros }o--|| Dim_Calendario : "Fecha_Emision"
    Fact_Metas_Comerciales }o--|| Dim_Calendario : "Fecha_Mes"
    Fact_Nomina_RRHH }o--|| Dim_Calendario : "Fecha_Mes"
    Fact_Marketing_Inversion }o--|| Dim_Calendario : "Fecha_Mes"
    Fact_Ventas }o--|| Dim_Productos : "Codigo_Producto"
    Fact_Pedidos }o--|| Dim_Productos : "Codigo_Producto"
    Fact_Produccion }o--|| Dim_Productos : "Codigo_Producto"
    Fact_Gestion_Almacen }o--|| Dim_Productos : "Codigo_Producto"
    Agg_Resumen_Inventario }o--|| Dim_Productos : "Codigo_Producto"
    Fact_Ventas }o--|| Dim_Clientes : "Codigo_Cliente"
    Fact_Pedidos }o--|| Dim_Clientes : "Codigo_Cliente"
    Fact_Visitas_Preventa }o--|| Dim_Clientes : "Codigo_Cliente"
    Fact_Entregas_Logistica }o--|| Dim_Clientes : "Codigo_Cliente"
    Fact_Gestion_Cobros }o--|| Dim_Clientes : "Codigo_Cliente"
    Fact_Ventas }o--|| Dim_Vendedores : "Codigo_Vendedor"
    Fact_Pedidos }o--|| Dim_Vendedores : "Codigo_Vendedor"
    Fact_Visitas_Preventa }o--|| Dim_Vendedores : "Codigo_Vendedor"
    Fact_Gestion_Cobros }o--|| Dim_Vendedores : "Codigo_Vendedor"
    Fact_Metas_Comerciales }o--|| Dim_Vendedores : "Codigo_Vendedor"
    Fact_Ventas }o--|| Dim_Supervisores : "Codigo_Supervisor"
    Fact_Pedidos }o--|| Dim_Supervisores : "Codigo_Supervisor"
    Fact_Visitas_Preventa }o--|| Dim_Supervisores : "Codigo_Supervisor"
    Fact_Metas_Comerciales }o--|| Dim_Supervisores : "Codigo_Supervisor"
    Fact_Ventas }o--|| Dim_Geografia_RD : "Codigo_Provincia"
    Fact_Pedidos }o--|| Dim_Geografia_RD : "Codigo_Provincia"
    Fact_Visitas_Preventa }o--|| Dim_Geografia_RD : "Codigo_Provincia"
    Fact_Entregas_Logistica }o--|| Dim_Geografia_RD : "Codigo_Provincia"
    Fact_Gestion_Cobros }o--|| Dim_Geografia_RD : "Codigo_Provincia"
    Fact_Ventas }o--|| Dim_Campanas_Marketing : "Codigo_Campana"
    Fact_Pedidos }o--|| Dim_Campanas_Marketing : "Codigo_Campana"
    Fact_Marketing_Inversion }o--|| Dim_Campanas_Marketing : "Codigo_Campana"
    Fact_Entregas_Logistica }o--|| Dim_Choferes : "Codigo_Chofer"
    Fact_Entregas_Logistica }o--|| Dim_Flota_Vehiculos : "Codigo_Vehiculo"
    Fact_Nomina_RRHH }o--|| Dim_Empleados_RRHH : "Codigo_Empleado"
```

</details>

<details>
<summary><strong>📋 Ver Matriz Completa de las 40 Relaciones TMDL</strong></summary>

| # | Tabla Origen (Hecho) | Columna Origen | Tabla Destino (Dimensión) | Columna Destino | Estado | Dirección |
|---|---|---|---|---|---|---|
| 1 | `Fact_Ventas` | `Fecha` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 2 | `Fact_Pedidos` | `Fecha_Pedido` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 3 | `Fact_Visitas_Preventa` | `Fecha_Visita` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 4 | `Fact_Entregas_Logistica` | `Fecha_Despacho` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 5 | `Fact_Produccion` | `Fecha_Orden` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 6 | `Fact_Gestion_Almacen` | `Fecha_Movimiento` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 7 | `Fact_Gestion_Cobros` | `Fecha_Emision` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 8 | `Fact_Metas_Comerciales` | `Fecha_Mes` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 9 | `Fact_Nomina_RRHH` | `Fecha_Mes` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 10 | `Fact_Marketing_Inversion` | `Fecha_Mes` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 11 | `Fact_Ventas` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 12 | `Fact_Pedidos` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 13 | `Fact_Produccion` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 14 | `Fact_Gestion_Almacen` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 15 | `Agg_Resumen_Inventario` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 16 | `Fact_Ventas` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 17 | `Fact_Pedidos` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 18 | `Fact_Visitas_Preventa` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 19 | `Fact_Entregas_Logistica` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 20 | `Fact_Gestion_Cobros` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 21 | `Fact_Ventas` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 22 | `Fact_Pedidos` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 23 | `Fact_Visitas_Preventa` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 24 | `Fact_Gestion_Cobros` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 25 | `Fact_Metas_Comerciales` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 26 | `Fact_Ventas` | `Codigo_Supervisor` | `Dim_Supervisores` | `Codigo_Supervisor` | ✅ Activa | `oneDirection` |
| 27 | `Fact_Pedidos` | `Codigo_Supervisor` | `Dim_Supervisores` | `Codigo_Supervisor` | ✅ Activa | `oneDirection` |
| 28 | `Fact_Visitas_Preventa` | `Codigo_Supervisor` | `Dim_Supervisores` | `Codigo_Supervisor` | ✅ Activa | `oneDirection` |
| 29 | `Fact_Metas_Comerciales` | `Codigo_Supervisor` | `Dim_Supervisores` | `Codigo_Supervisor` | ✅ Activa | `oneDirection` |
| 30 | `Fact_Ventas` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 31 | `Fact_Pedidos` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 32 | `Fact_Visitas_Preventa` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 33 | `Fact_Entregas_Logistica` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 34 | `Fact_Gestion_Cobros` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 35 | `Fact_Ventas` | `Codigo_Campana` | `Dim_Campanas_Marketing` | `Codigo_Campana` | ✅ Activa | `oneDirection` |
| 36 | `Fact_Pedidos` | `Codigo_Campana` | `Dim_Campanas_Marketing` | `Codigo_Campana` | ✅ Activa | `oneDirection` |
| 37 | `Fact_Marketing_Inversion` | `Codigo_Campana` | `Dim_Campanas_Marketing` | `Codigo_Campana` | ✅ Activa | `oneDirection` |
| 38 | `Fact_Entregas_Logistica` | `Codigo_Chofer` | `Dim_Choferes` | `Codigo_Chofer` | ✅ Activa | `oneDirection` |
| 39 | `Fact_Entregas_Logistica` | `Codigo_Vehiculo` | `Dim_Flota_Vehiculos` | `Codigo_Vehiculo` | ✅ Activa | `oneDirection` |
| 40 | `Fact_Nomina_RRHH` | `Codigo_Empleado` | `Dim_Empleados_RRHH` | `Codigo_Empleado` | ✅ Activa | `oneDirection` |

</details>

---

## 📊 Catálogo de Páginas del Dashboard (15 Vistas)

### Páginas Ejecutivas (9)
| # | Página | Enfoque Analítico Principal | Visuales |
|---|---|---|---|
| `00` | **🏠 00. Portada** | Navegación ejecutiva, KPIs globales, branding corporativo y accesos directos | 11 |
| `01` | **📊 01. Ejecutivo & Ventas** | Ventas Netas vs Meta, Margen Bruto, Mix de Categorías, Top Provincias y Productos ABC | 16 |
| `02` | **🛰️ 02. CRM Preventa & GPS** | Efectividad de vendedores, visitas preventa GPS, pedidos vs facturación y flota de choferes | 16 |
| `03` | **🏭 03. Supply Chain & CxC** | Control FEFO (perecederos), producción, estado de stock y aging de Cuentas por Cobrar | 16 |
| `04` | **🧠 04. Finanzas, ML & OKRs** | Rentabilidad neta, nómina por departamento, ROI de marketing y semáforos OKR | 13 |
| `05` | **🏛️ 05. Acerca del Autor** | Ficha técnica de autoría, stack tecnológico y gobernanza BI | 3 |
| `06` | **🗺️ 06. Geo-Mapas & Cruces** | Distribución geográfica en República Dominicana (32 provincias) y cruces multidimensionales | 15 |
| `07` | **🔬 07. Heatmap & Clusters** | Segmentación de clientes (Scatter/Clusters), comportamiento de pagos y mapas de calor | 15 |
| `08` | **🎯 08. Cuadrante Vendedores** | Matriz de desempeño comercial (Volumen vs Rentabilidad/Cumplimiento) por año | 15 |

### Tooltips HD Personalizados (6)
- `🚛 Tooltip Chofer HD` • `🏢 Tooltip Cliente HD` • `📦 Tooltip Producto HD` • `📋 Tooltip Resumen Ejecutivo` • `📦 Tooltip Top 10 Productos` • `💼 Tooltip Vendedor HD`

---

## 📸 Galería Visual del Dashboard (Capturas Reales HD)

| 📊 01. Ejecutivo & Ventas | 🛰️ 02. CRM Preventa & GPS |
|---|---|
| ![Ejecutivo & Ventas](docs/screenshots/01_ejecutivo_ventas.png) | ![CRM Preventa & GPS](docs/screenshots/02_crm_preventa_gps.png) |

| 🏭 03. Supply Chain, FEFO & CxC | 🧠 04. Finanzas, ML & OKRs |
|---|---|
| ![Supply Chain & CxC](docs/screenshots/03_supply_chain_cxc.png) | ![Finanzas, ML & OKRs](docs/screenshots/04_finanzas_ml_okrs.png) |

| 🗺️ 06. Geo-Mapas & Cruces RD (32 Prov.) | 🔬 07. Heatmap & Clusters |
|---|---|
| ![Geo-Mapas RD](docs/screenshots/06_geomapas_cruces.png) | ![Heatmap & Clusters](docs/screenshots/07_heatmap_clusters.png) |

| 🎯 08. Cuadrante de Vendedores | 🕸️ Modelo Semántico (22 Tablas • 40 Rel.) |
|---|---|
| ![Cuadrante Vendedores](docs/screenshots/08_cuadrante_vendedores.png) | ![Modelo Semántico Power BI](docs/screenshots/modelo_estrella_relaciones.jpg) |

---

## 📐 Manual Completo de Medidas DAX (153 Medidas)

> **Total de medidas documentadas:** `153` medidas organizadas en `9` carpetas funcionales, extraídas directamente de `_Medidas.tmdl` con su **explicación funcional, formato y fórmula DAX completa** (100% visibles).

### 💰 01. Ventas y Rentabilidad (18 medidas)

#### 🔹 `Ventas Netas` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Ventas Netas'.
```dax
Ventas Netas =
COALESCE(SUM(Fact_Ventas[Subtotal_Neto]), 0)
```

#### 🔹 `Ventas Netas SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Ventas Netas' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Ventas Netas SPLY =
COALESCE(CALCULATE([Ventas Netas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Var % Ventas YoY` • **Formato:** `+0.0%;-0.0%;0.0%`
- **Explicación:** Mide la variación interanual o brecha comparativa de 'Var % Ventas YoY' frente al período anterior o meta.
```dax
Var % Ventas YoY =
DIVIDE([Ventas Netas] - [Ventas Netas SPLY], [Ventas Netas SPLY], 0)
```

#### 🔹 `Total Facturado c/ITBIS` • **Formato:** `#,##0`
- **Explicación:** Control del embudo comercial entre cantidades pedidas, facturadas y brechas de cumplimiento.
```dax
Total Facturado c/ITBIS =
COALESCE(SUM(Fact_Ventas[Total_Neto]), 0)
```

#### 🔹 `ITBIS Recaudado` • **Formato:** `#,##0`
- **Explicación:** Métrica fiscal alineada a la normativa DGII de República Dominicana (ITBIS / e-CF).
```dax
ITBIS Recaudado =
COALESCE(SUM(Fact_Ventas[ITBIS_Neto]), 0)
```

#### 🔹 `Descuentos Comerciales` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Descuentos Comerciales'.
```dax
Descuentos Comerciales =
COALESCE(SUM(Fact_Ventas[Descuento_Monto]), 0)
```

#### 🔹 `Costo Ventas` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Costo Ventas'.
```dax
Costo Ventas =
COALESCE(SUM(Fact_Ventas[Costo_Neto]), 0)
```

#### 🔹 `Costo Ventas SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Costo Ventas' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Costo Ventas SPLY =
COALESCE(CALCULATE([Costo Ventas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Var % Costos YoY` • **Formato:** `+0.0%;-0.0%;0.0%`
- **Explicación:** Mide la variación interanual o brecha comparativa de 'Var % Costos YoY' frente al período anterior o meta.
```dax
Var % Costos YoY =
DIVIDE([Costo Ventas] - [Costo Ventas SPLY], [Costo Ventas SPLY], 0)
```

#### 🔹 `Margen Bruto` • **Formato:** `#,##0`
- **Explicación:** Utilidad bruta o contribución generada tras descontar el costo de ventas.
```dax
Margen Bruto =
COALESCE(SUM(Fact_Ventas[Margen_Neto]), 0)
```

#### 🔹 `Margen Bruto SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Margen Bruto' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Margen Bruto SPLY =
COALESCE(CALCULATE([Margen Bruto], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Var % Margen YoY` • **Formato:** `+0.0%;-0.0%;0.0%`
- **Explicación:** Mide la variación interanual o brecha comparativa de 'Var % Margen YoY' frente al período anterior o meta.
```dax
Var % Margen YoY =
DIVIDE([Margen Bruto] - [Margen Bruto SPLY], [Margen Bruto SPLY], 0)
```

#### 🔹 `% Margen` • **Formato:** `0.0%`
- **Explicación:** Porcentaje de rentabilidad sobre las ventas netas (Margen / Ventas Netas).
```dax
% Margen =
DIVIDE([Margen Bruto], [Ventas Netas], 0)
```

#### 🔹 `% Margen SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% Margen' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Margen SPLY =
COALESCE(CALCULATE([% Margen], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Unidades Vendidas` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Unidades Vendidas'.
```dax
Unidades Vendidas =
COALESCE(SUM(Fact_Ventas[Cantidad]), 0)
```

#### 🔹 `Unidades Vendidas SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Unidades Vendidas' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Unidades Vendidas SPLY =
COALESCE(CALCULATE([Unidades Vendidas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Total Facturas` • **Formato:** `#,##0`
- **Explicación:** Control del embudo comercial entre cantidades pedidas, facturadas y brechas de cumplimiento.
```dax
Total Facturas =
COALESCE(DISTINCTCOUNT(Fact_Ventas[ID_Venta]), 0)
```

#### 🔹 `Ticket Promedio` • **Formato:** `#,##0`
- **Explicación:** Valor promedio por transacción, cliente o unidad analizada.
```dax
Ticket Promedio =
DIVIDE([Ventas Netas], [Total Facturas], 0)
```

### 🎯 02. Metas, Pedidos y OKRs (11 medidas)

#### 🔹 `Meta Comercial` • **Formato:** `#,##0`
- **Explicación:** Consolida el objetivo comercial o presupuestario definido en Fact_Metas_Comerciales.
```dax
Meta Comercial =
VAR _geoFiltered = ISFILTERED(Dim_Geografia_RD) || ISFILTERED(Dim_Clientes) || ISFILTERED(Dim_Productos)
VAR _metaRaw = COALESCE(SUM(Fact_Metas_Comerciales[Meta_Venta_Neta]), 0)
VAR _metaAsignada =
    SUMX(
        VALUES(Dim_Vendedores[Codigo_Vendedor]),
        VAR _vCtx = [Ventas Netas]
        VAR _vTot =
            CALCULATE(
                [Ventas Netas],
                REMOVEFILTERS(Dim_Geografia_RD),
                REMOVEFILTERS(Dim_Clientes),
                REMOVEFILTERS(Dim_Productos)
            )
        VAR _mVen = COALESCE(CALCULATE(SUM(Fact_Metas_Comerciales[Meta_Venta_Neta])), 0)
        RETURN
            IF(_vCtx > 0 && _vTot > 0, _mVen * DIVIDE(_vCtx, _vTot, 0), 0)
    )
RETURN
    COALESCE(IF(_geoFiltered, _metaAsignada, _metaRaw), 0)
```

#### 🔹 `Meta Comercial SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Meta Comercial' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Meta Comercial SPLY =
COALESCE(CALCULATE([Meta Comercial], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `% Cumplimiento Meta` • **Formato:** `0.0%`
- **Explicación:** Evalúa el porcentaje de logro real frente a la meta comercial presupuestada.
```dax
% Cumplimiento Meta =
DIVIDE([Ventas Netas], [Meta Comercial], 0)
```

#### 🔹 `% Cumplimiento Meta SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% Cumplimiento Meta' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Cumplimiento Meta SPLY =
COALESCE(CALCULATE([% Cumplimiento Meta], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Unidades Pedidas` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Unidades Pedidas'.
```dax
Unidades Pedidas =
COALESCE(SUM(Fact_Pedidos[Cantidad_Pedida]), 0)
```

#### 🔹 `Unidades Facturadas Pedido` • **Formato:** `#,##0`
- **Explicación:** Control del embudo comercial entre cantidades pedidas, facturadas y brechas de cumplimiento.
```dax
Unidades Facturadas Pedido =
COALESCE(SUM(Fact_Pedidos[Cantidad_Facturada]), 0)
```

#### 🔹 `% Cumplimiento Pedido-Factura` • **Formato:** `0.0%`
- **Explicación:** Control del embudo comercial entre cantidades pedidas, facturadas y brechas de cumplimiento.
```dax
% Cumplimiento Pedido-Factura =
DIVIDE([Unidades Facturadas Pedido], [Unidades Pedidas], 0)
```

#### 🔹 `% Cumplimiento Pedido-Factura SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% Cumplimiento Pedido-Factura' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Cumplimiento Pedido-Factura SPLY =
COALESCE(CALCULATE([% Cumplimiento Pedido-Factura], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Unidades Quiebre` • **Formato:** `#,##0`
- **Explicación:** Control del embudo comercial entre cantidades pedidas, facturadas y brechas de cumplimiento.
```dax
Unidades Quiebre =
COALESCE(CALCULATE(SUMX(Fact_Pedidos, MAX(0, Fact_Pedidos[Cantidad_Pedida] - Fact_Pedidos[Cantidad_Facturada]))), 0)
```

#### 🔹 `Unidades Upselling` • **Formato:** `#,##0`
- **Explicación:** Control del embudo comercial entre cantidades pedidas, facturadas y brechas de cumplimiento.
```dax
Unidades Upselling =
COALESCE(CALCULATE(SUMX(Fact_Pedidos, MAX(0, Fact_Pedidos[Cantidad_Facturada] - Fact_Pedidos[Cantidad_Pedida]))), 0)
```

#### 🔹 `Fill Rate Estricto` • **Formato:** `0.0%`
- **Explicación:** Ratio o porcentaje calculado de forma segura (DIVIDE) para 'Fill Rate Estricto'.
```dax
Fill Rate Estricto =
DIVIDE([Unidades Pedidas] - [Unidades Quiebre], [Unidades Pedidas], 0)
```

### 🛰️ 03. CRM Preventa y GPS (11 medidas)

#### 🔹 `Total Visitas` • **Formato:** `#,##0`
- **Explicación:** Métrica analítica de la carpeta '03. CRM Preventa y GPS' para soporte de decisiones ejecutivas.
```dax
Total Visitas =
COALESCE(COUNTROWS(Fact_Visitas_Preventa), 0)
```

#### 🔹 `Total Visitas SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Total Visitas' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Total Visitas SPLY =
COALESCE(CALCULATE([Total Visitas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Visitas con Pedido` • **Formato:** `#,##0`
- **Explicación:** Control del embudo comercial entre cantidades pedidas, facturadas y brechas de cumplimiento.
```dax
Visitas con Pedido =
COALESCE(CALCULATE(COUNTROWS(Fact_Visitas_Preventa), Fact_Visitas_Preventa[Genero_Pedido] = "Sí"), 0)
```

#### 🔹 `% Efectividad Visitas` • **Formato:** `0.0%`
- **Explicación:** Ratio o porcentaje calculado de forma segura (DIVIDE) para '% Efectividad Visitas'.
```dax
% Efectividad Visitas =
DIVIDE([Visitas con Pedido], [Total Visitas], 0)
```

#### 🔹 `% Efectividad Visitas SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% Efectividad Visitas' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Efectividad Visitas SPLY =
COALESCE(CALCULATE([% Efectividad Visitas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Visitas Presenciales GPS` • **Formato:** `#,##0`
- **Explicación:** Indicador de verificación georreferenciada GPS para auditar visitas presenciales o entregas en sitio.
```dax
Visitas Presenciales GPS =
COALESCE(CALCULATE(COUNTROWS(Fact_Visitas_Preventa), Fact_Visitas_Preventa[Canal_Gestion] = "Visita Presencial Verificada"), 0)
```

#### 🔹 `% Visitas Presenciales GPS` • **Formato:** `0.0%`
- **Explicación:** Indicador de verificación georreferenciada GPS para auditar visitas presenciales o entregas en sitio.
```dax
% Visitas Presenciales GPS =
DIVIDE([Visitas Presenciales GPS], [Total Visitas], 0)
```

#### 🔹 `% Visitas Presenciales GPS SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% Visitas Presenciales GPS' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Visitas Presenciales GPS SPLY =
COALESCE(CALCULATE([% Visitas Presenciales GPS], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Visitas Remotas Alerta` • **Formato:** `#,##0`
- **Explicación:** Indicador condicional tipo semáforo para alertas ejecutivas y seguimiento de OKRs.
```dax
Visitas Remotas Alerta =
COALESCE(CALCULATE(COUNTROWS(Fact_Visitas_Preventa), Fact_Visitas_Preventa[Canal_Gestion] = "Gestión Remota / Llamada"), 0)
```

#### 🔹 `Distancia GPS Prom Visita (m)` • **Formato:** `#,##0.0`
- **Explicación:** Indicador de verificación georreferenciada GPS para auditar visitas presenciales o entregas en sitio.
```dax
Distancia GPS Prom Visita (m) =
COALESCE(AVERAGE(Fact_Visitas_Preventa[Distancia_GPS_Metros]), 0)
```

#### 🔹 `Ventas por Visita` • **Formato:** `#,##0`
- **Explicación:** Ratio o porcentaje calculado de forma segura (DIVIDE) para 'Ventas por Visita'.
```dax
Ventas por Visita =
DIVIDE([Ventas Netas], [Total Visitas], 0)
```

### 🚛 04. Logística y Flota GPS (14 medidas)

#### 🔹 `Total Despachos` • **Formato:** `#,##0`
- **Explicación:** Indicador operativo de logística, despachos, eficiencia de flota y costos de distribución.
```dax
Total Despachos =
COALESCE(COUNTROWS(Fact_Entregas_Logistica), 0)
```

#### 🔹 `Despachos Evaluados` • **Formato:** `#,##0`
- **Explicación:** Indicador operativo de logística, despachos, eficiencia de flota y costos de distribución.
```dax
Despachos Evaluados =
COALESCE(CALCULATE(COUNTROWS(Fact_Entregas_Logistica), Fact_Entregas_Logistica[OTIF] IN {"Sí", "No"}), 0)
```

#### 🔹 `Entregas OTIF` • **Formato:** `#,##0`
- **Explicación:** Porcentaje de entregas On-Time In-Full (entregadas a tiempo y completas según estándar logístico).
```dax
Entregas OTIF =
COALESCE(CALCULATE(COUNTROWS(Fact_Entregas_Logistica), Fact_Entregas_Logistica[OTIF] = "Sí"), 0)
```

#### 🔹 `% OTIF Entregas` • **Formato:** `0.0%`
- **Explicación:** Porcentaje de entregas On-Time In-Full (entregadas a tiempo y completas según estándar logístico).
```dax
% OTIF Entregas =
DIVIDE([Entregas OTIF], [Despachos Evaluados], 0)
```

#### 🔹 `% OTIF Entregas SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% OTIF Entregas' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% OTIF Entregas SPLY =
COALESCE(CALCULATE([% OTIF Entregas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Entregas GPS Verificadas` • **Formato:** `#,##0`
- **Explicación:** Indicador de verificación georreferenciada GPS para auditar visitas presenciales o entregas en sitio.
```dax
Entregas GPS Verificadas =
COALESCE(CALCULATE(COUNTROWS(Fact_Entregas_Logistica), Fact_Entregas_Logistica[Verificacion_GPS_Entrega] = "Entrega Presencial Verificada"), 0)
```

#### 🔹 `% Entregas GPS Verificadas` • **Formato:** `0.0%`
- **Explicación:** Indicador de verificación georreferenciada GPS para auditar visitas presenciales o entregas en sitio.
```dax
% Entregas GPS Verificadas =
DIVIDE([Entregas GPS Verificadas], [Total Despachos], 0)
```

#### 🔹 `% Entregas GPS Verificadas SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% Entregas GPS Verificadas' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Entregas GPS Verificadas SPLY =
COALESCE(CALCULATE([% Entregas GPS Verificadas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Desviacion GPS Entrega (m)` • **Formato:** `#,##0.0`
- **Explicación:** Indicador de verificación georreferenciada GPS para auditar visitas presenciales o entregas en sitio.
```dax
Desviacion GPS Entrega (m) =
COALESCE(AVERAGE(Fact_Entregas_Logistica[Desviacion_GPS_Metros]), 0)
```

#### 🔹 `Costo Logistico Total` • **Formato:** `#,##0`
- **Explicación:** Indicador operativo de logística, despachos, eficiencia de flota y costos de distribución.
```dax
Costo Logistico Total =
COALESCE(SUM(Fact_Entregas_Logistica[Costo_Flete_Total_RD]), 0)
```

#### 🔹 `Costo Logistico SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Costo Logistico' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Costo Logistico SPLY =
COALESCE(CALCULATE([Costo Logistico Total], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `% Costo Logistico s/Venta` • **Formato:** `0.0%`
- **Explicación:** Indicador operativo de logística, despachos, eficiencia de flota y costos de distribución.
```dax
% Costo Logistico s/Venta =
DIVIDE([Costo Logistico Total], [Ventas Netas], 0)
```

#### 🔹 `Km Recorridos CEDIS` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Km Recorridos CEDIS'.
```dax
Km Recorridos CEDIS =
COALESCE(SUM(Fact_Entregas_Logistica[Distancia_CEDIS_Km]), 0)
```

#### 🔹 `Peso Despachado Ton` • **Formato:** `#,##0.0`
- **Explicación:** Ratio o porcentaje calculado de forma segura (DIVIDE) para 'Peso Despachado Ton'.
```dax
Peso Despachado Ton =
DIVIDE(COALESCE(SUM(Fact_Entregas_Logistica[Peso_Despachado_Kg]), 0), 1000, 0)
```

### 🏭 05. Producción, FEFO y CxC (21 medidas)

#### 🔹 `Unidades Planificadas Prod` • **Formato:** `#,##0`
- **Explicación:** Métrica de cumplimiento y costos de órdenes de producción en planta.
```dax
Unidades Planificadas Prod =
COALESCE(SUM(Fact_Produccion[Cantidad_Planificada]), 0)
```

#### 🔹 `Unidades Producidas` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Unidades Producidas'.
```dax
Unidades Producidas =
COALESCE(SUM(Fact_Produccion[Cantidad_Producida]), 0)
```

#### 🔹 `% Cumplimiento Produccion` • **Formato:** `0.0%`
- **Explicación:** Métrica de cumplimiento y costos de órdenes de producción en planta.
```dax
% Cumplimiento Produccion =
DIVIDE([Unidades Producidas], [Unidades Planificadas Prod], 0)
```

#### 🔹 `% Cumplimiento Produccion SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% Cumplimiento Produccion' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Cumplimiento Produccion SPLY =
COALESCE(CALCULATE([% Cumplimiento Produccion], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Horas Parada Planta` • **Formato:** `#,##0.0`
- **Explicación:** Métrica de cumplimiento y costos de órdenes de producción en planta.
```dax
Horas Parada Planta =
COALESCE(SUM(Fact_Produccion[Horas_Parada_Maquina]), 0)
```

#### 🔹 `Stock Final Unidades` • **Formato:** `#,##0`
- **Explicación:** Indicador de salud de inventario, rotación anual y días de inventario disponible (DOH).
```dax
Stock Final Unidades =
COALESCE(SUM(Agg_Resumen_Inventario[Inventario_Final]), 0)
```

#### 🔹 `Valor Inventario Costo` • **Formato:** `#,##0`
- **Explicación:** Indicador de salud de inventario, rotación anual y días de inventario disponible (DOH).
```dax
Valor Inventario Costo =
COALESCE(SUM(Agg_Resumen_Inventario[Costo_Inventario_Final]), 0)
```

#### 🔹 `Costo Merma Vencimiento` • **Formato:** `#,##0`
- **Explicación:** Control de frescura FEFO (First Expired, First Out) y merma de inventario perecedero.
```dax
Costo Merma Vencimiento =
COALESCE(CALCULATE(SUM(Fact_Gestion_Almacen[Costo_Movimiento]), Fact_Gestion_Almacen[Tipo_Movimiento] = "Baja por Vencimiento"), 0)
```

#### 🔹 `Costo Merma SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Costo Merma' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Costo Merma SPLY =
COALESCE(CALCULATE([Costo Merma Vencimiento], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Unidades Merma` • **Formato:** `#,##0`
- **Explicación:** Control de frescura FEFO (First Expired, First Out) y merma de inventario perecedero.
```dax
Unidades Merma =
COALESCE(CALCULATE(SUM(Fact_Gestion_Almacen[Cantidad_Salida]), Fact_Gestion_Almacen[Tipo_Movimiento] = "Baja por Vencimiento"), 0)
```

#### 🔹 `Unidades Entradas Almacen` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Unidades Entradas Almacen'.
```dax
Unidades Entradas Almacen =
COALESCE(SUM(Fact_Gestion_Almacen[Cantidad_Entrada]), 0)
```

#### 🔹 `% Tasa Merma` • **Formato:** `0.00%`
- **Explicación:** Control de frescura FEFO (First Expired, First Out) y merma de inventario perecedero.
```dax
% Tasa Merma =
DIVIDE([Unidades Merma], [Unidades Entradas Almacen], 0)
```

#### 🔹 `% Tasa Merma SPLY` • **Formato:** `0.00%`
- **Explicación:** Calcula el valor de '% Tasa Merma' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Tasa Merma SPLY =
COALESCE(CALCULATE([% Tasa Merma], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `SKUs Criticos o Agotados` • **Formato:** `#,##0`
- **Explicación:** Métrica analítica de la carpeta '05. Producción, FEFO y CxC' para soporte de decisiones ejecutivas.
```dax
SKUs Criticos o Agotados =
COALESCE(CALCULATE(COUNTROWS(Agg_Resumen_Inventario), Agg_Resumen_Inventario[Status_Stock_Cierre] IN {"Agotado", "Stock Crítico / Reorden"}), 0)
```

#### 🔹 `Cartera Pendiente CxC` • **Formato:** `#,##0`
- **Explicación:** Métrica de gestión de Cuentas por Cobrar (CxC), recuperación de cartera o exposición en mora.
```dax
Cartera Pendiente CxC =
COALESCE(SUM(Fact_Gestion_Cobros[Saldo_Pendiente]), 0)
```

#### 🔹 `Cartera Pendiente SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Cartera Pendiente' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Cartera Pendiente SPLY =
COALESCE(CALCULATE([Cartera Pendiente CxC], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Cartera en Mora` • **Formato:** `#,##0`
- **Explicación:** Métrica de gestión de Cuentas por Cobrar (CxC), recuperación de cartera o exposición en mora.
```dax
Cartera en Mora =
COALESCE(CALCULATE(SUM(Fact_Gestion_Cobros[Saldo_Pendiente]), Fact_Gestion_Cobros[Dias_Mora] > 0), 0)
```

#### 🔹 `Monto Cobrado CxC` • **Formato:** `#,##0`
- **Explicación:** Métrica de gestión de Cuentas por Cobrar (CxC), recuperación de cartera o exposición en mora.
```dax
Monto Cobrado CxC =
COALESCE(SUM(Fact_Gestion_Cobros[Monto_Cobrado]), 0)
```

#### 🔹 `% Morosidad Cartera` • **Formato:** `0.0%`
- **Explicación:** Métrica de gestión de Cuentas por Cobrar (CxC), recuperación de cartera o exposición en mora.
```dax
% Morosidad Cartera =
DIVIDE([Cartera en Mora], [Cartera Pendiente CxC], 0)
```

#### 🔹 `% Recuperacion Cartera` • **Formato:** `0.0%`
- **Explicación:** Métrica de gestión de Cuentas por Cobrar (CxC), recuperación de cartera o exposición en mora.
```dax
% Recuperacion Cartera =
DIVIDE([Monto Cobrado CxC], COALESCE(SUM(Fact_Gestion_Cobros[Total_Neto_Facturado]), 0), 0)
```

#### 🔹 `Documentos CxC Periodo` • **Formato:** `#,##0`
- **Explicación:** Métrica de gestión de Cuentas por Cobrar (CxC), recuperación de cartera o exposición en mora.
```dax
Documentos CxC Periodo =
COALESCE(COUNTROWS(Fact_Gestion_Cobros), 0)
```

### 🧠 06. Finanzas, RRHH, ROI y OKRs (18 medidas)

#### 🔹 `Costo Nomina Empresa` • **Formato:** `#,##0`
- **Explicación:** Indicador de costos laborales, nómina y estructura de Recursos Humanos (TSS/AFP/SFS).
```dax
Costo Nomina Empresa =
COALESCE(SUM(Fact_Nomina_RRHH[Costo_Total_Empresa_RD]), 0)
```

#### 🔹 `Costo Nomina SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Costo Nomina' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Costo Nomina SPLY =
COALESCE(CALCULATE([Costo Nomina Empresa], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Total Comisiones` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Total Comisiones'.
```dax
Total Comisiones =
COALESCE(SUM(Fact_Nomina_RRHH[Comisiones_RD]), 0)
```

#### 🔹 `Total Horas Extras` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Total Horas Extras'.
```dax
Total Horas Extras =
COALESCE(SUM(Fact_Nomina_RRHH[Monto_Horas_Extras_RD]), 0)
```

#### 🔹 `Total Incentivos` • **Formato:** `#,##0`
- **Explicación:** Agregación acumulada (con protección COALESCE a cero) de 'Total Incentivos'.
```dax
Total Incentivos =
COALESCE(SUM(Fact_Nomina_RRHH[Incentivos_Bonos_RD]), 0)
```

#### 🔹 `Inversion Marketing` • **Formato:** `#,##0`
- **Explicación:** Evalúa el retorno de inversión (ROI) y desempeño de las campañas de marketing.
```dax
Inversion Marketing =
COALESCE(SUM(Fact_Marketing_Inversion[Inversion_Real_RD]), 0)
```

#### 🔹 `Inversion Marketing SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'Inversion Marketing' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
Inversion Marketing SPLY =
COALESCE(CALCULATE([Inversion Marketing], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `Ventas Atribuidas Marketing` • **Formato:** `#,##0`
- **Explicación:** Evalúa el retorno de inversión (ROI) y desempeño de las campañas de marketing.
```dax
Ventas Atribuidas Marketing =
COALESCE(CALCULATE([Ventas Netas], Fact_Ventas[Codigo_Campana] <> "SIN-CAMPANA"), 0)
```

#### 🔹 `ROAS Marketing` • **Formato:** `0.0x`
- **Explicación:** Evalúa el retorno de inversión (ROI) y desempeño de las campañas de marketing.
```dax
ROAS Marketing =
DIVIDE([Ventas Atribuidas Marketing], [Inversion Marketing], 0)
```

#### 🔹 `EBITDA Operativo` • **Formato:** `#,##0`
- **Explicación:** Indicador financiero de rentabilidad operativa (EBITDA) descontando costos, gastos operativos y nómina.
```dax
EBITDA Operativo =
[Margen Bruto] - [Costo Nomina Empresa] - [Costo Logistico Total] - [Inversion Marketing] - [Costo Merma Vencimiento]
```

#### 🔹 `EBITDA Operativo SPLY` • **Formato:** `#,##0`
- **Explicación:** Calcula el valor de 'EBITDA Operativo' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
EBITDA Operativo SPLY =
COALESCE(CALCULATE([EBITDA Operativo], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `% Margen EBITDA` • **Formato:** `0.0%`
- **Explicación:** Porcentaje de rentabilidad sobre las ventas netas (Margen / Ventas Netas).
```dax
% Margen EBITDA =
DIVIDE([EBITDA Operativo], [Ventas Netas], 0)
```

#### 🔹 `% Margen EBITDA SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de '% Margen EBITDA' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
% Margen EBITDA SPLY =
COALESCE(CALCULATE([% Margen EBITDA], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `ROI Operativo %` • **Formato:** `0.0%`
- **Explicación:** Evalúa el retorno de inversión (ROI) y desempeño de las campañas de marketing.
```dax
ROI Operativo % =
DIVIDE([EBITDA Operativo], [Valor Inventario Costo] + [Cartera Pendiente CxC] + 147600000, 0)
```

#### 🔹 `ROI Operativo SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de 'ROI Operativo' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
ROI Operativo SPLY =
COALESCE(CALCULATE([ROI Operativo %], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `ROE %` • **Formato:** `0.0%`
- **Explicación:** Ratio o porcentaje calculado de forma segura (DIVIDE) para 'ROE %'.
```dax
ROE % =
DIVIDE([EBITDA Operativo], 245000000, 0)
```

#### 🔹 `ROE SPLY` • **Formato:** `0.0%`
- **Explicación:** Calcula el valor de 'ROE' en el mismo período del año anterior (SPLY) para análisis interanual.
```dax
ROE SPLY =
COALESCE(CALCULATE([ROE %], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)
```

#### 🔹 `OKR Score Global` • **Formato:** `0.0%`
- **Explicación:** Ratio o porcentaje calculado de forma segura (DIVIDE) para 'OKR Score Global'.
```dax
OKR Score Global =
VAR _okr1 = MIN(1.15, DIVIDE([% Cumplimiento Meta], 1.00, 0))
VAR _okr2 = MIN(1.15, DIVIDE([% OTIF Entregas], 0.85, 0))
VAR _okr3 = MIN(1.15, DIVIDE([% Visitas Presenciales GPS], 0.75, 0))
VAR _okr4 = MIN(1.15, DIVIDE(0.05, MAX(0.01, [% Tasa Merma]), 0))
RETURN (_okr1 * 0.35 + _okr2 * 0.25 + _okr3 * 0.20 + _okr4 * 0.20)
```

### 📊 07. ABC, Pareto, ML y Semáforos (15 medidas)

#### 🔹 `% Acumulado Pareto Producto` • **Formato:** `0.0%`
- **Explicación:** Clasificación ABC / Pareto 80-20 para priorizar productos, clientes o vendedores de mayor impacto.
```dax
% Acumulado Pareto Producto =
VAR _vActual = SUM(Fact_Ventas[Subtotal_Neto])
RETURN
IF(
    ISBLANK(_vActual) || _vActual <= 0,
    BLANK(),
    VAR _vTotal = CALCULATE(SUM(Fact_Ventas[Subtotal_Neto]), ALLSELECTED(Dim_Productos))
    VAR _tProd =
        FILTER(
            ADDCOLUMNS(
                ALLSELECTED(Dim_Productos[Codigo_Producto]),
                "@v", CALCULATE(SUM(Fact_Ventas[Subtotal_Neto]))
            ),
            [@v] > 0
        )
    VAR _vAcum = SUMX(FILTER(_tProd, [@v] >= _vActual), [@v])
    RETURN DIVIDE(_vAcum, _vTotal, 0)
)
```

#### 🔹 `Clase ABC Producto`
- **Explicación:** Clasificación ABC / Pareto 80-20 para priorizar productos, clientes o vendedores de mayor impacto.
```dax
Clase ABC Producto =
VAR _v = SUM(Fact_Ventas[Subtotal_Neto])
RETURN
IF(
    NOT ISINSCOPE(Dim_Productos[Producto]) && NOT ISINSCOPE(Dim_Productos[Codigo_Producto]),
    BLANK(),
    IF(
        ISBLANK(_v) || _v <= 0,
        BLANK(),
        VAR _p = [% Acumulado Pareto Producto]
        RETURN
        SWITCH(
            TRUE(),
            _p <= 0.80, "🟢 A - Crítico (80%)",
            _p <= 0.95, "🟡 B - Medio (15%)",
            "🔴 C - Cola Larga (5%)"
        )
    )
)
```

#### 🔹 `% Acumulado Pareto Cliente` • **Formato:** `0.0%`
- **Explicación:** Clasificación ABC / Pareto 80-20 para priorizar productos, clientes o vendedores de mayor impacto.
```dax
% Acumulado Pareto Cliente =
VAR _vActual = SUM(Fact_Ventas[Subtotal_Neto])
RETURN
IF(
    ISBLANK(_vActual) || _vActual <= 0,
    BLANK(),
    VAR _vTotal = CALCULATE(SUM(Fact_Ventas[Subtotal_Neto]), ALLSELECTED(Dim_Clientes))
    VAR _vAcum =
        IF(
            ISINSCOPE(Dim_Clientes[Cliente]) && ISINSCOPE(Dim_Clientes[Tipo_Negocio]) && ISINSCOPE(Dim_Clientes[Provincia]),
            VAR _rel3 =
                FILTER(
                    ADDCOLUMNS(
                        ALLSELECTED(
                            Dim_Clientes[Cliente],
                            Dim_Clientes[Tipo_Negocio],
                            Dim_Clientes[Provincia]
                        ),
                        "@v", CALCULATE(SUM(Fact_Ventas[Subtotal_Neto]))
                    ),
                    [@v] > 0
                )
            RETURN
            SUMX(
                WINDOW(
                    1, ABS,
                    0, REL,
                    _rel3,
                    ORDERBY([@v], DESC, Dim_Clientes[Cliente], ASC, Dim_Clientes[Tipo_Negocio], ASC, Dim_Clientes[Provincia], ASC)
                ),
                [@v]
            ),
            VAR _rel1 =
                FILTER(
                    ADDCOLUMNS(
                        ALLSELECTED(Dim_Clientes[Codigo_Cliente]),
                        "@v", CALCULATE(SUM(Fact_Ventas[Subtotal_Neto]))
                    ),
                    [@v] > 0
                )
            RETURN SUMX(FILTER(_rel1, [@v] >= _vActual), [@v])
        )
    RETURN DIVIDE(_vAcum, _vTotal, 0)
)
```

#### 🔹 `Clase ABC Cliente`
- **Explicación:** Clasificación ABC / Pareto 80-20 para priorizar productos, clientes o vendedores de mayor impacto.
```dax
Clase ABC Cliente =
VAR _v = SUM(Fact_Ventas[Subtotal_Neto])
RETURN
IF(
    NOT ISINSCOPE(Dim_Clientes[Cliente]) && NOT ISINSCOPE(Dim_Clientes[Codigo_Cliente]),
    BLANK(),
    IF(
        ISBLANK(_v) || _v <= 0,
        BLANK(),
        VAR _p = [% Acumulado Pareto Cliente]
        RETURN
        SWITCH(
            TRUE(),
            _p <= 0.80, "🟢 Clase A (Top 80%)",
            _p <= 0.95, "🟡 Clase B (15%)",
            "🔴 Clase C (5%)"
        )
    )
)
```

#### 🔹 `Cluster ML Cliente`
- **Explicación:** Segmentación analítica para ubicar clientes o vendedores en clusters/cuadrantes de desempeño.
```dax
Cluster ML Cliente =
VAR _v = SUM(Fact_Ventas[Subtotal_Neto])
RETURN
IF(
    NOT ISINSCOPE(Dim_Clientes[Cliente]) && NOT ISINSCOPE(Dim_Clientes[Codigo_Cliente]),
    BLANK(),
    IF(
        ISBLANK(_v) || _v <= 0,
        BLANK(),
        VAR _f = [Total Facturas]
        VAR _m = [% Margen]
        RETURN
        SWITCH(
            TRUE(),
            _v >= 1200000 && _f >= 4, "💎 Cluster 1: VIP Estratégico",
            _v >= 450000 || _f >= 3, "🚀 Cluster 2: Alto Crecimiento",
            _m >= 0.27 && _v >= 120000, "⚖️ Cluster 3: Rentable Estable",
            "⚠️ Cluster 4: Desarrollo / Riesgo"
        )
    )
)
```

#### 🔹 `Clase ABC Vendedor`
- **Explicación:** Clasificación ABC / Pareto 80-20 para priorizar productos, clientes o vendedores de mayor impacto.
```dax
Clase ABC Vendedor =
VAR _c = [% Cumplimiento Meta]
RETURN
SWITCH(
    TRUE(),
    [Ventas Netas] = 0, "⚪ Sin Datos",
    _c >= 1.03, "🟢 A - Top Performer",
    _c >= 0.94, "🟡 B - Consistente",
    "🔴 C - Plan Mejora"
)
```

#### 🔹 `Semaforo Meta`
- **Explicación:** Consolida el objetivo comercial o presupuestario definido en Fact_Metas_Comerciales.
```dax
Semaforo Meta =
SWITCH(
    TRUE(),
    [% Cumplimiento Meta] >= 1.00, "🟢 Meta Superada",
    [% Cumplimiento Meta] >= 0.90, "🟡 En Seguimiento",
    "🔴 Alerta Bajo Meta"
)
```

#### 🔹 `Semaforo GPS`
- **Explicación:** Indicador de verificación georreferenciada GPS para auditar visitas presenciales o entregas en sitio.
```dax
Semaforo GPS =
SWITCH(
    TRUE(),
    [% Visitas Presenciales GPS] >= 0.78, "🟢 GPS Confiable",
    [% Visitas Presenciales GPS] >= 0.65, "🟡 Revisión Ruta",
    "🔴 Alerta Remoto"
)
```

#### 🔹 `Semaforo OTIF`
- **Explicación:** Porcentaje de entregas On-Time In-Full (entregadas a tiempo y completas según estándar logístico).
```dax
Semaforo OTIF =
SWITCH(
    TRUE(),
    [% OTIF Entregas] >= 0.85, "🟢 OTIF Óptimo",
    [% OTIF Entregas] >= 0.75, "🟡 Mejorable",
    "🔴 Crítico"
)
```

#### 🔹 `Semaforo Stock`
- **Explicación:** Indicador de salud de inventario, rotación anual y días de inventario disponible (DOH).
```dax
Semaforo Stock =
VAR _st = MINX(VALUES(Agg_Resumen_Inventario[Status_Stock_Cierre]), Agg_Resumen_Inventario[Status_Stock_Cierre])
RETURN
SWITCH(
    _st,
    "Stock Óptimo", "🟢 Stock Óptimo",
    "Stock Bajo", "🟡 Stock Bajo",
    "Stock Crítico / Reorden", "🟠 Crítico / Reorden",
    "Agotado", "🔴 Agotado",
    "⚪ " & COALESCE(_st, "N/D")
)
```

#### 🔹 `Color Semaforo Meta`
- **Explicación:** Consolida el objetivo comercial o presupuestario definido en Fact_Metas_Comerciales.
```dax
Color Semaforo Meta =
IF([% Cumplimiento Meta] >= 1.00, "#10B981", IF([% Cumplimiento Meta] >= 0.90, "#F59E0B", "#EF4444"))
```

#### 🔹 `Ventas Top 10 Provincias` • **Formato:** `#,##0`
- **Explicación:** Identifica el elemento líder o ranking principal bajo el contexto de filtros activo.
```dax
Ventas Top 10 Provincias =
VAR _rk = RANKX(ALLSELECTED(Dim_Geografia_RD[Provincia]), [Ventas Netas], , DESC, Dense)
RETURN IF(_rk <= 10 && [Ventas Netas] > 0, [Ventas Netas], BLANK())
```

#### 🔹 `Ventas Top 10 Vendedores` • **Formato:** `#,##0`
- **Explicación:** Identifica el elemento líder o ranking principal bajo el contexto de filtros activo.
```dax
Ventas Top 10 Vendedores =
VAR _rk = RANKX(ALLSELECTED(Dim_Vendedores[Vendedor]), [Ventas Netas], , DESC, Dense)
RETURN IF(_rk <= 10 && [Ventas Netas] > 0, [Ventas Netas], BLANK())
```

#### 🔹 `Meta Top 10 Vendedores` • **Formato:** `#,##0`
- **Explicación:** Consolida el objetivo comercial o presupuestario definido en Fact_Metas_Comerciales.
```dax
Meta Top 10 Vendedores =
VAR _rk = RANKX(ALLSELECTED(Dim_Vendedores[Vendedor]), [Ventas Netas], , DESC, Dense)
RETURN IF(_rk <= 10 && [Ventas Netas] > 0, [Meta Comercial], BLANK())
```

#### 🔹 `OTIF Top 10 Choferes` • **Formato:** `0.0%`
- **Explicación:** Porcentaje de entregas On-Time In-Full (entregadas a tiempo y completas según estándar logístico).
```dax
OTIF Top 10 Choferes =
VAR _rk = RANKX(ALLSELECTED(Dim_Choferes[Chofer]), [% OTIF Entregas], , DESC, Dense)
RETURN IF(_rk <= 10 && [Total Despachos] > 0, [% OTIF Entregas], BLANK())
```

### 🎨 08. Visuales HTML y SVG (19 medidas)

#### 🔹 `HTML_KPI_Comercial_1x6`
- **Explicación:** Renderiza dinámicamente una tarjeta/tablero KPI en HTML/SVG para el visual HTML Content con indicadores y semáforos en vivo.
```dax
HTML_KPI_Comercial_1x6 =
VAR _v = [Ventas Netas]
VAR _vpy = [Ventas Netas SPLY]
VAR _vd = DIVIDE(_v - _vpy, _vpy, 0)
VAR _vi = IF(_vd < 0, "▼", "▲")
VAR _vc = IF(_vd < 0, "#EF4444", "#10B981")
VAR _vb = IF(_vd < 0, "#FEE2E2", "#DCFCE7")
VAR _c = [Costo Ventas]
VAR _cpy = [Costo Ventas SPLY]
VAR _cd = DIVIDE(_c - _cpy, _cpy, 0)
VAR _ci = IF(_cd < 0, "▼", "▲")
VAR _cc = IF(_cd > 0.05, "#EF4444", IF(_cd > 0, "#F59E0B", "#10B981"))
VAR _cb = IF(_cd > 0.05, "#FEE2E2", IF(_cd > 0, "#FEF3C7", "#DCFCE7"))
VAR _m = [Margen Bruto]
VAR _mpy = [Margen Bruto SPLY]
VAR _md = DIVIDE(_m - _mpy, _mpy, 0)
VAR _mi = IF(_md < 0, "▼", "▲")
VAR _mc = IF(_md < 0, "#EF4444", "#10B981")
VAR _mb = IF(_md < 0, "#FEE2E2", "#DCFCE7")
VAR _pm = [% Margen]
VAR _pmpy = [% Margen SPLY]
VAR _pmd = (_pm - _pmpy) * 100
VAR _pmi = IF(_pmd < 0, "▼", "▲")
VAR _pmc = IF(_pm >= 0.26, "#10B981", IF(_pm >= 0.22, "#F59E0B", "#EF4444"))
VAR _pmb = IF(_pm >= 0.26, "#DCFCE7", IF(_pm >= 0.22, "#FEF3C7", "#FEE2E2"))
VAR _mt = [Meta Comercial]
VAR _cp = [% Cumplimiento Meta]
VAR _cppy = [% Cumplimiento Meta SPLY]
VAR _cpd = (_cp - _cppy) * 100
VAR _cpi = IF(_cpd < 0, "▼", "▲")
VAR _cpc = IF(_cp >= 1.00, "#10B981", IF(_cp >= 0.90, "#F59E0B", "#EF4444"))
VAR _cpb = IF(_cp >= 1.00, "#DCFCE7", IF(_cp >= 0.90, "#FEF3C7", "#FEE2E2"))
VAR _u = [Unidades Vendidas]
VAR _upy = [Unidades Vendidas SPLY]
VAR _ud = DIVIDE(_u - _upy, _upy, 0)
VAR _pf = [% Cumplimiento Pedido-Factura]
VAR _pfc = IF(_pf >= 0.95, "#10B981", IF(_pf >= 0.88, "#F59E0B", "#EF4444"))
VAR _pfb = IF(_pf >= 0.95, "#DCFCE7", IF(_pf >= 0.88, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='font-family:Segoe UI,system-ui,sans-serif;width:100%;box-sizing:border-box;padding:2px 4px;'>" &
"<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:14px;width:100%;'>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _vc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Ventas Netas</span><span style='font-size:15px;'>💰</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>RD$ " & FORMAT(DIVIDE(_v, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_vpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _vb & ";color:" & _vc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _vi & " " & FORMAT(_vd, "+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _cc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Costo Ventas</span><span style='font-size:15px;'>📦</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>RD$ " & FORMAT(DIVIDE(_c, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_cpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _cb & ";color:" & _cc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _ci & " " & FORMAT(_cd, "+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _mc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Margen Bruto</span><span style='font-size:15px;'>📈</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>RD$ " & FORMAT(DIVIDE(_m, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_mpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _mb & ";color:" & _mc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _mi & " " & FORMAT(_md, "+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _pmc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>% Margen Neto</span><span style='font-size:15px;'>📊</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>" & FORMAT(_pm, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_pmpy, "0.0%") & "</b></span><span style='background:" & _pmb & ";color:" & _pmc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _pmi & " " & FORMAT(_pmd, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _cpc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Meta &amp; Logro</span><span style='font-size:15px;'>🎯</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>" & FORMAT(_cp, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>Meta: <b>RD$ " & FORMAT(DIVIDE(_mt, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _cpb & ";color:" & _cpc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _cpi & " " & FORMAT(_cpd, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _pfc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Unidades / Ped→Fac</span><span style='font-size:15px;'>🚀</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>" & FORMAT(DIVIDE(_u, 1000000, 0), "#,##0.00") & "M uds</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>YoY: <b>" & FORMAT(_ud, "+0.0%;-0.0%;0.0%") & "</b></span><span style='background:" & _pfb & ";color:" & _pfc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>Ped→Fac " & FORMAT(_pf, "0.0%") & "</span></div>" &
  "</div>" &
"</div></div>"
```

**🖼️ Vista previa real en Power BI (`HTML_KPI_Comercial_1x6`):**

![HTML_KPI_Comercial_1x6](docs/screenshots/html_visuals/html_kpi_comercial_1x6.png)

#### 🔹 `HTML_KPI_CRM_Logistica_1x6`
- **Explicación:** Renderiza dinámicamente una tarjeta/tablero KPI en HTML/SVG para el visual HTML Content con indicadores y semáforos en vivo.
```dax
HTML_KPI_CRM_Logistica_1x6 =
VAR _vis = [Total Visitas]
VAR _vispy = [Total Visitas SPLY]
VAR _visd = DIVIDE(_vis - _vispy, _vispy, 0)
VAR _ef = [% Efectividad Visitas]
VAR _efpy = [% Efectividad Visitas SPLY]
VAR _efc = IF(_ef >= 0.35, "#10B981", IF(_ef >= 0.28, "#F59E0B", "#EF4444"))
VAR _efb = IF(_ef >= 0.35, "#DCFCE7", IF(_ef >= 0.28, "#FEF3C7", "#FEE2E2"))
VAR _gps = [% Visitas Presenciales GPS]
VAR _gpspy = [% Visitas Presenciales GPS SPLY]
VAR _gpsc = IF(_gps >= 0.75, "#10B981", IF(_gps >= 0.65, "#F59E0B", "#EF4444"))
VAR _gpsb = IF(_gps >= 0.75, "#DCFCE7", IF(_gps >= 0.65, "#FEF3C7", "#FEE2E2"))
VAR _otif = [% OTIF Entregas]
VAR _otifpy = [% OTIF Entregas SPLY]
VAR _otifc = IF(_otif >= 0.85, "#10B981", IF(_otif >= 0.78, "#F59E0B", "#EF4444"))
VAR _otifb = IF(_otif >= 0.85, "#DCFCE7", IF(_otif >= 0.78, "#FEF3C7", "#FEE2E2"))
VAR _egps = [% Entregas GPS Verificadas]
VAR _egpsc = IF(_egps >= 0.84, "#10B981", IF(_egps >= 0.75, "#F59E0B", "#EF4444"))
VAR _egpsb = IF(_egps >= 0.84, "#DCFCE7", IF(_egps >= 0.75, "#FEF3C7", "#FEE2E2"))
VAR _cl = [Costo Logistico Total]
VAR _clpct = [% Costo Logistico s/Venta]
VAR _clc = IF(_clpct <= 0.04, "#10B981", IF(_clpct <= 0.06, "#F59E0B", "#EF4444"))
VAR _clb = IF(_clpct <= 0.04, "#DCFCE7", IF(_clpct <= 0.06, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='font-family:Segoe UI,system-ui,sans-serif;width:100%;box-sizing:border-box;padding:2px;'>" &
"<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:10px;width:100%;'>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid #2563EB;border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Visitas Rutero</span><span>📍</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_vis, "#,##0") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_vispy, "#,##0") & "</b></span><span style='background:#DBEAFE;color:#1E40AF;font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & IF(_visd < 0, "▼ ", "▲ ") & FORMAT(_visd, "+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _efc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Efectividad Pedido</span><span>🤝</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_ef, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_efpy, "0.0%") & "</b></span><span style='background:" & _efb & ";color:" & _efc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT([Visitas con Pedido], "#,##0") & " ped</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _gpsc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Presencial GPS Ven</span><span>🛰️</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_gps, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Remotas: <b>" & FORMAT([Visitas Remotas Alerta], "#,##0") & "</b></span><span style='background:" & _gpsb & ";color:" & _gpsc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>SPLY " & FORMAT(_gpspy, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _otifc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>OTIF Choferes</span><span>🚛</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_otif, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_otifpy, "0.0%") & "</b></span><span style='background:" & _otifb & ";color:" & _otifc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT([Total Despachos], "#,##0") & " env</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _egpsc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Entrega GPS OK</span><span>✅</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_egps, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Desv Prom: <b>" & FORMAT([Desviacion GPS Entrega (m)], "#,##0") & "m</b></span><span style='background:" & _egpsb & ";color:" & _egpsc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT([Km Recorridos CEDIS], "#,##0") & " km</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _clc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Costo Logístico</span><span>⛽</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>RD$ " & FORMAT(DIVIDE(_cl, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Carga: <b>" & FORMAT([Peso Despachado Ton], "#,##0") & "T</b></span><span style='background:" & _clb & ";color:" & _clc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT(_clpct, "0.0%") & " s/Vta</span></div>" &
  "</div>" &
"</div></div>"
```

**🖼️ Vista previa real en Power BI (`HTML_KPI_CRM_Logistica_1x6`):**

![HTML_KPI_CRM_Logistica_1x6](docs/screenshots/html_visuals/html_kpi_crm_logistica_1x6.png)

#### 🔹 `HTML_KPI_Supply_CxC_1x6`
- **Explicación:** Renderiza dinámicamente una tarjeta/tablero KPI en HTML/SVG para el visual HTML Content con indicadores y semáforos en vivo.
```dax
HTML_KPI_Supply_CxC_1x6 =
VAR _pr = [% Cumplimiento Produccion]
VAR _prpy = [% Cumplimiento Produccion SPLY]
VAR _prc = IF(_pr >= 0.96, "#10B981", IF(_pr >= 0.90, "#F59E0B", "#EF4444"))
VAR _prb = IF(_pr >= 0.96, "#DCFCE7", IF(_pr >= 0.90, "#FEF3C7", "#FEE2E2"))
VAR _inv = [Valor Inventario Costo]
VAR _mer = [% Tasa Merma]
VAR _merpy = [% Tasa Merma SPLY]
VAR _merc = IF(_mer <= 0.035, "#10B981", IF(_mer <= 0.055, "#F59E0B", "#EF4444"))
VAR _merb = IF(_mer <= 0.035, "#DCFCE7", IF(_mer <= 0.055, "#FEF3C7", "#FEE2E2"))
VAR _sku = [SKUs Criticos o Agotados]
VAR _skuc = IF(_sku <= 5, "#10B981", IF(_sku <= 12, "#F59E0B", "#EF4444"))
VAR _skub = IF(_sku <= 5, "#DCFCE7", IF(_sku <= 12, "#FEF3C7", "#FEE2E2"))
VAR _cxc = [Cartera Pendiente CxC]
VAR _mor = [% Morosidad Cartera]
VAR _morc = IF(_mor <= 0.25, "#10B981", IF(_mor <= 0.45, "#F59E0B", "#EF4444"))
VAR _morb = IF(_mor <= 0.25, "#DCFCE7", IF(_mor <= 0.45, "#FEF3C7", "#FEE2E2"))
VAR _rec = [% Recuperacion Cartera]
VAR _recc = IF(_rec >= 0.95, "#10B981", IF(_rec >= 0.90, "#F59E0B", "#EF4444"))
VAR _recb = IF(_rec >= 0.95, "#DCFCE7", IF(_rec >= 0.90, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='font-family:Segoe UI,system-ui,sans-serif;width:100%;box-sizing:border-box;padding:2px;'>" &
"<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:10px;width:100%;'>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _prc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Cumpl. Producción</span><span>🏭</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_pr, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Paradas: <b>" & FORMAT([Horas Parada Planta], "#,##0") & "h</b></span><span style='background:" & _prb & ";color:" & _prc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>SPLY " & FORMAT(_prpy, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid #2563EB;border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Inventario Costo</span><span>📦</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>RD$ " & FORMAT(DIVIDE(_inv, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Stock Cierre:</span><span style='background:#DBEAFE;color:#1E40AF;font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT([Stock Final Unidades], "#,##0") & " uds</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _merc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Tasa Merma FEFO</span><span>⏳</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_mer, "0.00%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Costo: <b>RD$ " & FORMAT(DIVIDE([Costo Merma Vencimiento], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _merb & ";color:" & _merc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>SPLY " & FORMAT(_merpy, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _skuc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>SKUs Alerta Stock</span><span>🚨</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_sku, "#,##0") & " / 50</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Críticos + Agot.</span><span style='background:" & _skub & ";color:" & _skuc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>Reorden Urg.</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _morc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Cartera CxC & Mora</span><span>💳</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>RD$ " & FORMAT(DIVIDE(_cxc, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Mora: <b>RD$ " & FORMAT(DIVIDE([Cartera en Mora], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _morb & ";color:" & _morc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT(_mor, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _recc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Recuperación CxC</span><span>🏦</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_rec, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Cobrado:</span><span style='background:" & _recb & ";color:" & _recc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>RD$ " & FORMAT(DIVIDE([Monto Cobrado CxC], 1000000, 0), "#,##0.0") & "M</span></div>" &
  "</div>" &
"</div></div>"
```

**🖼️ Vista previa real en Power BI (`HTML_KPI_Supply_CxC_1x6`):**

![HTML_KPI_Supply_CxC_1x6](docs/screenshots/html_visuals/html_kpi_supply_cxc_1x6.png)

#### 🔹 `HTML_KPI_Finanzas_ML_1x6`
- **Explicación:** Renderiza dinámicamente una tarjeta/tablero KPI en HTML/SVG para el visual HTML Content con indicadores y semáforos en vivo.
```dax
HTML_KPI_Finanzas_ML_1x6 =
VAR _eb = [EBITDA Operativo]
VAR _ebpy = [EBITDA Operativo SPLY]
VAR _ebm = [% Margen EBITDA]
VAR _ebc = IF(_eb > 0, "#059669", "#DC2626")
VAR _ebb = IF(_eb > 0, "#DCFCE7", "#FEE2E2")
VAR _nom = [Costo Nomina Empresa]
VAR _nompct = DIVIDE(_nom, [Ventas Netas], 0)
VAR _nomc = IF(_nompct <= 0.16, "#059669", IF(_nompct <= 0.22, "#D97706", "#DC2626"))
VAR _nomb = IF(_nompct <= 0.16, "#DCFCE7", IF(_nompct <= 0.22, "#FEF3C7", "#FEE2E2"))
VAR _roi = [ROI Operativo %]
VAR _roipy = [ROI Operativo SPLY]
VAR _roic = IF(_roi >= 0.15, "#059669", IF(_roi >= 0.05, "#D97706", "#DC2626"))
VAR _roib = IF(_roi >= 0.15, "#DCFCE7", IF(_roi >= 0.05, "#FEF3C7", "#FEE2E2"))
VAR _roe = [ROE %]
VAR _roepy = [ROE SPLY]
VAR _roec = IF(_roe >= 0.15, "#059669", IF(_roe >= 0.05, "#D97706", "#DC2626"))
VAR _roeb = IF(_roe >= 0.15, "#DCFCE7", IF(_roe >= 0.05, "#FEF3C7", "#FEE2E2"))
VAR _roas = [ROAS Marketing]
VAR _okr = [OKR Score Global]
VAR _okrc = IF(_okr >= 0.95, "#059669", IF(_okr >= 0.85, "#D97706", "#DC2626"))
VAR _okrb = IF(_okr >= 0.95, "#DCFCE7", IF(_okr >= 0.85, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;'>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _ebc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>EBITDA Operativo</span><span style='font-size:17px;'>💎</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_eb, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_ebpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _ebb & ";color:" & _ebc & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & FORMAT(_ebm, "0.0%") & " Vta</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _nomc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Nómina + TSS RD</span><span style='font-size:17px;'>👥</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_nom, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Com+HE: <b>RD$ " & FORMAT(DIVIDE([Total Comisiones]+[Total Horas Extras], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _nomb & ";color:" & _nomc & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & FORMAT(_nompct, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _roic & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>ROI Operativo</span><span style='font-size:17px;'>📈</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_roi, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>SPLY: <b>" & FORMAT(_roipy, "0.0%") & "</b></span><span style='background:" & _roib & ";color:" & _roic & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & IF(_roi >= _roipy, "▲ ", "▼ ") & FORMAT((_roi - _roipy)*100, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _roec & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>ROE Patrimonio</span><span style='font-size:17px;'>🏛️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_roe, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>SPLY: <b>" & FORMAT(_roepy, "0.0%") & "</b></span><span style='background:" & _roeb & ";color:" & _roec & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & IF(_roe >= _roepy, "▲ ", "▼ ") & FORMAT((_roe - _roepy)*100, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #2563EB;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>ROAS Marketing</span><span style='font-size:17px;'>📣</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_roas, "0.0") & "x</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Inv: <b>RD$ " & FORMAT(DIVIDE([Inversion Marketing], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:#DBEAFE;color:#1E40AF;font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>RD$ " & FORMAT(DIVIDE([Ventas Atribuidas Marketing], 1000000, 0), "#,##0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _okrc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>OKR Score Global</span><span style='font-size:17px;'>🏆</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_okr, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Meta OKR: <b>95%</b></span><span style='background:" & _okrb & ";color:" & _okrc & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & IF(_okr >= 0.95, "🟢 Óptimo", IF(_okr >= 0.85, "🟡 Alerta", "🔴 Crítico")) & "</span></div>" &
  "</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_KPI_Finanzas_ML_1x6`):**

![HTML_KPI_Finanzas_ML_1x6](docs/screenshots/html_visuals/html_kpi_finanzas_ml_1x6.png)

#### 🔹 `HTML_Insight_Comercial`
- **Explicación:** Genera un bloque de narrativa ejecutiva dinámica en HTML que resume hallazgos clave según los filtros activos.
```dax
HTML_Insight_Comercial =
VAR _topProv = COALESCE(MAXX(TOPN(1, VALUES(Dim_Geografia_RD[Provincia]), [Ventas Netas], DESC), Dim_Geografia_RD[Provincia]), "N/D")
VAR _topCat = COALESCE(MAXX(TOPN(1, VALUES(Dim_Productos[Categoria]), [Ventas Netas], DESC), Dim_Productos[Categoria]), "N/D")
VAR _cp = [% Cumplimiento Meta]
VAR _pf = [% Cumplimiento Pedido-Factura]
VAR _st = IF(_cp >= 1.0, "🟢 Desempeño Comercial Sólido", IF(_cp >= 0.90, "🟡 Ritmo Moderado vs Meta", "🔴 Brecha Crítica vs Meta"))
RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-left:6px solid #1E3A8A;border-radius:8px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;font-size:12px;color:#0F172A;'>" &
  "<div><b>💡 INSIGHT EJECUTIVO:</b> " & _st & " · Cumplimiento vs Meta en <b>" & FORMAT(_cp, "0.0%") & "</b> con Margen Bruto de <b>" & FORMAT([% Margen], "0.0%") & "</b>. " &
  "Territorio líder: <b>📍 " & _topProv & "</b> · Categoría motor: <b>🏷️ " & _topCat & "</b> · Cumplimiento Pedidos→Facturación: <b>" & FORMAT(_pf, "0.0%") & "</b> (Upselling: +" & FORMAT([Unidades Upselling], "#,##0") & " uds | Quiebre: -" & FORMAT([Unidades Quiebre], "#,##0") & " uds).</div>" &
  "<div style='font-size:11px;font-weight:700;color:#1E3A8A;white-space:nowrap;margin-left:10px;'>🇩🇴 DGII e-CF Activo</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Insight_Comercial`):**

![HTML_Insight_Comercial](docs/screenshots/html_visuals/html_insight_comercial.png)

#### 🔹 `HTML_Insight_CRM_Logistica`
- **Explicación:** Genera un bloque de narrativa ejecutiva dinámica en HTML que resume hallazgos clave según los filtros activos.
```dax
HTML_Insight_CRM_Logistica =
VAR _topVen = COALESCE(MAXX(TOPN(1, VALUES(Dim_Vendedores[Vendedor]), [Ventas Netas], DESC), Dim_Vendedores[Vendedor]), "N/D")
VAR _gps = [% Visitas Presenciales GPS]
VAR _otif = [% OTIF Entregas]
RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-left:6px solid #059669;border-radius:8px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;font-size:12px;color:#0F172A;'>" &
  "<div><b>🛰️ AUDITORÍA CRM & LOGÍSTICA GPS:</b> Tasa de visitas presenciales verificadas (&le;150m): <b>" & FORMAT(_gps, "0.0%") & "</b> (" & FORMAT([Visitas Remotas Alerta], "#,##0") & " gestiones remotas/llamadas). " &
  "Líder de preventa: <b>🏆 " & _topVen & "</b> · Entregas <b>OTIF Flota CEDIS: " & FORMAT(_otif, "0.0%") & "</b> con verificación GPS chofer en <b>" & FORMAT([% Entregas GPS Verificadas], "0.0%") & "</b>.</div>" &
  "<div style='font-size:11px;font-weight:700;color:#065F46;white-space:nowrap;margin-left:10px;'>🚛 82 Vehículos Activos</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Insight_CRM_Logistica`):**

![HTML_Insight_CRM_Logistica](docs/screenshots/html_visuals/html_insight_crm_logistica.png)

#### 🔹 `HTML_Insight_Supply_CxC`
- **Explicación:** Genera un bloque de narrativa ejecutiva dinámica en HTML que resume hallazgos clave según los filtros activos.
```dax
HTML_Insight_Supply_CxC =
VAR _mer = [% Tasa Merma]
VAR _mor = [% Morosidad Cartera]
VAR _sku = [SKUs Criticos o Agotados]
RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-left:6px solid #D97706;border-radius:8px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;font-size:12px;color:#0F172A;'>" &
  "<div><b>🏭 DIAGNÓSTICO SUPPLY CHAIN & CARTERA:</b> Cumplimiento de Planta en <b>" & FORMAT([% Cumplimiento Produccion], "0.0%") & "</b> (" & FORMAT([Horas Parada Planta], "#,##0") & " hrs de parada). " &
  "Merma FEFO controlada en <b>" & FORMAT(_mer, "0.00%") & "</b> · Atención inmediata en <b>🚨 " & FORMAT(_sku, "#,##0") & " SKUs críticos/agotados</b> · Cartera vencida en mora: <b>RD$ " & FORMAT(DIVIDE([Cartera en Mora], 1000000, 0), "#,##0.0") & "M (" & FORMAT(_mor, "0.0%") & ")</b>.</div>" &
  "<div style='font-size:11px;font-weight:700;color:#B45309;white-space:nowrap;margin-left:10px;'>⚡ FEFO + Aging CxC</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Insight_Supply_CxC`):**

![HTML_Insight_Supply_CxC](docs/screenshots/html_visuals/html_insight_supply_cxc.png)

#### 🔹 `HTML_Insight_Finanzas_ML`
- **Explicación:** Genera un bloque de narrativa ejecutiva dinámica en HTML que resume hallazgos clave según los filtros activos.
```dax
HTML_Insight_Finanzas_ML =
VAR _eb = [EBITDA Operativo]
VAR _okr = [OKR Score Global]
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-left:6px solid #7C3AED;border-radius:8px;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:#0F172A;'>" &
  "<div><b>🧠 INTELIGENCIA FINANCIERA, ML &amp; OKRs:</b> EBITDA Operativo de <b style='color:#059669;'>RD$ " & FORMAT(DIVIDE(_eb, 1000000, 0), "#,##0.0") & "M (" & FORMAT([% Margen EBITDA], "0.0%") & ")</b> · ROI: <b>" & FORMAT([ROI Operativo %], "0.0%") & "</b> · ROE: <b>" & FORMAT([ROE %], "0.0%") & "</b> · OKR Score: <b>" & FORMAT(_okr, "0.0%") & "</b> · Nómina + TSS: <b>" & FORMAT(DIVIDE([Costo Nomina Empresa], [Ventas Netas], 0), "0.0%") & "</b> s/ventas.</div>" &
  "<div style='font-size:11.5px;font-weight:800;background:#EDE9FE;color:#5B21B6;padding:4px 10px;border-radius:6px;white-space:nowrap;margin-left:12px;'>🤖 K-Means · Pareto 80/20 · P&amp;L</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Insight_Finanzas_ML`):**

![HTML_Insight_Finanzas_ML](docs/screenshots/html_visuals/html_insight_finanzas_ml.png)

#### 🔹 `HTML_ML_Cluster_Pareto_SVG`
- **Explicación:** Medida visual en HTML/SVG diseñada para el visual HTML Content con formato ejecutivo dinámico.
```dax
HTML_ML_Cluster_Pareto_SVG =
VAR _totV = MAX(1, [Ventas Netas])
VAR _tCli =
    ADDCOLUMNS(
        VALUES(Dim_Clientes[Codigo_Cliente]),
        "_v", [Ventas Netas],
        "_f", [Total Facturas],
        "_m", [% Margen]
    )
VAR _g1 = FILTER(_tCli, [_v] >= 1200000 && [_f] >= 4)
VAR _g2 = FILTER(_tCli, NOT([_v] >= 1200000 && [_f] >= 4) && ([_v] >= 450000 || [_f] >= 3))
VAR _g3 = FILTER(_tCli, [_v] > 0 && NOT([_v] >= 450000 || [_f] >= 3) && [_m] >= 0.27 && [_v] >= 120000)
VAR _g4 = FILTER(_tCli, [_v] > 0 && NOT([_v] >= 450000 || [_f] >= 3) && NOT([_m] >= 0.27 && [_v] >= 120000))
VAR _c1 = COUNTROWS(_g1) VAR _v1 = COALESCE(SUMX(_g1, [_v]), 0)
VAR _c2 = COUNTROWS(_g2) VAR _v2 = COALESCE(SUMX(_g2, [_v]), 0)
VAR _c3 = COUNTROWS(_g3) VAR _v3 = COALESCE(SUMX(_g3, [_v]), 0)
VAR _c4 = COUNTROWS(_g4) VAR _v4 = MAX(0, _totV - _v1 - _v2 - _v3)
VAR _cTot = MAX(1, _c1 + _c2 + _c3 + _c4)
VAR _p1 = ROUND(DIVIDE(_v1, _totV, 0) * 100, 1)
VAR _p2 = ROUND(DIVIDE(_v2, _totV, 0) * 100, 1)
VAR _p3 = ROUND(DIVIDE(_v3, _totV, 0) * 100, 1)
VAR _p4 = ROUND(DIVIDE(_v4, _totV, 0) * 100, 1)
VAR _topConc = ROUND(_p1 + _p2, 1)
VAR _tProdAll =
    FILTER(
        ADDCOLUMNS(
            VALUES(Dim_Productos[Codigo_Producto]),
            "_vp", CALCULATE(SUM(Fact_Ventas[Subtotal_Neto]))
        ),
        [_vp] > 0
    )
VAR _totProdV = MAX(1, SUMX(_tProdAll, [_vp]))
VAR _tProdABC =
    ADDCOLUMNS(
        _tProdAll,
        "_pct",
        VAR _curV = [_vp]
        RETURN DIVIDE(SUMX(FILTER(_tProdAll, [_vp] >= _curV), [_vp]), _totProdV, 0)
    )
VAR _pA = COUNTROWS(FILTER(_tProdABC, [_pct] <= 0.80))
VAR _pB = COUNTROWS(FILTER(_tProdABC, [_pct] > 0.80 && [_pct] <= 0.95))
VAR _pC = COUNTROWS(FILTER(_tProdABC, [_pct] > 0.95))
VAR _pTot = MAX(1, _pA + _pB + _pC)
VAR _wPA = INT(ROUND(DIVIDE(_pA, _pTot, 0) * 100, 0))
VAR _wPB = INT(ROUND(DIVIDE(_pB, _pTot, 0) * 100, 0))
VAR _wPC = MAX(0, 100 - _wPA - _wPB)
VAR _vA = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] >= 1.03))
VAR _vB = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] >= 0.94 && [% Cumplimiento Meta] < 1.03))
VAR _vC = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] > 0 && [% Cumplimiento Meta] < 0.94))
VAR _vTot = MAX(1, _vA + _vB + _vC)
VAR _wVA = INT(ROUND(DIVIDE(_vA, _vTot, 0) * 100, 0))
VAR _wVB = INT(ROUND(DIVIDE(_vB, _vTot, 0) * 100, 0))
VAR _wVC = MAX(0, 100 - _wVA - _wVB)
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:14px 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:12px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:8px;flex-shrink:0;'>" &
    "<div>" &
      "<div style='font-size:15px;font-weight:900;color:#0F172A;'>🤖 CLUSTERING ML (K-MEANS / RFM) &amp; PARETO ABC 80/20</div>" &
      "<div style='font-size:11px;color:#475569;font-weight:700;margin-top:2px;'>C1 + C2 concentran <b style='color:#1E3A8A;'>" & FORMAT(_topConc,"0.0") & "%</b> de los ingresos sobre <b>" & FORMAT(_cTot,"#,##0") & " clientes activos</b></div>" &
    "</div>" &
    "<span style='font-size:11.5px;font-weight:900;background:#EEF2FF;color:#3730A3;border:1.5px solid #C7D2FE;padding:4px 10px;border-radius:8px;'>" & FORMAT(_cTot, "#,##0") & " Clientes</span>" &
  "</div>" &
  "<div style='display:flex;flex-direction:column;justify-content:space-evenly;flex:1;padding:6px 0;'>" &
    "<div>" &
      "<div style='display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:4px;'><span><b style='color:#1E3A8A;'>💎 C1: VIP Estratégico</b> <span style='background:#DBEAFE;color:#1E40AF;font-size:11px;font-weight:800;padding:1px 7px;border-radius:4px;margin-left:4px;'>" & FORMAT(_c1,"#,##0") & " cli</span></span><span style='font-size:13.5px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v1,1000000,0),"#,##0.0") & "M <span style='color:#1E3A8A;'>(" & FORMAT(_p1,"0.0") & "%)</span></span></div>" &
      "<div style='background:#E2E8F0;height:14px;border-radius:7px;overflow:hidden;'><div style='background:linear-gradient(90deg,#1E3A8A,#3B82F6);width:" & INT(ROUND(MIN(100,_p1),0)) & "%;height:100%;border-radius:7px;'></div></div>" &
    "</div>" &
    "<div>" &
      "<div style='display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:4px;'><span><b style='color:#047857;'>🚀 C2: Alto Crecimiento</b> <span style='background:#DCFCE7;color:#065F46;font-size:11px;font-weight:800;padding:1px 7px;border-radius:4px;margin-left:4px;'>" & FORMAT(_c2,"#,##0") & " cli</span></span><span style='font-size:13.5px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v2,1000000,0),"#,##0.0") & "M <span style='color:#059669;'>(" & FORMAT(_p2,"0.0") & "%)</span></span></div>" &
      "<div style='background:#E2E8F0;height:14px;border-radius:7px;overflow:hidden;'><div style='background:linear-gradient(90deg,#059669,#34D399);width:" & INT(ROUND(MIN(100,_p2),0)) & "%;height:100%;border-radius:7px;'></div></div>" &
    "</div>" &
    "<div>" &
      "<div style='display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:4px;'><span><b style='color:#B45309;'>⚖️ C3: Rentable Estable</b> <span style='background:#FEF3C7;color:#92400E;font-size:11px;font-weight:800;padding:1px 7px;border-radius:4px;margin-left:4px;'>" & FORMAT(_c3,"#,##0") & " cli</span></span><span style='font-size:13.5px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v3,1000000,0),"#,##0.0") & "M <span style='color:#D97706;'>(" & FORMAT(_p3,"0.0") & "%)</span></span></div>" &
      "<div style='background:#E2E8F0;height:14px;border-radius:7px;overflow:hidden;'><div style='background:linear-gradient(90deg,#D97706,#FBBF24);width:" & INT(ROUND(MIN(100,_p3),0)) & "%;height:100%;border-radius:7px;'></div></div>" &
    "</div>" &
    "<div>" &
      "<div style='display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:4px;'><span><b style='color:#B91C1C;'>⚠️ C4: Desarrollo / Riesgo</b> <span style='background:#FEE2E2;color:#991B1B;font-size:11px;font-weight:800;padding:1px 7px;border-radius:4px;margin-left:4px;'>" & FORMAT(_c4,"#,##0") & " cli</span></span><span style='font-size:13.5px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v4,1000000,0),"#,##0.0") & "M <span style='color:#DC2626;'>(" & FORMAT(_p4,"0.0") & "%)</span></span></div>" &
      "<div style='background:#E2E8F0;height:14px;border-radius:7px;overflow:hidden;'><div style='background:linear-gradient(90deg,#DC2626,#F87171);width:" & INT(ROUND(MIN(100,_p4),0)) & "%;height:100%;border-radius:7px;'></div></div>" &
    "</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr;gap:12px;border-top:1.5px solid #E2E8F0;padding-top:10px;flex-shrink:0;'>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-radius:9px;padding:10px 12px;'>" &
      "<div style='font-size:11.5px;font-weight:900;color:#0F172A;margin-bottom:6px;'>📦 PARETO ABC PRODUCTOS (" & _pTot & " SKUs)</div>" &
      "<div style='display:flex;height:9px;border-radius:5px;overflow:hidden;margin-bottom:6px;'><div style='background:#10B981;width:" & _wPA & "%;'></div><div style='background:#F59E0B;width:" & _wPB & "%;'></div><div style='background:#EF4444;width:" & _wPC & "%;'></div></div>" &
      "<div style='display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;'><span style='color:#047857;'>🟢 A: " & _pA & "</span><span style='color:#B45309;'>🟡 B: " & _pB & "</span><span style='color:#B91C1C;'>🔴 C: " & _pC & "</span></div>" &
    "</div>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-radius:9px;padding:10px 12px;'>" &
      "<div style='font-size:11.5px;font-weight:900;color:#0F172A;margin-bottom:6px;'>👥 MATRIZ ABC VENDEDORES (" & _vTot & " Ven)</div>" &
      "<div style='display:flex;height:9px;border-radius:5px;overflow:hidden;margin-bottom:6px;'><div style='background:#10B981;width:" & _wVA & "%;'></div><div style='background:#F59E0B;width:" & _wVB & "%;'></div><div style='background:#EF4444;width:" & _wVC & "%;'></div></div>" &
      "<div style='display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;'><span style='color:#047857;'>🟢 Top: " & _vA & "</span><span style='color:#B45309;'>🟡 Med: " & _vB & "</span><span style='color:#B91C1C;'>🔴 Mej: " & _vC & "</span></div>" &
    "</div>" &
  "</div>" &
"</div>"
```

#### 🔹 `HTML_OKR_PnL_Waterfall_SVG`
- **Explicación:** Medida visual en HTML/SVG diseñada para el visual HTML Content con formato ejecutivo dinámico.
```dax
HTML_OKR_PnL_Waterfall_SVG =
VAR _vn = MAX(1, [Ventas Netas])
VAR _mb = [Margen Bruto]
VAR _mbSafe = MAX(1, _mb)
VAR _nom = [Costo Nomina Empresa]
VAR _log = [Costo Logistico Total]
VAR _mkt = [Inversion Marketing]
VAR _mer = [Costo Merma Vencimiento]
VAR _eb = [EBITDA Operativo]
VAR _wNom = INT(ROUND(MIN(100, MAX(4, DIVIDE(_nom, _mbSafe, 0) * 100)), 0))
VAR _wLog = INT(ROUND(MIN(100, MAX(4, DIVIDE(_log, _mbSafe, 0) * 100)), 0))
VAR _wMer = INT(ROUND(MIN(100, MAX(4, DIVIDE(_mer + _mkt, _mbSafe, 0) * 100)), 0))
VAR _wEB  = INT(ROUND(MIN(100, MAX(6, DIVIDE(ABS(_eb), _mbSafe, 0) * 100)), 0))
VAR _offNom = MAX(0, 100 - _wNom)
VAR _offLog = MAX(0, _offNom - _wLog)
VAR _offMer = MAX(0, _offLog - _wMer)
VAR _o1v = [% Cumplimiento Meta]
VAR _o2v = [% OTIF Entregas]
VAR _o3v = [% Visitas Presenciales GPS]
VAR _o4v = [% Recuperacion Cartera]
VAR _o1 = INT(ROUND(MIN(100, _o1v * 100), 0))
VAR _o2 = INT(ROUND(MIN(100, _o2v * 100), 0))
VAR _o3 = INT(ROUND(MIN(100, _o3v * 100), 0))
VAR _o4 = INT(ROUND(MIN(100, _o4v * 100), 0))
VAR _okr = [OKR Score Global]
VAR _ebCol = IF(_eb > 0, "#059669", "#DC2626")
VAR _ebBg  = IF(_eb > 0, "#DCFCE7", "#FEE2E2")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:14px 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:12px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:8px;flex-shrink:0;'>" &
    "<div>" &
      "<div style='font-size:15px;font-weight:900;color:#0F172A;'>🏛️ CASCADA P&amp;L EJECUTIVA &amp; TABLERO OKRs</div>" &
      "<div style='font-size:11px;color:#475569;font-weight:700;margin-top:2px;'>Puente real de <b>Margen Bruto (" & FORMAT([% Margen],"0.0%") & ")</b> hacia <b>EBITDA Operativo (" & FORMAT([% Margen EBITDA],"0.0%") & ")</b></div>" &
    "</div>" &
    "<span style='font-size:12px;font-weight:900;background:" & _ebBg & ";color:" & _ebCol & ";border:1.5px solid " & _ebCol & ";padding:4px 10px;border-radius:8px;'>EBITDA RD$ " & FORMAT(DIVIDE(_eb,1000000,0),"#,##0.0") & "M</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1.12fr 0.88fr;gap:16px;flex:1;padding-top:10px;min-height:0;'>" &
    -- COLUMNA IZQUIERDA: CASCADA WATERFALL P&L
    "<div style='display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='font-size:11.5px;font-weight:900;color:#334155;text-transform:uppercase;letter-spacing:0.3px;'>📉 Estructura P&amp;L (Cascada sobre Margen)</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>💰 Margen Bruto</b> <span style='color:#64748B;font-size:11px;'>(" & FORMAT(DIVIDE(_mb,_vn,0),"0.0%") & " Vta)</span></span><b style='color:#1E3A8A;'>RD$ " & FORMAT(DIVIDE(_mb,1000000,0),"#,##0.0") & "M</b></div>" &
        "<div style='background:#E2E8F0;height:14px;border-radius:6px;overflow:hidden;'><div style='background:linear-gradient(90deg,#1E3A8A,#2563EB);width:100%;height:100%;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>👥 (-) Nómina &amp; TSS</b> <span style='color:#64748B;font-size:11px;'>(" & FORMAT(DIVIDE(_nom,_vn,0),"0.0%") & ")</span></span><b style='color:#DC2626;'>-RD$ " & FORMAT(DIVIDE(_nom,1000000,0),"#,##0.0") & "M</b></div>" &
        "<div style='background:#F1F5F9;height:14px;border-radius:6px;overflow:hidden;position:relative;'><div style='background:#EF4444;position:absolute;left:" & _offNom & "%;width:" & _wNom & "%;height:100%;border-radius:4px;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>🚛 (-) Logística &amp; Flete</b> <span style='color:#64748B;font-size:11px;'>(" & FORMAT(DIVIDE(_log,_vn,0),"0.0%") & ")</span></span><b style='color:#D97706;'>-RD$ " & FORMAT(DIVIDE(_log,1000000,0),"#,##0.0") & "M</b></div>" &
        "<div style='background:#F1F5F9;height:14px;border-radius:6px;overflow:hidden;position:relative;'><div style='background:#F59E0B;position:absolute;left:" & _offLog & "%;width:" & _wLog & "%;height:100%;border-radius:4px;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>⏳ (-) Merma + Marketing</b> <span style='color:#64748B;font-size:11px;'>(" & FORMAT(DIVIDE(_mer+_mkt,_vn,0),"0.0%") & ")</span></span><b style='color:#EA580C;'>-RD$ " & FORMAT(DIVIDE(_mer+_mkt,1000000,0),"#,##0.0") & "M</b></div>" &
        "<div style='background:#F1F5F9;height:14px;border-radius:6px;overflow:hidden;position:relative;'><div style='background:#FB923C;position:absolute;left:" & _offMer & "%;width:" & _wMer & "%;height:100%;border-radius:4px;'></div></div>" &
      "</div>" &
      "<div style='background:" & _ebBg & ";border:1.5px solid " & _ebCol & ";border-radius:8px;padding:7px 10px;'>" &
        "<div style='display:flex;justify-content:space-between;font-size:13.5px;margin-bottom:4px;'><b style='color:#0F172A;'>💎 (=) EBITDA Operativo</b><b style='color:" & _ebCol & ";'>RD$ " & FORMAT(DIVIDE(_eb,1000000,0),"#,##0.0") & "M (" & FORMAT([% Margen EBITDA],"0.0%") & ")</b></div>" &
        "<div style='background:#FFFFFF;height:12px;border-radius:6px;overflow:hidden;'><div style='background:" & _ebCol & ";width:" & _wEB & "%;height:100%;border-radius:6px;'></div></div>" &
      "</div>" &
    "</div>" &
    -- COLUMNA DERECHA: OKRs ESTRATÉGICOS CON SEMÁFORO VS META
    "<div style='border-left:2px solid #E2E8F0;padding-left:14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='font-size:11.5px;font-weight:900;color:#334155;text-transform:uppercase;letter-spacing:0.3px;'>🎯 Progreso OKRs vs Meta</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>OKR 1 · Meta Com.</b> <span style='font-size:10.5px;color:#64748B;'>(Obj 100%)</span></span><b style='color:" & IF(_o1v>=1,"#059669",IF(_o1v>=0.9,"#D97706","#DC2626")) & ";'>" & FORMAT(_o1v,"0.0%") & "</b></div>" &
        "<div style='background:#E2E8F0;height:13px;border-radius:6px;overflow:hidden;'><div style='background:" & IF(_o1v>=1,"#10B981",IF(_o1v>=0.9,"#F59E0B","#EF4444")) & ";width:" & _o1 & "%;height:100%;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>OKR 2 · OTIF Flota</b> <span style='font-size:10.5px;color:#64748B;'>(Obj 85%)</span></span><b style='color:" & IF(_o2v>=0.85,"#059669",IF(_o2v>=0.78,"#D97706","#DC2626")) & ";'>" & FORMAT(_o2v,"0.0%") & "</b></div>" &
        "<div style='background:#E2E8F0;height:13px;border-radius:6px;overflow:hidden;'><div style='background:#2563EB;width:" & _o2 & "%;height:100%;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>OKR 3 · GPS Campo</b> <span style='font-size:10.5px;color:#64748B;'>(Obj 75%)</span></span><b style='color:" & IF(_o3v>=0.75,"#059669",IF(_o3v>=0.65,"#D97706","#DC2626")) & ";'>" & FORMAT(_o3v,"0.0%") & "</b></div>" &
        "<div style='background:#E2E8F0;height:13px;border-radius:6px;overflow:hidden;'><div style='background:#F59E0B;width:" & _o3 & "%;height:100%;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>OKR 4 · Cobro CxC</b> <span style='font-size:10.5px;color:#64748B;'>(Obj 94%)</span></span><b style='color:" & IF(_o4v>=0.94,"#059669",IF(_o4v>=0.88,"#D97706","#DC2626")) & ";'>" & FORMAT(_o4v,"0.0%") & "</b></div>" &
        "<div style='background:#E2E8F0;height:13px;border-radius:6px;overflow:hidden;'><div style='background:#7C3AED;width:" & _o4 & "%;height:100%;'></div></div>" &
      "</div>" &
      "<div style='background:#0F172A;color:#FFF;border-radius:8px;padding:7px 10px;display:flex;justify-content:space-between;align-items:center;'>" &
        "<span style='font-size:11.5px;font-weight:800;'>🏆 OKR SCORE GLOBAL</span>" &
        "<span style='font-size:15px;font-weight:900;color:#FACC15;'>" & FORMAT(_okr,"0.0%") & "</span>" &
      "</div>" &
    "</div>" &
  "</div>" &
"</div>"
```

#### 🔹 `HTML_Tooltip_Vendedor_HD`
- **Explicación:** Genera un tooltip enriquecido en HTML/SVG con ficha detallada del registro seleccionado.
```dax
HTML_Tooltip_Vendedor_HD =
VAR _nom = COALESCE(MINX(VALUES(Dim_Vendedores[Vendedor]), Dim_Vendedores[Vendedor]), "Vendedor")
VAR _foto = COALESCE(MINX(VALUES(Dim_Vendedores[Foto_URL]), Dim_Vendedores[Foto_URL]), "https://randomuser.me/api/portraits/men/75.jpg")
VAR _zona = COALESCE(MINX(VALUES(Dim_Vendedores[Micro_Zona_Exclusiva]), Dim_Vendedores[Micro_Zona_Exclusiva]), "Territorio RD")
VAR _ruta = COALESCE(MINX(VALUES(Dim_Vendedores[Codigo_Ruta]), Dim_Vendedores[Codigo_Ruta]), "RUT")
VAR _fuerza = COALESCE(MINX(VALUES(Dim_Vendedores[Tipo_Fuerza]), Dim_Vendedores[Tipo_Fuerza]), "Comercial")
VAR _cp = [% Cumplimiento Meta]
VAR _col = IF(_cp >= 1.0, "#10B981", IF(_cp >= 0.90, "#F59E0B", "#EF4444"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;font-family:Segoe UI,sans-serif;background:#FFF;border:2.5px solid #0F172A;border-top:7px solid " & _col & ";border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;'>" &
  "<div style='display:flex;gap:12px;align-items:center;border-bottom:1px solid #E2E8F0;padding-bottom:10px;margin-bottom:10px;'>" &
    "<img src='" & _foto & "' style='width:68px;height:68px;border-radius:50%;border:2.5px solid #0F172A;object-fit:cover;'/>" &
    "<div><div style='font-size:16px;font-weight:800;color:#0F172A;'>" & _nom & "</div>" &
    "<div style='font-size:11px;color:#475569;'>🛣️ " & _ruta & " · " & _fuerza & "</div>" &
    "<div style='font-size:11px;color:#1E3A8A;font-weight:700;'>📍 " & _zona & "</div></div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;'>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>VENTAS NETAS</div><div style='font-size:16px;font-weight:900;'>RD$ " & FORMAT(DIVIDE([Ventas Netas],1000000,0),"#,##0.0") & "M</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>CUMPL. META</div><div style='font-size:16px;font-weight:900;color:" & _col & ";'>" & FORMAT(_cp,"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>% MARGEN</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([% Margen],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>EFECTIVIDAD VIS.</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([% Efectividad Visitas],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>PRESENCIAL GPS</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([% Visitas Presenciales GPS],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>DIST. GPS PROM</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([Distancia GPS Prom Visita (m)],"#,##0") & " m</div></div>" &
  "</div>" &
  "<div style='margin-top:10px;font-size:11px;font-weight:700;color:#334155;display:flex;justify-content:space-between;'><span>" & [Semaforo Meta] & "</span><span>" & [Semaforo GPS] & "</span></div>" &
"</div>"
```

#### 🔹 `HTML_Tooltip_Chofer_HD`
- **Explicación:** Genera un tooltip enriquecido en HTML/SVG con ficha detallada del registro seleccionado.
```dax
HTML_Tooltip_Chofer_HD =
VAR _nom = COALESCE(MINX(VALUES(Dim_Choferes[Chofer]), Dim_Choferes[Chofer]), "Chofer")
VAR _foto = COALESCE(MINX(VALUES(Dim_Choferes[Foto_URL]), Dim_Choferes[Foto_URL]), "https://randomuser.me/api/portraits/men/45.jpg")
VAR _lic = COALESCE(MINX(VALUES(Dim_Choferes[Licencia_Tipo]), Dim_Choferes[Licencia_Tipo]), "Cat. 4")
VAR _ruta = COALESCE(MINX(VALUES(Dim_Choferes[Tipo_Ruta_Logistica]), Dim_Choferes[Tipo_Ruta_Logistica]), "CEDIS")
VAR _base = COALESCE(MINX(VALUES(Dim_Choferes[Base_Salida]), Dim_Choferes[Base_Salida]), "CEDIS SD")
VAR _reg = COALESCE(MINX(VALUES(Dim_Choferes[Macro_Region_Asignada]), Dim_Choferes[Macro_Region_Asignada]), "Nacional")
VAR _veh = COALESCE(MINX(VALUES(Dim_Choferes[Codigo_Vehiculo]), Dim_Choferes[Codigo_Vehiculo]), "Flota RD")
VAR _otif = COALESCE([% OTIF Entregas], 0)
VAR _col = IF(_otif >= 0.85, "#10B981", IF(_otif >= 0.78, "#F59E0B", "#EF4444"))
VAR _bgB = IF(_otif >= 0.85, "#ECFDF5", IF(_otif >= 0.78, "#FFFBEB", "#FEF2F2"))
VAR _pctBar = INT(ROUND(MIN(1, MAX(0, _otif)) * 100, 0))
VAR _desp = COALESCE([Total Despachos], 0)
VAR _gps = COALESCE([% Entregas GPS Verificadas], 0)
VAR _km = COALESCE([Km Recorridos CEDIS], 0)
VAR _ton = COALESCE([Peso Despachado Ton], 0)
VAR _fleteM = DIVIDE(COALESCE([Costo Logistico Total], 0), 1000000, 0)
VAR _desv = COALESCE([Desviacion GPS Entrega (m)], 0)
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;font-family:Segoe UI,sans-serif;background:#FFFFFF;border:3px solid #0F172A;border-top:8px solid " & _col & ";border-radius:12px;padding:18px 20px;box-sizing:border-box;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;'>" &
  "<div style='display:flex;gap:14px;align-items:center;justify-content:space-between;border-bottom:2px solid #E2E8F0;padding-bottom:12px;'>" &
    "<div style='display:flex;gap:14px;align-items:center;min-width:0;'>" &
      "<img src='" & _foto & "' style='width:86px;height:86px;border-radius:50%;border:3.5px solid " & _col & ";object-fit:cover;flex-shrink:0;box-shadow:0 4px 10px rgba(15,23,42,0.18);'/>" &
      "<div style='min-width:0;'>" &
        "<div style='font-size:21px;font-weight:900;color:#0F172A;line-height:1.15;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>🚛 " & _nom & "</div>" &
        "<div style='font-size:12.5px;color:#334155;font-weight:700;margin-top:4px;'>🪪 Lic. " & _lic & " · 🏢 " & _base & " · 🚚 " & _veh & "</div>" &
        "<div style='font-size:12.5px;color:#1E3A8A;font-weight:800;margin-top:3px;'>🛣️ " & _ruta & " · 📍 " & _reg & "</div>" &
      "</div>" &
    "</div>" &
    "<div style='background:" & _bgB & ";border:2px solid " & _col & ";border-radius:10px;padding:8px 14px;text-align:center;flex-shrink:0;'>" &
      "<div style='font-size:10px;font-weight:900;color:#475569;letter-spacing:0.6px;'>OTIF REAL</div>" &
      "<div style='font-size:23px;font-weight:900;color:" & _col & ";line-height:1.1;'>" & FORMAT(_otif,"0.0%") & "</div>" &
    "</div>" &
  "</div>" &
  "<div style='margin:6px 0 4px 0;'>" &
    "<div style='display:flex;justify-content:space-between;font-size:11px;font-weight:800;color:#475569;margin-bottom:4px;'><span>CUMPLIMIENTO OTIF EN RUTA</span><span>Meta Operativa: 85.0%</span></div>" &
    "<div style='width:100%;height:10px;background:#E2E8F0;border-radius:999px;overflow:hidden;'>" &
      "<div style='width:" & _pctBar & "%;height:100%;background:" & _col & ";border-radius:999px;'></div>" &
    "</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;'>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-left:5px solid #1E3A8A;border-radius:9px;padding:10px 12px;'><div style='font-size:11px;color:#475569;font-weight:800;letter-spacing:0.4px;'>📦 DESPACHOS</div><div style='font-size:21px;font-weight:900;color:#0F172A;margin-top:2px;'>" & FORMAT(_desp,"#,##0") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-left:5px solid " & _col & ";border-radius:9px;padding:10px 12px;'><div style='font-size:11px;color:#475569;font-weight:800;letter-spacing:0.4px;'>🎯 OTIF ENTREGAS</div><div style='font-size:21px;font-weight:900;color:" & _col & ";margin-top:2px;'>" & FORMAT(_otif,"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-left:5px solid #0EA5E9;border-radius:9px;padding:10px 12px;'><div style='font-size:11px;color:#475569;font-weight:800;letter-spacing:0.4px;'>📍 GPS VERIFICADO</div><div style='font-size:21px;font-weight:900;color:#0F172A;margin-top:2px;'>" & FORMAT(_gps,"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-left:5px solid #6366F1;border-radius:9px;padding:10px 12px;'><div style='font-size:11px;color:#475569;font-weight:800;letter-spacing:0.4px;'>🛣️ KM RECORRIDOS</div><div style='font-size:21px;font-weight:900;color:#0F172A;margin-top:2px;'>" & FORMAT(_km,"#,##0") & " km</div></div>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-left:5px solid #0D9488;border-radius:9px;padding:10px 12px;'><div style='font-size:11px;color:#475569;font-weight:800;letter-spacing:0.4px;'>⚖️ CARGA MOVIDA</div><div style='font-size:21px;font-weight:900;color:#0F172A;margin-top:2px;'>" & FORMAT(_ton,"#,##0.0") & " T</div></div>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-left:5px solid #F59E0B;border-radius:9px;padding:10px 12px;'><div style='font-size:11px;color:#475569;font-weight:800;letter-spacing:0.4px;'>💰 COSTO FLETE</div><div style='font-size:21px;font-weight:900;color:#0F172A;margin-top:2px;'>RD$ " & FORMAT(_fleteM,"#,##0.0") & "M</div></div>" &
  "</div>" &
  "<div style='background:#0F172A;color:#F8FAFC;border-radius:8px;padding:9px 14px;font-size:12.5px;font-weight:800;display:flex;justify-content:space-between;align-items:center;'><span>" & [Semaforo OTIF] & "</span><span style='color:#38BDF8;'>📡 Desviación GPS prom.: " & FORMAT(_desv,"#,##0") & " m</span></div>" &
"</div>"
```

#### 🔹 `HTML_Tooltip_Producto_HD`
- **Explicación:** Genera un tooltip enriquecido en HTML/SVG con ficha detallada del registro seleccionado.
```dax
HTML_Tooltip_Producto_HD =
VAR _nom = COALESCE(MINX(VALUES(Dim_Productos[Producto]), Dim_Productos[Producto]), "Producto")
VAR _cat = COALESCE(MINX(VALUES(Dim_Productos[Categoria]), Dim_Productos[Categoria]), "Categoría")
VAR _dgii = COALESCE(MINX(VALUES(Dim_Productos[Categoria_Fiscal_DGII]), Dim_Productos[Categoria_Fiscal_DGII]), "ITBIS")
VAR _rot = COALESCE(MINX(VALUES(Dim_Productos[Rotacion_ABC]), Dim_Productos[Rotacion_ABC]), "ABC")
VAR _vida = COALESCE(MINX(VALUES(Dim_Productos[Vida_Util_Dias]), Dim_Productos[Vida_Util_Dias]), 0)
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;font-family:Segoe UI,sans-serif;background:#FFF;border:2.5px solid #0F172A;border-top:7px solid #1E3A8A;border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;'>" &
  "<div style='border-bottom:1px solid #E2E8F0;padding-bottom:8px;margin-bottom:10px;'>" &
    "<div style='font-size:15px;font-weight:800;color:#0F172A;'>📦 " & _nom & "</div>" &
    "<div style='font-size:11px;color:#475569;'>🏷️ " & _cat & " · 🇩🇴 " & _dgii & " · ⏳ Vida Útil: " & _vida & " días (" & _rot & ")</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;'>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>VENTAS NETAS</div><div style='font-size:16px;font-weight:900;'>RD$ " & FORMAT(DIVIDE([Ventas Netas],1000000,0),"#,##0.0") & "M</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>% MARGEN</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([% Margen],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>PED→FACT</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([% Cumplimiento Pedido-Factura],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>STOCK CIERRE</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([Stock Final Unidades],"#,##0") & " uds</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>TASA MERMA</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([% Tasa Merma],"0.00%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>PARETO ACUM.</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([% Acumulado Pareto Producto],"0.0%") & "</div></div>" &
  "</div>" &
  "<div style='margin-top:10px;font-size:11px;font-weight:700;display:flex;justify-content:space-between;'><span>" & [Clase ABC Producto] & "</span><span>" & [Semaforo Stock] & "</span></div>" &
"</div>"
```

#### 🔹 `HTML_Tooltip_Cliente_HD`
- **Explicación:** Genera un tooltip enriquecido en HTML/SVG con ficha detallada del registro seleccionado.
```dax
HTML_Tooltip_Cliente_HD =
VAR _nom = COALESCE(MINX(VALUES(Dim_Clientes[Cliente]), Dim_Clientes[Cliente]), "Cliente")
VAR _tip = COALESCE(MINX(VALUES(Dim_Clientes[Tipo_Negocio]), Dim_Clientes[Tipo_Negocio]), "Negocio")
VAR _doc = COALESCE(MINX(VALUES(Dim_Clientes[RNC_Cedula]), Dim_Clientes[RNC_Cedula]), "RNC")
VAR _ecf = COALESCE(MINX(VALUES(Dim_Clientes[Tipo_Comprobante_Default]), Dim_Clientes[Tipo_Comprobante_Default]), "E31")
VAR _prv = COALESCE(MINX(VALUES(Dim_Clientes[Provincia]), Dim_Clientes[Provincia]), "RD")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;font-family:Segoe UI,sans-serif;background:#FFF;border:2.5px solid #0F172A;border-top:7px solid #7C3AED;border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;'>" &
  "<div style='border-bottom:1px solid #E2E8F0;padding-bottom:8px;margin-bottom:10px;'>" &
    "<div style='font-size:15px;font-weight:800;color:#0F172A;'>🏢 " & _nom & "</div>" &
    "<div style='font-size:11px;color:#475569;'>🏪 " & _tip & " · 📍 " & _prv & " · 🇩🇴 Doc: " & _doc & " (" & _ecf & ")</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;'>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>VENTAS NETAS</div><div style='font-size:16px;font-weight:900;'>RD$ " & FORMAT(DIVIDE([Ventas Netas],1000000,0),"#,##0.00") & "M</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>FACTURAS</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([Total Facturas],"#,##0") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>% MARGEN</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([% Margen],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>CARTERA PEND.</div><div style='font-size:16px;font-weight:900;'>RD$ " & FORMAT([Cartera Pendiente CxC],"#,##0") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>SALDO EN MORA</div><div style='font-size:16px;font-weight:900;color:#DC2626;'>RD$ " & FORMAT([Cartera en Mora],"#,##0") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:10.5px;color:#475569;font-weight:800;'>VISITAS CRM</div><div style='font-size:16px;font-weight:900;'>" & FORMAT([Total Visitas],"#,##0") & "</div></div>" &
  "</div>" &
  "<div style='margin-top:10px;font-size:11px;font-weight:700;display:flex;justify-content:space-between;'><span>" & [Cluster ML Cliente] & "</span><span>" & [Clase ABC Cliente] & "</span></div>" &
"</div>"
```

#### 🔹 `HTML_Perfil_Autor_JPV`
- **Explicación:** Medida visual en HTML/SVG diseñada para el visual HTML Content con formato ejecutivo dinámico.
```dax
HTML_Perfil_Autor_JPV =
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:flex;align-items:stretch;justify-content:center;background:transparent;'>" &
  "<div style='width:100%;height:100%;background:#FFFFFF;border:4px solid #000000;box-shadow:8px 8px 0 #000000;border-radius:16px;padding:30px 34px;box-sizing:border-box;color:#0F172A;display:grid;grid-template-columns:440px 1fr;gap:34px;overflow:hidden;'>" &
    "<div style='display:flex;flex-direction:column;justify-content:space-between;gap:18px;height:100%;min-height:0;'>" &
      "<div style='flex:1;min-height:0;background:linear-gradient(180deg,#E2E8F0 0%,#F8FAFC 100%);border:3.5px solid #000000;box-shadow:6px 6px 0 #000000;border-radius:14px;overflow:hidden;display:flex;align-items:flex-end;justify-content:center;'>" &
        "<img src='data:image/webp;base64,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' style='width:100%;height:100%;object-fit:cover;object-position:center top;display:block;'/>" &
      "</div>" &
      "<div style='background:#F8FAFC;border:3px solid #000000;box-shadow:5px 5px 0 #000000;border-radius:12px;padding:16px 18px;flex-shrink:0;'>" &
        "<div style='font-size:15px;font-weight:900;color:#000000;text-transform:uppercase;letter-spacing:0.5px;border-bottom:2.5px solid #000;padding-bottom:8px;margin-bottom:10px;'>🌐 Canales Oficiales</div>" &
        "<div style='display:flex;flex-direction:column;gap:8px;font-size:15.5px;font-weight:700;color:#0F172A;'>" &
          "<div>📺 YouTube: <b style='color:#DA291C;'>@JuancitoDevV</b></div>" &
          "<div>💻 GitHub: <b style='color:#1E3A8A;'>github.com/JUANCITOPENA</b></div>" &
          "<div>💼 LinkedIn: <b>Juancito Peña Vizcaíno</b></div>" &
          "<div>🐦 X / Twitter: <b style='color:#0369A1;'>@JuancitoPenaV</b></div>" &
        "</div>" &
      "</div>" &
    "</div>" &
    "<div style='display:flex;flex-direction:column;justify-content:space-between;gap:18px;height:100%;min-width:0;'>" &
      "<div style='border-bottom:3.5px solid #000000;padding-bottom:18px;'>" &
        "<div style='display:inline-block;background:#0F172A;color:#FACC15;font-size:13px;font-weight:900;padding:5px 14px;border-radius:6px;letter-spacing:0.6px;margin-bottom:10px;'>🏛️ ARQUITECTO &amp; CREADOR · DATAIADEV</div>" &
        "<h1 style='margin:0;font-size:44px;font-weight:900;color:#000000;line-height:1.08;letter-spacing:-0.5px;'>Ing. Juancito Peña Vizcaíno</h1>" &
        "<p style='margin:10px 0 16px 0;font-size:19.5px;color:#334155;font-weight:700;line-height:1.4;'>Arquitecto de Datos, Business Intelligence, Full Stack &amp; Líder I+D+i · Docente Universitario (Ingeniería en Sistemas O&amp;M, 15+ años de experiencia)</p>" &
        "<div style='display:flex;gap:10px;flex-wrap:wrap;'>" &
          "<span style='background:#000000;color:#FFFFFF;padding:7px 16px;font-size:14px;font-weight:900;border:2.5px solid #000;box-shadow:3px 3px 0 #000;'>Data Analyst &amp; BI Architect</span>" &
          "<span style='background:#DA291C;color:#FFFFFF;padding:7px 16px;font-size:14px;font-weight:900;border:2.5px solid #000;box-shadow:3px 3px 0 #000;'>Full Stack Dev</span>" &
          "<span style='background:#1D4ED8;color:#FFFFFF;padding:7px 16px;font-size:14px;font-weight:900;border:2.5px solid #000;box-shadow:3px 3px 0 #000;'>AI, RAG &amp; API Expert</span>" &
          "<span style='background:#FACC15;color:#000000;padding:7px 16px;font-size:14px;font-weight:900;border:2.5px solid #000;box-shadow:3px 3px 0 #000;'>Líder I+D+i</span>" &
        "</div>" &
      "</div>" &
      "<div style='flex:1;display:flex;flex-direction:column;justify-content:center;gap:16px;'>" &
        "<h2 style='margin:0;font-size:23px;font-weight:900;color:#000000;'>🚀 Arquitectura de Esta Solución Enterprise ERP + CRM + BI (RD)</h2>" &
        "<p style='margin:0;font-size:17.5px;line-height:1.62;color:#1E293B;font-weight:500;'>Solución modular <b>PBIP / PBIR + TMDL</b> conectada directamente a <b>SQL Server (ERP_CRM_CONSUMO_RD_PRO)</b> bajo modelado dimensional <b>Kimball Star Schema puro</b> (21 tablas · 40 relaciones activas sin ambigüedad · 166,756 registros). Integra de extremo a extremo la operación comercial, logística, financiera y fiscal de consumo masivo en República Dominicana.</p>" &
        "<p style='margin:0;font-size:17px;line-height:1.62;color:#334155;font-weight:500;'>Cubre las <b>32 provincias oficiales RD</b> con mapas coropléticos vectoriales, <b>50 vendedores</b> con ruteros exclusivos sin solapamiento, <b>32 choferes de flota</b>, <b>5,000 clientes</b> con RNC/Cédula DGII válidos, <b>Facturación Electrónica e-CF (Ley 32-23)</b>, auditoría GPS Haversine, inventario FEFO, Nómina RD (TSS/ISR), Marketing ROAS, Clustering ML, Pareto 80/20, OKRs y Cuadrantes de Coaching.</p>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:14px;'>" &
        "<div style='background:#EFF6FF;border:2.5px solid #000;box-shadow:4px 4px 0 #000;border-radius:10px;padding:12px 14px;text-align:center;'>" &
          "<div style='font-size:28px;font-weight:900;color:#1E3A8A;line-height:1.1;'>21</div>" &
          "<div style='font-size:13px;font-weight:800;color:#334155;margin-top:3px;'>Tablas Kimball</div>" &
        "</div>" &
        "<div style='background:#ECFDF5;border:2.5px solid #000;box-shadow:4px 4px 0 #000;border-radius:10px;padding:12px 14px;text-align:center;'>" &
          "<div style='font-size:28px;font-weight:900;color:#047857;line-height:1.1;'>166,756</div>" &
          "<div style='font-size:13px;font-weight:800;color:#334155;margin-top:3px;'>Registros SQL</div>" &
        "</div>" &
        "<div style='background:#FEF3C7;border:2.5px solid #000;box-shadow:4px 4px 0 #000;border-radius:10px;padding:12px 14px;text-align:center;'>" &
          "<div style='font-size:28px;font-weight:900;color:#B45309;line-height:1.1;'>32 Prov.</div>" &
          "<div style='font-size:13px;font-weight:800;color:#334155;margin-top:3px;'>Cobertura RD</div>" &
        "</div>" &
        "<div style='background:#F5F3FF;border:2.5px solid #000;box-shadow:4px 4px 0 #000;border-radius:10px;padding:12px 14px;text-align:center;'>" &
          "<div style='font-size:28px;font-weight:900;color:#6D28D9;line-height:1.1;'>153</div>" &
          "<div style='font-size:13px;font-weight:800;color:#334155;margin-top:3px;'>Medidas DAX</div>" &
        "</div>" &
      "</div>" &
      "<div style='background:#0F172A;color:#FFFFFF;border:3px solid #000;border-radius:10px;padding:13px 18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;'>" &
        "<span style='font-size:14px;font-weight:900;color:#FACC15;'>⚡ STACK TECNOLÓGICO:</span>" &
        "<span style='font-size:14.5px;font-weight:700;color:#F8FAFC;'>SQL Server · Power BI PBIP/PBIR/TMDL · DAX · Python · .NET / C# · Flutter · IA Generativa &amp; RAG · DGII e-CF</span>" &
      "</div>" &
    "</div>" &
  "</div>" &
"</div>"
```

#### 🔹 `HTML_Sidebar_Brand`
- **Explicación:** Medida visual en HTML/SVG diseñada para el visual HTML Content con formato ejecutivo dinámico.
```dax
HTML_Sidebar_Brand =
"<div style='font-family:Segoe UI,sans-serif;background:#0F172A;color:#FFFFFF;border-radius:10px;padding:12px;text-align:center;border-bottom:4px solid #DA291C;'>" &
  "<div style='font-size:20px;margin-bottom:2px;'>🇩🇴</div>" &
  "<div style='font-size:13px;font-weight:900;letter-spacing:0.5px;'>ERP · CRM · BI 360°</div>" &
  "<div style='font-size:10px;color:#94A3B8;margin-top:2px;'>Consumo &amp; Perecederos RD</div>" &
  "<div style='font-size:9px;color:#38BDF8;font-weight:700;margin-top:6px;'>SQL Server · 32 Provincias</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Sidebar_Brand`):**

![HTML_Sidebar_Brand](docs/screenshots/html_visuals/html_sidebar_brand.png)

#### 🔹 `HTML_Portada_Hero_KPIs`
- **Explicación:** Renderiza dinámicamente una tarjeta/tablero KPI en HTML/SVG para el visual HTML Content con indicadores y semáforos en vivo.
```dax
HTML_Portada_Hero_KPIs =
VAR _v = [Ventas Netas]
VAR _cp = [% Cumplimiento Meta]
VAR _mg = [% Margen]
VAR _ot = [% OTIF Entregas]
VAR _rec = [% Recuperacion Cartera]
VAR _cpCol = IF(_cp >= 1.00, "#34D399", IF(_cp >= 0.94, "#38BDF8", "#FBBF24"))
VAR _otCol = IF(_ot >= 0.88, "#34D399", IF(_ot >= 0.82, "#38BDF8", "#FBBF24"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:4px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:flex;flex-direction:column;justify-content:space-between;background:transparent;color:#FFFFFF;overflow:hidden;'>" &
  "<div>" &
    "<div style='display:inline-flex;align-items:center;gap:8px;background:rgba(15,23,42,0.82);border:1.5px solid #38BDF8;color:#38BDF8;font-size:12.5px;font-weight:900;padding:5px 14px;border-radius:20px;letter-spacing:0.8px;margin-bottom:12px;'>🇩🇴 PLATAFORMA ENTERPRISE ERP · CRM · BI 360° · REPÚBLICA DOMINICANA</div>" &
    "<div style='font-size:40px;font-weight:900;line-height:1.08;color:#FFFFFF;text-shadow:0 3px 14px rgba(0,0,0,0.65);letter-spacing:-0.5px;'>DISTRIBUIDORA NACIONAL DE<br/><span style='color:#38BDF8;'>CONSUMO &amp; PERECEDEROS RD</span></div>" &
    "<div style='margin-top:10px;font-size:16px;color:#E2E8F0;font-weight:600;line-height:1.4;max-width:980px;text-shadow:0 2px 8px rgba(0,0,0,0.6);'>Centro de Comando Ejecutivo: Ventas, Metas, Logística GPS, Cadena de Frío FEFO, Cumplimiento Fiscal DGII e-CF (Ley 32-23) &amp; Analítica Predictiva.</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:14px;'>" &
    "<div style='background:rgba(15,23,42,0.82);border:1.5px solid rgba(56,189,248,0.55);border-left:5px solid #38BDF8;border-radius:12px;padding:12px 14px;'>" &
      "<div style='font-size:11px;font-weight:800;color:#94A3B8;text-transform:uppercase;'>💰 Ventas Netas</div>" &
      "<div style='font-size:25px;font-weight:900;color:#FFFFFF;margin:2px 0;'>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</div>" &
      "<div style='font-size:11.5px;font-weight:800;color:" & _cpCol & ";'>🎯 Meta: " & FORMAT(_cp,"0.0%") & "</div>" &
    "</div>" &
    "<div style='background:rgba(15,23,42,0.82);border:1.5px solid rgba(167,139,250,0.55);border-left:5px solid #A78BFA;border-radius:12px;padding:12px 14px;'>" &
      "<div style='font-size:11px;font-weight:800;color:#94A3B8;text-transform:uppercase;'>📊 Margen &amp; Cobro</div>" &
      "<div style='font-size:25px;font-weight:900;color:#FFFFFF;margin:2px 0;'>" & FORMAT(_mg,"0.0%") & "</div>" &
      "<div style='font-size:11.5px;font-weight:800;color:#C4B5FD;'>🏦 Cobranza: " & FORMAT(_rec,"0.0%") & "</div>" &
    "</div>" &
    "<div style='background:rgba(15,23,42,0.82);border:1.5px solid rgba(52,211,153,0.55);border-left:5px solid #34D399;border-radius:12px;padding:12px 14px;'>" &
      "<div style='font-size:11px;font-weight:800;color:#94A3B8;text-transform:uppercase;'>🚛 OTIF &amp; Flota</div>" &
      "<div style='font-size:25px;font-weight:900;color:" & _otCol & ";margin:2px 0;'>" & FORMAT(_ot,"0.0%") & "</div>" &
      "<div style='font-size:11.5px;font-weight:800;color:#CBD5E1;'>📦 " & FORMAT([Total Despachos],"#,##0") & " despachos</div>" &
    "</div>" &
    "<div style='background:rgba(15,23,42,0.82);border:1.5px solid rgba(250,204,21,0.55);border-left:5px solid #FACC15;border-radius:12px;padding:12px 14px;'>" &
      "<div style='font-size:11px;font-weight:800;color:#94A3B8;text-transform:uppercase;'>🇩🇴 Cobertura RD</div>" &
      "<div style='font-size:25px;font-weight:900;color:#FACC15;margin:2px 0;'>32 Provincias</div>" &
      "<div style='font-size:11.5px;font-weight:800;color:#CBD5E1;'>5,000 Cli · 50 Ven · 32 Chof</div>" &
    "</div>" &
  "</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Portada_Hero_KPIs`):**

![HTML_Portada_Hero_KPIs](docs/screenshots/html_visuals/html_portada_hero_kpis.png)

#### 🔹 `HTML_Portada_Footer`
- **Explicación:** Medida visual en HTML/SVG diseñada para el visual HTML Content con formato ejecutivo dinámico.
```dax
HTML_Portada_Footer =
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 18px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:rgba(15,23,42,0.84);border:1.5px solid rgba(148,163,184,0.45);border-left:5px solid #FACC15;border-radius:10px;display:flex;align-items:center;justify-content:space-between;color:#F8FAFC;font-size:13px;'>" &
  "<div><b>🏛️ Ing. Juancito Peña Vizcaíno</b> · DataIADev · SQL Server <span style='color:#38BDF8;font-weight:800;'>(ERP_CRM_CONSUMO_RD_PRO)</span> · 21 Tablas Kimball · 166,756 Registros</div>" &
  "<div style='background:#1D4ED8;color:#FFFFFF;font-size:12px;font-weight:900;padding:5px 12px;border-radius:6px;white-space:nowrap;'>👆 Haz Ctrl+Clic en cualquier módulo para ingresar →</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Portada_Footer`):**

![HTML_Portada_Footer](docs/screenshots/html_visuals/html_portada_footer.png)

#### 🔹 `HTML_Tooltip_Top10_Productos`
- **Explicación:** Genera un tooltip enriquecido en HTML/SVG con ficha detallada del registro seleccionado.
```dax
HTML_Tooltip_Top10_Productos =
VAR _prov = IF(HASONEVALUE(Dim_Geografia_RD[Provincia]), VALUES(Dim_Geografia_RD[Provincia]), "Nacional")
VAR _reg = IF(HASONEVALUE(Dim_Geografia_RD[Macro_Region]), VALUES(Dim_Geografia_RD[Macro_Region]), "República Dominicana")
VAR _vTot = [Ventas Netas]
VAR _cpProv = [% Cumplimiento Meta]
VAR _base = FILTER(ADDCOLUMNS(VALUES(Dim_Productos[Producto]), "@v", [Ventas Netas]), [@v] > 0)
VAR _nProd = COUNTROWS(_base)
VAR _top = TOPN(10, _base, [@v], DESC)
VAR _t =
    ADDCOLUMNS(
        _top,
        "@rk", RANKX(_top, [@v], , DESC, Dense),
        "@cat", CALCULATE(MAX(Dim_Productos[Categoria])),
        "@q", [Unidades Vendidas],
        "@c", [Costo Ventas],
        "@m", [Margen Bruto],
        "@mt", [Meta Comercial],
        "@py", [Ventas Netas SPLY]
    )
VAR _sV = SUMX(_t, [@v])
VAR _sQ = SUMX(_t, [@q])
VAR _sC = SUMX(_t, [@c])
VAR _sM = SUMX(_t, [@m])
VAR _sMt = SUMX(_t, [@mt])
VAR _sPy = SUMX(_t, [@py])
VAR _sPm = DIVIDE(_sM, _sV, 0)
VAR _sPmt = DIVIDE(_sV, _sMt, 0)
VAR _sG = DIVIDE(_sV - _sPy, _sPy, 0)
VAR _share = DIVIDE(_sV, _vTot, 0)
VAR _cpCol = IF(_cpProv >= 1, "#059669", IF(_cpProv >= 0.94, "#1D4ED8", IF(_cpProv >= 0.85, "#D97706", "#DC2626")))
VAR _th = "padding:6px 7px;font-size:10.5px;font-weight:900;letter-spacing:0.3px;text-transform:uppercase;border-bottom:2.5px solid #0EA5E9;"
VAR _td = "padding:4.5px 7px;font-size:12px;line-height:1.2;border-bottom:1px solid #E2E8F0;white-space:nowrap;"
VAR _rows =
    CONCATENATEX(
        _t,
        VAR _v = [@v]
        VAR _q = [@q]
        VAR _c = [@c]
        VAR _m = [@m]
        VAR _mt = [@mt]
        VAR _py = [@py]
        VAR _pm = DIVIDE(_m, _v, 0)
        VAR _pmt = DIVIDE(_v, _mt, 0)
        VAR _g = DIVIDE(_v - _py, _py, 0)
        VAR _pmC = IF(_pm >= 0.26, "#059669", IF(_pm >= 0.22, "#D97706", "#DC2626"))
        VAR _pmB = IF(_pm >= 0.26, "#DCFCE7", IF(_pm >= 0.22, "#FEF3C7", "#FEE2E2"))
        VAR _mtC = IF(_pmt >= 1, "#059669", IF(_pmt >= 0.94, "#1D4ED8", IF(_pmt >= 0.85, "#D97706", "#DC2626")))
        VAR _bar = INT(ROUND(MIN(100, MAX(0, _pmt * 100)), 0))
        VAR _gTxt = IF(_py = 0, "<span style='color:#64748B;font-weight:800;'>● Nuevo</span>", IF(_g >= 0, "<span style='color:#059669;font-weight:900;'>▲ " & FORMAT(_g, "0.0%") & "</span>", "<span style='color:#DC2626;font-weight:900;'>▼ " & FORMAT(ABS(_g), "0.0%") & "</span>"))
        VAR _medal = SWITCH([@rk], 1, "🥇", 2, "🥈", 3, "🥉", "<span style='display:inline-block;width:20px;height:20px;line-height:20px;border-radius:50%;background:#E2E8F0;color:#0F172A;font-size:10.5px;font-weight:900;text-align:center;'>" & FORMAT([@rk], "0") & "</span>")
        RETURN
        "<tr style='background:" & IF(MOD([@rk], 2) = 0, "#F8FAFC", "#FFFFFF") & ";'>" &
          "<td style='" & _td & "text-align:center;font-size:14px;'>" & _medal & "</td>" &
          "<td style='" & _td & "max-width:230px;overflow:hidden;text-overflow:ellipsis;'><div style='font-weight:900;color:#0F172A;overflow:hidden;text-overflow:ellipsis;'>" & Dim_Productos[Producto] & "</div><div style='font-size:10px;color:#64748B;font-weight:700;line-height:1.1;'>🏷️ " & [@cat] & "</div></td>" &
          "<td style='" & _td & "text-align:right;font-weight:700;color:#334155;'>" & FORMAT(_q, "#,##0") & "</td>" &
          "<td style='" & _td & "text-align:right;font-weight:900;color:#1E3A8A;'>" & IF(_v >= 1000000, FORMAT(_v / 1000000, "#,##0.00") & "M", FORMAT(_v / 1000, "#,##0.0") & "K") & "</td>" &
          "<td style='" & _td & "text-align:right;color:#475569;font-weight:700;'>" & IF(_c >= 1000000, FORMAT(_c / 1000000, "#,##0.00") & "M", FORMAT(_c / 1000, "#,##0.0") & "K") & "</td>" &
          "<td style='" & _td & "text-align:right;font-weight:800;color:#0F172A;'>" & IF(_m >= 1000000, FORMAT(_m / 1000000, "#,##0.00") & "M", FORMAT(_m / 1000, "#,##0.0") & "K") & "</td>" &
          "<td style='" & _td & "text-align:center;'><span style='background:" & _pmB & ";color:" & _pmC & ";font-weight:900;font-size:11.5px;padding:2px 7px;border-radius:6px;'>" & FORMAT(_pm, "0.0%") & "</span></td>" &
          "<td style='" & _td & "text-align:right;color:#475569;font-weight:700;'>" & IF(_mt >= 1000000, FORMAT(_mt / 1000000, "#,##0.00") & "M", FORMAT(_mt / 1000, "#,##0.0") & "K") & "</td>" &
          "<td style='" & _td & "'><div style='display:flex;align-items:center;gap:5px;'><div style='flex:1;background:#E2E8F0;height:7px;border-radius:4px;overflow:hidden;'><div style='width:" & _bar & "%;height:100%;background:" & _mtC & ";'></div></div><span style='font-weight:900;color:" & _mtC & ";font-size:12px;min-width:44px;text-align:right;'>" & FORMAT(_pmt, "0.0%") & "</span></div></td>" &
          "<td style='" & _td & "text-align:right;font-size:12px;'>" & _gTxt & "</td>" &
        "</tr>",
        "",
        [@v], DESC
    )
RETURN
"<div style='width:100%;min-height:600px;margin:0;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:3px solid #0F172A;border-top:7px solid #1E3A8A;border-radius:12px;padding:11px 14px;box-sizing:border-box;display:flex;flex-direction:column;gap:8px;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #E2E8F0;padding-bottom:8px;flex-shrink:0;'>" &
    "<div>" &
      "<div style='font-size:18px;font-weight:900;color:#0F172A;line-height:1.15;'>📦 TOP 10 PRODUCTOS · <span style='color:#1E3A8A;'>📍 " & _prov & "</span></div>" &
      "<div style='font-size:12px;color:#475569;font-weight:700;margin-top:2px;'>🗺️ " & _reg & " · " & FORMAT(_nProd, "#,##0") & " SKUs con venta · El Top 10 concentra <b style='color:#1E3A8A;'>" & FORMAT(_share, "0.0%") & "</b> de los ingresos</div>" &
    "</div>" &
    "<div style='display:flex;gap:8px;flex-shrink:0;'>" &
      "<div style='background:#EFF6FF;border:2px solid #1E3A8A;border-radius:10px;padding:5px 11px;text-align:center;'><div style='font-size:9.5px;font-weight:900;color:#475569;'>VENTAS PROVINCIA</div><div style='font-size:16px;font-weight:900;color:#1E3A8A;'>RD$ " & FORMAT(_vTot / 1000000, "#,##0.00") & "M</div></div>" &
      "<div style='background:#F8FAFC;border:2px solid " & _cpCol & ";border-radius:10px;padding:5px 11px;text-align:center;'><div style='font-size:9.5px;font-weight:900;color:#475569;'>CUMPL. META</div><div style='font-size:16px;font-weight:900;color:" & _cpCol & ";'>" & FORMAT(_cpProv, "0.0%") & "</div></div>" &
    "</div>" &
  "</div>" &
  "<div style='flex:1;border:1.5px solid #CBD5E1;border-radius:10px;overflow:visible;'>" &
    "<table style='width:100%;border-collapse:collapse;table-layout:fixed;'>" &
      "<colgroup><col style='width:42px'/><col style='width:24%'/><col style='width:8%'/><col style='width:10%'/><col style='width:10%'/><col style='width:10%'/><col style='width:9%'/><col style='width:10%'/><col style='width:13%'/><col style='width:10%'/></colgroup>" &
      "<thead><tr style='background:#0F172A;color:#FFFFFF;'>" &
        "<th style='" & _th & "text-align:center;'>#</th>" &
        "<th style='" & _th & "text-align:left;'>Producto</th>" &
        "<th style='" & _th & "text-align:right;'>Cant.</th>" &
        "<th style='" & _th & "text-align:right;'>Ingresos</th>" &
        "<th style='" & _th & "text-align:right;'>Costos</th>" &
        "<th style='" & _th & "text-align:right;'>Margen</th>" &
        "<th style='" & _th & "text-align:center;'>% Marg.</th>" &
        "<th style='" & _th & "text-align:right;'>Meta</th>" &
        "<th style='" & _th & "text-align:center;'>% Meta</th>" &
        "<th style='" & _th & "text-align:right;'>Crec. YoY</th>" &
      "</tr></thead>" &
      "<tbody>" & _rows &
        "<tr style='background:#EFF6FF;border-top:2.5px solid #1E3A8A;'>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:center;font-weight:900;'>Σ</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;font-weight:900;color:#0F172A;'>TOTAL TOP 10</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:right;font-weight:900;'>" & FORMAT(_sQ, "#,##0") & "</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:right;font-weight:900;color:#1E3A8A;'>" & FORMAT(_sV / 1000000, "#,##0.00") & "M</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:right;font-weight:900;'>" & FORMAT(_sC / 1000000, "#,##0.00") & "M</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:right;font-weight:900;'>" & FORMAT(_sM / 1000000, "#,##0.00") & "M</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:center;font-weight:900;color:#1E3A8A;'>" & FORMAT(_sPm, "0.0%") & "</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:right;font-weight:900;'>" & FORMAT(_sMt / 1000000, "#,##0.00") & "M</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:center;font-weight:900;color:" & IF(_sPmt >= 1, "#059669", IF(_sPmt >= 0.94, "#1D4ED8", IF(_sPmt >= 0.85, "#D97706", "#DC2626"))) & ";'>" & FORMAT(_sPmt, "0.0%") & "</td>" &
          "<td style='padding:7px 7px;font-size:12.5px;text-align:right;font-weight:900;color:" & IF(_sG >= 0, "#059669", "#DC2626") & ";'>" & IF(_sG >= 0, "▲ ", "▼ ") & FORMAT(ABS(_sG), "0.0%") & "</td>" &
        "</tr>" &
      "</tbody>" &
    "</table>" &
  "</div>" &
  "<div style='background:#0F172A;color:#E2E8F0;border-radius:8px;padding:6px 11px;font-size:11px;font-weight:700;display:flex;justify-content:space-between;flex-shrink:0;'>" &
    "<span>💰 Montos en RD$ (K = miles · M = millones) · % Marg.: 🟢 &ge;26% 🟡 22–26% 🔴 &lt;22%</span>" &
    "<span style='color:#38BDF8;'>🎯 % Meta: 🟢 &ge;100% 🔵 94–99% 🟡 85–93% 🔴 &lt;85% · Crec. vs año anterior</span>" &
  "</div>" &
"</div>"
```

### 🗺️ 09. Geo-Mapas, Clusters, Cuadrante y Narrativa (26 medidas)

#### 🔹 `Provincias Activas` • **Formato:** `#,##0`
- **Explicación:** Conteo único (sin duplicados) de 'Provincias Activas' activos bajo los filtros seleccionados.
```dax
Provincias Activas =
COALESCE(CALCULATE(DISTINCTCOUNT(Dim_Geografia_RD[Codigo_Provincia]), Fact_Ventas), 0)
```

#### 🔹 `Clientes Activos` • **Formato:** `#,##0`
- **Explicación:** Conteo único (sin duplicados) de 'Clientes Activos' activos bajo los filtros seleccionados.
```dax
Clientes Activos =
COALESCE(DISTINCTCOUNT(Fact_Ventas[Codigo_Cliente]), 0)
```

#### 🔹 `Distancia Media CEDIS (Km)` • **Formato:** `#,##0.0`
- **Explicación:** Métrica analítica de la carpeta '09. Geo-Mapas, Clusters, Cuadrante y Narrativa' para soporte de decisiones ejecutivas.
```dax
Distancia Media CEDIS (Km) =
COALESCE(AVERAGE(Dim_Geografia_RD[Distancia_CEDIS_Km]), 0)
```

#### 🔹 `Dias Mora Promedio` • **Formato:** `#,##0.0`
- **Explicación:** Métrica de gestión de Cuentas por Cobrar (CxC), recuperación de cartera o exposición en mora.
```dax
Dias Mora Promedio =
COALESCE(AVERAGE(Fact_Gestion_Cobros[Dias_Mora]), 0)
```

#### 🔹 `Cluster Pago-Venta Cliente`
- **Explicación:** Segmentación analítica para ubicar clientes o vendedores en clusters/cuadrantes de desempeño.
```dax
Cluster Pago-Venta Cliente =
VAR _v = [Ventas Netas]
VAR _rec = [% Recuperacion Cartera]
VAR _mor = [Cartera en Mora]
RETURN
SWITCH(
    TRUE(),
    _v = 0, "⚪ Sin Ventas",
    _v >= 650000 && _rec >= 0.92 && _mor = 0, "🏆 C1: VIP Pago Puntual",
    _v >= 450000 && _rec >= 0.80, "💎 C2: Alto Volumen Crédito",
    _mor > 0 || _rec < 0.80, "⚠️ C3: Riesgo Mora / Pago Lento",
    "🌱 C4: Crecimiento / Oportunidad"
)
```

#### 🔹 `Cuadrante Vendedor`
- **Explicación:** Segmentación analítica para ubicar clientes o vendedores en clusters/cuadrantes de desempeño.
```dax
Cuadrante Vendedor =
VAR _cp = [% Cumplimiento Meta]
VAR _mg = [% Margen]
VAR _mgRef = COALESCE(CALCULATE([% Margen], ALLSELECTED(Dim_Vendedores)), 0.27)
RETURN
SWITCH(
    TRUE(),
    [Ventas Netas] = 0, "⚪ Sin Actividad",
    _cp >= 1.00 && _mg >= _mgRef, "🟢 Élite (Meta+ & Margen+)",
    _cp < 1.00 && _mg >= _mgRef, "🟣 Potencial (Margen+ / Meta-)",
    _cp >= 1.00 && _mg < _mgRef, "🟡 Volumen (Meta+ / Margen-)",
    "🔴 Alerta (Meta- & Margen-)"
)
```

#### 🔹 `HTML_Sidebar_Tooltip_Card`
- **Explicación:** Genera un tooltip enriquecido en HTML/SVG con ficha detallada del registro seleccionado.
```dax
HTML_Sidebar_Tooltip_Card =
VAR _v = [Ventas Netas]
VAR _cp = [% Cumplimiento Meta]
VAR _col = IF(_cp >= 1.00, "#34D399", IF(_cp >= 0.90, "#FBBF24", "#F87171"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px 14px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:linear-gradient(135deg,#0F172A 0%,#1E3A8A 100%);color:#FFF;border-radius:12px;border:2px solid #000;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'>" &
      "<span style='font-size:11px;font-weight:900;background:#FACC15;color:#0F172A;padding:3px 8px;border-radius:5px;'>📋 BRIEFING 360°</span>" &
      "<span style='font-size:16px;'>✨</span>" &
    "</div>" &
    "<div style='font-size:14px;font-weight:900;margin-top:8px;line-height:1.25;'>Resumen Ejecutivo Narrativo</div>" &
    "<div style='font-size:11px;color:#E2E8F0;margin-top:5px;line-height:1.35;'>Pasa el cursor aquí para ver <b>Top 5 Clientes, Vendedores y Productos</b> en vivo.</div>" &
  "</div>" &
  "<div style='border-top:1px solid rgba(255,255,255,0.25);padding-top:8px;'>" &
    "<div style='display:flex;justify-content:space-between;font-size:12px;'><span>Ventas:</span><b>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</b></div>" &
    "<div style='display:flex;justify-content:space-between;font-size:12px;margin-top:3px;'><span>Meta:</span><b style='color:" & _col & ";'>" & FORMAT(_cp,"0.0%") & "</b></div>" &
  "</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Sidebar_Tooltip_Card`):**

![HTML_Sidebar_Tooltip_Card](docs/screenshots/html_visuals/html_sidebar_tooltip_card.png)

#### 🔹 `HTML_KPI_GeoMapas_1x6`
- **Explicación:** Renderiza dinámicamente una tarjeta/tablero KPI en HTML/SVG para el visual HTML Content con indicadores y semáforos en vivo.
```dax
HTML_KPI_GeoMapas_1x6 =
VAR _prov = [Provincias Activas]
VAR _cli = [Clientes Activos]
VAR _v = [Ventas Netas]
VAR _vd = [Var % Ventas YoY]
VAR _vc = IF(_vd >= 0, "#059669", "#DC2626")
VAR _vb = IF(_vd >= 0, "#DCFCE7", "#FEE2E2")
VAR _otif = [% OTIF Entregas]
VAR _otc = IF(_otif >= 0.85, "#059669", IF(_otif >= 0.78, "#D97706", "#DC2626"))
VAR _otb = IF(_otif >= 0.85, "#DCFCE7", IF(_otif >= 0.78, "#FEF3C7", "#FEE2E2"))
VAR _gps = [% Visitas Presenciales GPS]
VAR _gpc = IF(_gps >= 0.75, "#059669", IF(_gps >= 0.65, "#D97706", "#DC2626"))
VAR _gpb = IF(_gps >= 0.75, "#DCFCE7", IF(_gps >= 0.65, "#FEF3C7", "#FEE2E2"))
VAR _km = [Distancia Media CEDIS (Km)]
VAR _fl = [% Costo Logistico s/Venta]
VAR _flc = IF(_fl <= 0.04, "#059669", IF(_fl <= 0.06, "#D97706", "#DC2626"))
VAR _flb = IF(_fl <= 0.04, "#DCFCE7", IF(_fl <= 0.06, "#FEF3C7", "#FEE2E2"))
VAR _rec = [% Recuperacion Cartera]
VAR _rc = IF(_rec >= 0.94, "#059669", IF(_rec >= 0.88, "#D97706", "#DC2626"))
VAR _rb = IF(_rec >= 0.94, "#DCFCE7", IF(_rec >= 0.88, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;'>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #1E3A8A;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Cobertura RD</span><span style='font-size:17px;'>🗺️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_prov,"#,##0") & " / 32 <span style='font-size:13px;font-weight:700;color:#475569;'>Prov</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;font-weight:600;'>Clientes Activos</span><span style='background:#DBEAFE;color:#1E40AF;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_cli,"#,##0") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _vc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Ventas Territorio</span><span style='font-size:17px;'>💰</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Meta: <b>" & FORMAT([% Cumplimiento Meta],"0.0%") & "</b></span><span style='background:" & _vb & ";color:" & _vc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & IF(_vd<0,"▼ ","▲ ") & FORMAT(_vd,"+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _otc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>OTIF Logístico</span><span style='font-size:17px;'>🚛</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_otif,"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Envíos: <b>" & FORMAT([Total Despachos],"#,##0") & "</b></span><span style='background:" & _otb & ";color:" & _otc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>Meta 85%</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _gpc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Presencial GPS</span><span style='font-size:17px;'>🛰️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_gps,"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Desvío Ent.:</span><span style='background:" & _gpb & ";color:" & _gpc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT([Desviacion GPS Entrega (m)],"#,##0") & " m</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _flc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Dist. &amp; Flete CEDIS</span><span style='font-size:17px;'>⛽</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_km,"#,##0") & " <span style='font-size:13px;font-weight:700;color:#475569;'>km prom</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Flete s/Venta:</span><span style='background:" & _flb & ";color:" & _flc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_fl,"0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _rc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Cobro Territorial</span><span style='font-size:17px;'>🏦</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_rec,"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Mora: <b>" & FORMAT([% Morosidad Cartera],"0.0%") & "</b></span><span style='background:" & _rb & ";color:" & _rc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>Diff 0.00</span></div>" &
  "</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_KPI_GeoMapas_1x6`):**

![HTML_KPI_GeoMapas_1x6](docs/screenshots/html_visuals/html_kpi_geomapas_1x6.png)

#### 🔹 `HTML_Insight_GeoMapas`
- **Explicación:** Genera un bloque de narrativa ejecutiva dinámica en HTML que resume hallazgos clave según los filtros activos.
```dax
HTML_Insight_GeoMapas =
VAR _topProv = COALESCE(MAXX(TOPN(1, VALUES(Dim_Geografia_RD[Provincia]), [Ventas Netas], DESC), Dim_Geografia_RD[Provincia]), "N/D")
VAR _topReg = COALESCE(MAXX(TOPN(1, VALUES(Dim_Geografia_RD[Macro_Region]), [Ventas Netas], DESC), Dim_Geografia_RD[Macro_Region]), "N/D")
VAR _bestOtif = COALESCE(MAXX(TOPN(1, FILTER(VALUES(Dim_Geografia_RD[Provincia]), [Total Despachos] > 0), [% OTIF Entregas], DESC), Dim_Geografia_RD[Provincia]), "N/D")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-left:6px solid #0284C7;border-radius:8px;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:#0F172A;'>" &
  "<div><b>🗺️ INTELIGENCIA GEO-TERRITORIAL RD:</b> Región motor: <b style='color:#1E3A8A;'>" & _topReg & "</b> · Plaza #1: <b>📍 " & _topProv & "</b> · Mejor OTIF: <b style='color:#059669;'>🚛 " & _bestOtif & "</b> · Cobertura sobre <b>" & FORMAT([Provincias Activas],"#,##0") & " provincias</b> y <b>" & FORMAT([Clientes Activos],"#,##0") & " clientes GPS</b>.</div>" &
  "<div style='font-size:11.5px;font-weight:800;background:#E0F2FE;color:#0369A1;padding:4px 10px;border-radius:6px;white-space:nowrap;margin-left:12px;'>👆 Clic en Mapa/Botones filtra todo · Hover → Briefing 360°</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Insight_GeoMapas`):**

![HTML_Insight_GeoMapas](docs/screenshots/html_visuals/html_insight_geomapas.png)

#### 🔹 `HTML_KPI_Analitica_Avanzada_1x6`
- **Explicación:** Renderiza dinámicamente una tarjeta/tablero KPI en HTML/SVG para el visual HTML Content con indicadores y semáforos en vivo.
```dax
HTML_KPI_Analitica_Avanzada_1x6 =
VAR _cli = [Clientes Activos]
VAR _tkt = [Ticket Promedio]
VAR _c1 = COUNTROWS(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] >= 650000 && [% Recuperacion Cartera] >= 0.92 && [Cartera en Mora] = 0))
VAR _c3 = COUNTROWS(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] > 0 && ([Cartera en Mora] > 0 || [% Recuperacion Cartera] < 0.80)))
VAR _dm = [Dias Mora Promedio]
VAR _dmc = IF(_dm <= 8, "#059669", IF(_dm <= 18, "#D97706", "#DC2626"))
VAR _dmb = IF(_dm <= 8, "#DCFCE7", IF(_dm <= 18, "#FEF3C7", "#FEE2E2"))
VAR _rec = [% Recuperacion Cartera]
VAR _rc = IF(_rec >= 0.94, "#059669", IF(_rec >= 0.88, "#D97706", "#DC2626"))
VAR _rb = IF(_rec >= 0.94, "#DCFCE7", IF(_rec >= 0.88, "#FEF3C7", "#FEE2E2"))
VAR _mor = [Cartera en Mora]
VAR _mc = IF([% Morosidad Cartera] <= 0.25, "#059669", IF([% Morosidad Cartera] <= 0.45, "#D97706", "#DC2626"))
VAR _mb = IF([% Morosidad Cartera] <= 0.25, "#DCFCE7", IF([% Morosidad Cartera] <= 0.45, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;'>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #1E3A8A;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Clientes Activos</span><span style='font-size:17px;'>🏢</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_cli,"#,##0") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Ticket Prom:</span><span style='background:#DBEAFE;color:#1E40AF;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>RD$ " & FORMAT(_tkt,"#,##0") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #059669;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>VIP Pago Puntual</span><span style='font-size:17px;'>🏆</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#065F46;'>" & FORMAT(_c1,"#,##0") & " <span style='font-size:13px;'>cli</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Alto Monto · 0 Mora</span><span style='background:#DCFCE7;color:#065F46;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>C1 Élite</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _mc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Riesgo Mora</span><span style='font-size:17px;'>⚠️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#991B1B;'>" & FORMAT(_c3,"#,##0") & " <span style='font-size:13px;'>cli</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'><b>RD$ " & FORMAT(DIVIDE(_mor,1000000,0),"#,##0.0") & "M</b></span><span style='background:" & _mb & ";color:" & _mc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT([% Morosidad Cartera],"0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _dmc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Días Mora Prom.</span><span style='font-size:17px;'>⏳</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_dm,"#,##0.0") & " <span style='font-size:13px;color:#475569;'>días</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Control Crédito</span><span style='background:" & _dmb & ";color:" & _dmc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>Aging CxC</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _rc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Tasa Cobranza</span><span style='font-size:17px;'>🏦</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_rec,"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Cobrado:</span><span style='background:" & _rb & ";color:" & _rc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>RD$ " & FORMAT(DIVIDE([Monto Cobrado CxC],1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #7C3AED;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Margen &amp; e-CF</span><span style='font-size:17px;'>💎</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT([% Margen],"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Facturas e-CF:</span><span style='background:#EDE9FE;color:#5B21B6;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT([Total Facturas],"#,##0") & "</span></div>" &
  "</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_KPI_Analitica_Avanzada_1x6`):**

![HTML_KPI_Analitica_Avanzada_1x6](docs/screenshots/html_visuals/html_kpi_analitica_1x6.png)

#### 🔹 `HTML_Insight_Analitica_Clusters`
- **Explicación:** Genera un bloque de narrativa ejecutiva dinámica en HTML que resume hallazgos clave según los filtros activos.
```dax
HTML_Insight_Analitica_Clusters =
VAR _topNeg = COALESCE(MAXX(TOPN(1, VALUES(Dim_Clientes[Tipo_Negocio]), [Ventas Netas], DESC), Dim_Clientes[Tipo_Negocio]), "N/D")
VAR _topCat = COALESCE(MAXX(TOPN(1, VALUES(Dim_Productos[Categoria]), [Ventas Netas], DESC), Dim_Productos[Categoria]), "N/D")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-left:6px solid #7C3AED;border-radius:8px;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:#0F172A;'>" &
  "<div><b>🔬 ANALÍTICA AVANZADA &amp; CLUSTERS:</b> Canal motor: <b style='color:#1E3A8A;'>🏪 " & _topNeg & "</b> · Categoría más caliente: <b style='color:#7C3AED;'>🔥 " & _topCat & "</b> · Cobranza en <b>" & FORMAT([% Recuperacion Cartera],"0.0%") & "</b> con saldo pendiente de <b>RD$ " & FORMAT(DIVIDE([Cartera Pendiente CxC],1000000,0),"#,##0.0") & "M</b>.</div>" &
  "<div style='font-size:11.5px;font-weight:800;background:#EDE9FE;color:#5B21B6;padding:4px 10px;border-radius:6px;white-space:nowrap;margin-left:12px;'>👆 Usa botones superiores o Scatter para filtrar Heatmap &amp; Clusters</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Insight_Analitica_Clusters`):**

![HTML_Insight_Analitica_Clusters](docs/screenshots/html_visuals/html_insight_analitica.png)

#### 🔹 `HTML_Heatmap_Region_Categoria`
- **Explicación:** Medida visual en HTML/SVG diseñada para el visual HTML Content con formato ejecutivo dinámico.
```dax
HTML_Heatmap_Region_Categoria =
VAR _cats = VALUES(Dim_Productos[Categoria])
VAR _regs = VALUES(Dim_Geografia_RD[Macro_Region])
VAR _maxCell = MAX(1, MAXX(CROSSJOIN(_regs, _cats), CALCULATE([Ventas Netas])))
VAR _hdrCols =
    CONCATENATEX(
        _cats,
        "<th style='padding:8px 5px;background:#0F172A;color:#FFFFFF;font-size:11px;font-weight:800;text-align:center;border:1px solid #334155;'>" & Dim_Productos[Categoria] & "</th>",
        "",
        Dim_Productos[Categoria], ASC
    )
VAR _bodyRows =
    CONCATENATEX(
        _regs,
        VAR _rName = Dim_Geografia_RD[Macro_Region]
        VAR _rTot = CALCULATE([Ventas Netas])
        VAR _cells =
            CONCATENATEX(
                _cats,
                VAR _val = CALCULATE([Ventas Netas])
                VAR _mg = CALCULATE([% Margen])
                VAR _ratio = DIVIDE(_val, _maxCell, 0)
                VAR _bg =
                    SWITCH(
                        TRUE(),
                        _val = 0, "#F8FAFC",
                        _ratio >= 0.78, "#1E3A8A",
                        _ratio >= 0.55, "#2563EB",
                        _ratio >= 0.32, "#60A5FA",
                        _ratio >= 0.14, "#BFDBFE",
                        "#EFF6FF"
                    )
                VAR _fg = IF(_ratio >= 0.55, "#FFFFFF", "#0F172A")
                VAR _subFg = IF(_ratio >= 0.55, "#DBEAFE", "#334155")
                RETURN
                "<td style='background:" & _bg & ";color:" & _fg & ";padding:8px 4px;text-align:center;border:1px solid #CBD5E1;'>" &
                  "<div style='font-size:13px;font-weight:900;'>RD$ " & FORMAT(DIVIDE(_val,1000000,0),"#,##0.0") & "M</div>" &
                  "<div style='font-size:10.5px;font-weight:700;color:" & _subFg & ";margin-top:2px;'>Mg " & FORMAT(_mg,"0.0%") & "</div>" &
                "</td>",
                "",
                Dim_Productos[Categoria], ASC
            )
        RETURN
        "<tr>" &
          "<td style='padding:8px 10px;background:#F1F5F9;color:#0F172A;font-size:11.5px;font-weight:900;border:1px solid #CBD5E1;white-space:nowrap;'>🗺️ " & _rName & "</td>" &
          _cells &
          "<td style='padding:8px 8px;background:#0F172A;color:#FACC15;font-size:12px;font-weight:900;text-align:right;border:1px solid #334155;white-space:nowrap;'>RD$ " & FORMAT(DIVIDE(_rTot,1000000,0),"#,##0.0") & "M</td>" &
        "</tr>",
        "",
        [Ventas Netas], DESC
    )
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px 14px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:6px;margin-bottom:8px;flex-shrink:0;'>" &
    "<span style='font-size:14px;font-weight:900;color:#0F172A;'>🔥 MAPA DE CALOR (HEATMAP): MACRO-REGIÓN × CATEGORÍA</span>" &
    "<span style='font-size:10.5px;font-weight:800;color:#334155;'>Escala: <span style='background:#EFF6FF;padding:2px 6px;border:1px solid #CBD5E1;'>Bajo</span> → <span style='background:#60A5FA;color:#0F172A;padding:2px 6px;'>Medio</span> → <span style='background:#1E3A8A;color:#FFF;padding:2px 6px;'>Máximo</span></span>" &
  "</div>" &
  "<div style='flex:1;min-height:0;display:flex;align-items:stretch;'>" &
    "<table style='width:100%;height:100%;border-collapse:collapse;table-layout:fixed;'>" &
      "<thead><tr>" &
        "<th style='padding:8px 10px;background:#0F172A;color:#FFF;font-size:11px;font-weight:800;text-align:left;border:1px solid #334155;width:155px;'>Macro-Región</th>" &
        _hdrCols &
        "<th style='padding:8px 8px;background:#1E3A8A;color:#FFF;font-size:11px;font-weight:800;text-align:right;border:1px solid #334155;width:96px;'>Total RD$</th>" &
      "</tr></thead>" &
      "<tbody>" & _bodyRows & "</tbody>" &
    "</table>" &
  "</div>" &
  "<div style='margin-top:8px;font-size:11px;color:#334155;font-weight:700;flex-shrink:0;'>💡 Cada celda cruza <b>Ventas Netas (RD$ M)</b> + <b>% Margen</b> para identificar focos calientes de alta rentabilidad por territorio.</div>" &
"</div>"
```

#### 🔹 `HTML_Clusters_Ventas_Pagos`
- **Explicación:** Medida visual en HTML/SVG diseñada para el visual HTML Content con formato ejecutivo dinámico.
```dax
HTML_Clusters_Ventas_Pagos =
VAR _totV = MAX(1, [Ventas Netas])
VAR _tCli =
    ADDCOLUMNS(
        VALUES(Dim_Clientes[Codigo_Cliente]),
        "_v", [Ventas Netas],
        "_rec", [% Recuperacion Cartera],
        "_mor", [Cartera en Mora]
    )
VAR _g1 = FILTER(_tCli, [_v] >= 650000 && [_rec] >= 0.92 && [_mor] = 0)
VAR _g2 = FILTER(_tCli, NOT([_v] >= 650000 && [_rec] >= 0.92 && [_mor] = 0) && [_v] >= 450000 && [_rec] >= 0.80)
VAR _g3 = FILTER(_tCli, [_v] > 0 && NOT([_v] >= 450000 && [_rec] >= 0.80) && ([_mor] > 0 || [_rec] < 0.80))
VAR _g4 = FILTER(_tCli, [_v] > 0 && [_v] < 450000 && [_mor] = 0 && [_rec] >= 0.80)
VAR _n1 = COUNTROWS(_g1) VAR _v1 = COALESCE(SUMX(_g1, [_v]), 0)
VAR _n2 = COUNTROWS(_g2) VAR _v2 = COALESCE(SUMX(_g2, [_v]), 0) VAR _m2 = COALESCE(SUMX(_g2, [_mor]), 0)
VAR _n3 = COUNTROWS(_g3) VAR _v3 = COALESCE(SUMX(_g3, [_v]), 0) VAR _m3 = COALESCE(SUMX(_g3, [_mor]), 0)
VAR _n4 = COUNTROWS(_g4) VAR _v4 = COALESCE(SUMX(_g4, [_v]), 0)
VAR _p1 = ROUND(DIVIDE(_v1, _totV, 0) * 100, 1)
VAR _p2 = ROUND(DIVIDE(_v2, _totV, 0) * 100, 1)
VAR _p3 = ROUND(DIVIDE(_v3, _totV, 0) * 100, 1)
VAR _p4 = ROUND(DIVIDE(_v4, _totV, 0) * 100, 1)
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px 14px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:6px;margin-bottom:10px;flex-shrink:0;'>" &
    "<span style='font-size:14px;font-weight:900;color:#0F172A;'>🤖 CLUSTERING DE CLIENTES: VENTAS × PAGOS × MORA</span>" &
    "<span style='font-size:11px;font-weight:800;background:#EDE9FE;color:#5B21B6;padding:3px 9px;border-radius:8px;'>4 Segmentos ML</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;'>" &
    "<div style='background:#ECFDF5;border:2px solid #10B981;border-radius:10px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='display:flex;justify-content:space-between;align-items:center;'><b style='color:#065F46;font-size:13px;'>🏆 C1: VIP Pago Puntual</b><span style='background:#047857;color:#FFF;font-size:11px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_n1,"#,##0") & " cli</span></div>" &
      "<div style='font-size:22px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v1,1000000,0),"#,##0.0") & "M <span style='font-size:13px;color:#059669;'>(" & FORMAT(_p1,"0.0") & "%)</span></div>" &
      "<div style='background:#A7F3D0;height:9px;border-radius:5px;overflow:hidden;'><div style='background:#059669;width:" & FORMAT(MIN(100,_p1),"0") & "%;height:100%;'></div></div>" &
      "<div style='font-size:11px;color:#065F46;font-weight:700;'>✅ 0 Mora · Fidelizar, rebates volumen &amp; prioridad stock</div>" &
    "</div>" &
    "<div style='background:#EFF6FF;border:2px solid #2563EB;border-radius:10px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='display:flex;justify-content:space-between;align-items:center;'><b style='color:#1E3A8A;font-size:13px;'>💎 C2: Alto Volumen Crédito</b><span style='background:#1E3A8A;color:#FFF;font-size:11px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_n2,"#,##0") & " cli</span></div>" &
      "<div style='font-size:22px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v2,1000000,0),"#,##0.0") & "M <span style='font-size:13px;color:#1D4ED8;'>(" & FORMAT(_p2,"0.0") & "%)</span></div>" &
      "<div style='background:#BFDBFE;height:9px;border-radius:5px;overflow:hidden;'><div style='background:#2563EB;width:" & FORMAT(MIN(100,_p2),"0") & "%;height:100%;'></div></div>" &
      "<div style='font-size:11px;color:#1E3A8A;font-weight:700;'>💳 Mora: RD$ " & FORMAT(DIVIDE(_m2,1000000,0),"#,##0.0") & "M · Incentivar pronto pago &amp; cupo</div>" &
    "</div>" &
    "<div style='background:#FEF2F2;border:2px solid #EF4444;border-radius:10px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='display:flex;justify-content:space-between;align-items:center;'><b style='color:#991B1B;font-size:13px;'>⚠️ C3: Riesgo Mora / Lento</b><span style='background:#B91C1C;color:#FFF;font-size:11px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_n3,"#,##0") & " cli</span></div>" &
      "<div style='font-size:22px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v3,1000000,0),"#,##0.0") & "M <span style='font-size:13px;color:#DC2626;'>(" & FORMAT(_p3,"0.0") & "%)</span></div>" &
      "<div style='background:#FECACA;height:9px;border-radius:5px;overflow:hidden;'><div style='background:#DC2626;width:" & FORMAT(MIN(100,_p3),"0") & "%;height:100%;'></div></div>" &
      "<div style='font-size:11px;color:#991B1B;font-weight:700;'>🚨 Mora: RD$ " & FORMAT(DIVIDE(_m3,1000000,0),"#,##0.0") & "M · Bloqueo preventivo &amp; cobro en ruta</div>" &
    "</div>" &
    "<div style='background:#F5F3FF;border:2px solid #7C3AED;border-radius:10px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='display:flex;justify-content:space-between;align-items:center;'><b style='color:#5B21B6;font-size:13px;'>🌱 C4: Crecimiento Sano</b><span style='background:#6D28D9;color:#FFF;font-size:11px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_n4,"#,##0") & " cli</span></div>" &
      "<div style='font-size:22px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v4,1000000,0),"#,##0.0") & "M <span style='font-size:13px;color:#7C3AED;'>(" & FORMAT(_p4,"0.0") & "%)</span></div>" &
      "<div style='background:#DDD6FE;height:9px;border-radius:5px;overflow:hidden;'><div style='background:#7C3AED;width:" & FORMAT(MIN(100,_p4),"0") & "%;height:100%;'></div></div>" &
      "<div style='font-size:11px;color:#5B21B6;font-weight:700;'>🚀 Pago puntual · Cross-selling de combos perecederos</div>" &
    "</div>" &
  "</div>" &
"</div>"
```

#### 🔹 `HTML_KPI_Cuadrante_Vendedores_1x6`
- **Explicación:** Renderiza dinámicamente una tarjeta/tablero KPI en HTML/SVG para el visual HTML Content con indicadores y semáforos en vivo.
```dax
HTML_KPI_Cuadrante_Vendedores_1x6 =
VAR _mgRef = COALESCE(CALCULATE([% Margen], ALLSELECTED(Dim_Vendedores)), 0.27)
VAR _tV =
    ADDCOLUMNS(
        VALUES(Dim_Vendedores[Codigo_Vendedor]),
        "_v", [Ventas Netas],
        "_cp", [% Cumplimiento Meta],
        "_mg", [% Margen]
    )
VAR _qG = FILTER(_tV, [_v] > 0 && [_cp] >= 1.00 && [_mg] >= _mgRef)
VAR _qP = FILTER(_tV, [_v] > 0 && [_cp] < 1.00 && [_mg] >= _mgRef)
VAR _qY = FILTER(_tV, [_v] > 0 && [_cp] >= 1.00 && [_mg] < _mgRef)
VAR _qR = FILTER(_tV, [_v] > 0 && [_cp] < 1.00 && [_mg] < _mgRef)
VAR _nG = COUNTROWS(_qG) VAR _vG = COALESCE(SUMX(_qG, [_v]), 0)
VAR _nP = COUNTROWS(_qP) VAR _vP = COALESCE(SUMX(_qP, [_v]), 0)
VAR _nY = COUNTROWS(_qY) VAR _vY = COALESCE(SUMX(_qY, [_v]), 0)
VAR _nR = COUNTROWS(_qR) VAR _vR = COALESCE(SUMX(_qR, [_v]), 0)
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;'>" &
  "<div style='background:#ECFDF5;border:2px solid #10B981;border-left:7px solid #047857;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:900;color:#065F46;'>🟢 VERDE · ÉLITE</span><span style='font-size:17px;'>🏆</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#065F46;'>" & FORMAT(_nG,"#,##0") & " <span style='font-size:13px;'>ven</span></div>" &
    "<div style='border-top:1px solid #A7F3D0;padding-top:5px;display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:#047857;'><span>Meta+ Mg+</span><span>RD$ " & FORMAT(DIVIDE(_vG,1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#F5F3FF;border:2px solid #7C3AED;border-left:7px solid #6D28D9;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:900;color:#5B21B6;'>🟣 PÚRPURA · POTENCIAL</span><span style='font-size:17px;'>💎</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#5B21B6;'>" & FORMAT(_nP,"#,##0") & " <span style='font-size:13px;'>ven</span></div>" &
    "<div style='border-top:1px solid #DDD6FE;padding-top:5px;display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:#6D28D9;'><span>Mg+ / Meta-</span><span>RD$ " & FORMAT(DIVIDE(_vP,1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFFBEB;border:2px solid #F59E0B;border-left:7px solid #B45309;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:900;color:#92400E;'>🟡 AMARILLO · VOLUMEN</span><span style='font-size:17px;'>⚡</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#92400E;'>" & FORMAT(_nY,"#,##0") & " <span style='font-size:13px;'>ven</span></div>" &
    "<div style='border-top:1px solid #FDE68A;padding-top:5px;display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:#B45309;'><span>Meta+ / Mg-</span><span>RD$ " & FORMAT(DIVIDE(_vY,1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FEF2F2;border:2px solid #EF4444;border-left:7px solid #B91C1C;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:900;color:#991B1B;'>🔴 ROJO · ALERTA</span><span style='font-size:17px;'>🚨</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#991B1B;'>" & FORMAT(_nR,"#,##0") & " <span style='font-size:13px;'>ven</span></div>" &
    "<div style='border-top:1px solid #FECACA;padding-top:5px;display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:#B91C1C;'><span>Meta- Mg-</span><span>RD$ " & FORMAT(DIVIDE(_vR,1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #1E3A8A;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Cumpl. Global</span><span style='font-size:17px;'>🎯</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT([% Cumplimiento Meta],"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;font-size:11px;font-weight:800;color:#334155;'><span>Meta RD$ " & FORMAT(DIVIDE([Meta Comercial],1000000,0),"#,##0.0") & "M</span><span>≥100%: " & FORMAT(_nG+_nY,"#,##0") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #0284C7;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Corte Mg &amp; GPS</span><span style='font-size:17px;'>🛰️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_mgRef,"0.0%") & " <span style='font-size:13px;color:#475569;'>Mg</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;font-size:11px;font-weight:800;color:#0369A1;'><span>GPS Presencial:</span><span>" & FORMAT([% Visitas Presenciales GPS],"0.0%") & "</span></div>" &
  "</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_KPI_Cuadrante_Vendedores_1x6`):**

![HTML_KPI_Cuadrante_Vendedores_1x6](docs/screenshots/html_visuals/html_kpi_cuadrante_1x6.png)

#### 🔹 `HTML_Insight_Cuadrante_Vendedores`
- **Explicación:** Genera un bloque de narrativa ejecutiva dinámica en HTML que resume hallazgos clave según los filtros activos.
```dax
HTML_Insight_Cuadrante_Vendedores =
VAR _mgRef = COALESCE(CALCULATE([% Margen], ALLSELECTED(Dim_Vendedores)), 0.27)
VAR _star = COALESCE(MAXX(TOPN(1, VALUES(Dim_Vendedores[Vendedor]), [Ventas Netas], DESC), Dim_Vendedores[Vendedor]), "N/D")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-left:6px solid #10B981;border-radius:8px;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:#0F172A;'>" &
  "<div><b>🎯 COACHING POR CUADRANTES:</b> Eje X = <b>Meta (100%)</b> · Eje Y = <b>Margen Corte (" & FORMAT(_mgRef,"0.0%") & ")</b> · Líder: <b style='color:#047857;'>🏆 " & _star & "</b> · 🟢 Replicar · 🟣 Impulsar volumen · 🟡 Cuidar descuentos · 🔴 Coaching semanal.</div>" &
  "<div style='font-size:11.5px;font-weight:800;background:#DCFCE7;color:#065F46;padding:4px 10px;border-radius:6px;white-space:nowrap;margin-left:12px;'>👆 Clic en Región, Fuerza o Vendedor filtra el Cuadrante</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Insight_Cuadrante_Vendedores`):**

![HTML_Insight_Cuadrante_Vendedores](docs/screenshots/html_visuals/html_insight_cuadrante.png)

#### 🔹 `HTML_Cuadrante_Vendedores_4Partes`
- **Explicación:** Medida visual en HTML/SVG diseñada para el visual HTML Content con formato ejecutivo dinámico.
```dax
HTML_Cuadrante_Vendedores_4Partes =
VAR _totV = MAX(1, [Ventas Netas])
VAR _mgRef = COALESCE(CALCULATE([% Margen], ALLSELECTED(Dim_Vendedores)), 0.27)
VAR _base =
    ADDCOLUMNS(
        VALUES(Dim_Vendedores[Codigo_Vendedor]),
        "_nom", COALESCE(CALCULATE(MIN(Dim_Vendedores[Vendedor])), "Vendedor"),
        "_foto", COALESCE(CALCULATE(MIN(Dim_Vendedores[Foto_URL])), "https://randomuser.me/api/portraits/men/32.jpg"),
        "_ruta", COALESCE(CALCULATE(MIN(Dim_Vendedores[Codigo_Ruta])), "RUT"),
        "_v", [Ventas Netas],
        "_cp", [% Cumplimiento Meta],
        "_mg", [% Margen],
        "_gps", [% Visitas Presenciales GPS]
    )
VAR _qP = FILTER(_base, [_v] > 0 && [_cp] < 1.00 && [_mg] >= _mgRef)
VAR _qG = FILTER(_base, [_v] > 0 && [_cp] >= 1.00 && [_mg] >= _mgRef)
VAR _qR = FILTER(_base, [_v] > 0 && [_cp] < 1.00 && [_mg] < _mgRef)
VAR _qY = FILTER(_base, [_v] > 0 && [_cp] >= 1.00 && [_mg] < _mgRef)
VAR _nP = COUNTROWS(_qP) VAR _vP = COALESCE(SUMX(_qP, [_v]), 0)
VAR _nG = COUNTROWS(_qG) VAR _vG = COALESCE(SUMX(_qG, [_v]), 0)
VAR _nR = COUNTROWS(_qR) VAR _vR = COALESCE(SUMX(_qR, [_v]), 0)
VAR _nY = COUNTROWS(_qY) VAR _vY = COALESCE(SUMX(_qY, [_v]), 0)
VAR _cardsP =
    CONCATENATEX(
        TOPN(6, _qP, [_v], DESC),
        VAR _bar = INT(ROUND(MIN(100, MAX(10, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:9px;background:#FFFFFF;border:1.5px solid #C4B5FD;border-radius:9px;padding:7px 9px;box-shadow:0 1px 3px rgba(15,23,42,0.06);'>" &
          "<img src='" & [_foto] & "' style='width:38px;height:38px;border-radius:50%;border:2.5px solid #7C3AED;object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='font-size:10.5px;color:#334155;display:flex;justify-content:space-between;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:#6D28D9;font-weight:900;'>Meta " & FORMAT([_cp],"0.0%") & "</span></div>" &
            "<div style='background:#EDE9FE;height:5px;border-radius:3px;overflow:hidden;margin:3px 0;'><div style='background:#7C3AED;width:" & _bar & "%;height:100%;'></div></div>" &
            "<div style='font-size:10px;color:#475569;display:flex;justify-content:space-between;font-weight:700;'><span>" & [_ruta] & " · Mg " & FORMAT([_mg],"0.0%") & "</span><span>🛰️ " & FORMAT([_gps],"0%") & "</span></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )
VAR _cardsG =
    CONCATENATEX(
        TOPN(6, _qG, [_v], DESC),
        VAR _bar = INT(ROUND(MIN(100, MAX(10, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:9px;background:#FFFFFF;border:1.5px solid #6EE7B7;border-radius:9px;padding:7px 9px;box-shadow:0 1px 3px rgba(15,23,42,0.06);'>" &
          "<img src='" & [_foto] & "' style='width:38px;height:38px;border-radius:50%;border:2.5px solid #10B981;object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='font-size:10.5px;color:#334155;display:flex;justify-content:space-between;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:#047857;font-weight:900;'>Meta " & FORMAT([_cp],"0.0%") & "</span></div>" &
            "<div style='background:#D1FAE5;height:5px;border-radius:3px;overflow:hidden;margin:3px 0;'><div style='background:#059669;width:" & _bar & "%;height:100%;'></div></div>" &
            "<div style='font-size:10px;color:#475569;display:flex;justify-content:space-between;font-weight:700;'><span>" & [_ruta] & " · Mg " & FORMAT([_mg],"0.0%") & "</span><span>🛰️ " & FORMAT([_gps],"0%") & "</span></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )
VAR _cardsR =
    CONCATENATEX(
        TOPN(6, _qR, [_v], DESC),
        VAR _bar = INT(ROUND(MIN(100, MAX(10, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:9px;background:#FFFFFF;border:1.5px solid #FCA5A5;border-radius:9px;padding:7px 9px;box-shadow:0 1px 3px rgba(15,23,42,0.06);'>" &
          "<img src='" & [_foto] & "' style='width:38px;height:38px;border-radius:50%;border:2.5px solid #EF4444;object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='font-size:10.5px;color:#334155;display:flex;justify-content:space-between;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:#B91C1C;font-weight:900;'>Meta " & FORMAT([_cp],"0.0%") & "</span></div>" &
            "<div style='background:#FEE2E2;height:5px;border-radius:3px;overflow:hidden;margin:3px 0;'><div style='background:#DC2626;width:" & _bar & "%;height:100%;'></div></div>" &
            "<div style='font-size:10px;color:#475569;display:flex;justify-content:space-between;font-weight:700;'><span>" & [_ruta] & " · Mg " & FORMAT([_mg],"0.0%") & "</span><span>🛰️ " & FORMAT([_gps],"0%") & "</span></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )
VAR _cardsY =
    CONCATENATEX(
        TOPN(6, _qY, [_v], DESC),
        VAR _bar = INT(ROUND(MIN(100, MAX(10, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:9px;background:#FFFFFF;border:1.5px solid #FCD34D;border-radius:9px;padding:7px 9px;box-shadow:0 1px 3px rgba(15,23,42,0.06);'>" &
          "<img src='" & [_foto] & "' style='width:38px;height:38px;border-radius:50%;border:2.5px solid #F59E0B;object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='font-size:10.5px;color:#334155;display:flex;justify-content:space-between;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:#B45309;font-weight:900;'>Meta " & FORMAT([_cp],"0.0%") & "</span></div>" &
            "<div style='background:#FEF3C7;height:5px;border-radius:3px;overflow:hidden;margin:3px 0;'><div style='background:#D97706;width:" & _bar & "%;height:100%;'></div></div>" &
            "<div style='font-size:10px;color:#475569;display:flex;justify-content:space-between;font-weight:700;'><span>" & [_ruta] & " · Mg " & FORMAT([_mg],"0.0%") & "</span><span>🛰️ " & FORMAT([_gps],"0%") & "</span></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:10px 12px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;padding-bottom:6px;border-bottom:2px solid #0F172A;flex-shrink:0;'>" &
    "<span style='font-size:14.5px;font-weight:900;color:#0F172A;'>🎯 MATRIZ 4 CUADRANTES — VENDEDORES POR META Y MARGEN</span>" &
    "<span style='font-size:11.5px;font-weight:800;color:#334155;'>↑ Eje Y: Margen &ge; " & FORMAT(_mgRef,"0.0%") & " &nbsp;|&nbsp; → Eje X: Meta &ge; 100.0%</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;'>" &
    "<div style='background:#F5F3FF;border:2px solid #7C3AED;border-radius:10px;padding:9px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
      "<div style='background:#6D28D9;color:#FFF;padding:6px 10px;border-radius:7px;display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;'>" &
        "<span style='font-size:12px;font-weight:900;'>🟣 ALTO POTENCIAL (Margen+ · Meta &lt;100%)</span>" &
        "<span style='font-size:11px;font-weight:800;background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:10px;'>" & _nP & " ven · RD$ " & FORMAT(DIVIDE(_vP,1000000,0),"#,##0.0") & "M</span>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:1fr 1fr;gap:7px;align-content:start;flex:1;overflow:hidden;'>" &
        IF(_nP > 0, _cardsP, "<div style='grid-column:span 2;font-size:12px;color:#6D28D9;padding:18px;text-align:center;font-weight:700;'>Sin vendedores en este cuadrante con el filtro actual.</div>") &
      "</div>" &
      "<div style='margin-top:6px;font-size:10.5px;font-weight:800;color:#5B21B6;display:flex;justify-content:space-between;'><span>💡 Acción: Aumentar cobertura y visitas</span><span>" & IF(_nP > 6, "+" & (_nP - 6) & " más en tabla →", FORMAT(DIVIDE(_vP,_totV,0),"0.0%") & " venta") & "</span></div>" &
    "</div>" &
    "<div style='background:#ECFDF5;border:2px solid #10B981;border-radius:10px;padding:9px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
      "<div style='background:#047857;color:#FFF;padding:6px 10px;border-radius:7px;display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;'>" &
        "<span style='font-size:12px;font-weight:900;'>🟢 ÉLITE / ESTRELLAS (Meta &ge;100% · Margen+)</span>" &
        "<span style='font-size:11px;font-weight:800;background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:10px;'>" & _nG & " ven · RD$ " & FORMAT(DIVIDE(_vG,1000000,0),"#,##0.0") & "M</span>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:1fr 1fr;gap:7px;align-content:start;flex:1;overflow:hidden;'>" &
        IF(_nG > 0, _cardsG, "<div style='grid-column:span 2;font-size:12px;color:#047857;padding:18px;text-align:center;font-weight:700;'>Sin vendedores en este cuadrante con el filtro actual.</div>") &
      "</div>" &
      "<div style='margin-top:6px;font-size:10.5px;font-weight:800;color:#065F46;display:flex;justify-content:space-between;'><span>🏆 Acción: Reconocer, incentivar y mentorear</span><span>" & IF(_nG > 6, "+" & (_nG - 6) & " más en tabla →", FORMAT(DIVIDE(_vG,_totV,0),"0.0%") & " venta") & "</span></div>" &
    "</div>" &
    "<div style='background:#FEF2F2;border:2px solid #EF4444;border-radius:10px;padding:9px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
      "<div style='background:#B91C1C;color:#FFF;padding:6px 10px;border-radius:7px;display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;'>" &
        "<span style='font-size:12px;font-weight:900;'>🔴 ALERTA / PLAN ACCIÓN (Meta- · Margen-)</span>" &
        "<span style='font-size:11px;font-weight:800;background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:10px;'>" & _nR & " ven · RD$ " & FORMAT(DIVIDE(_vR,1000000,0),"#,##0.0") & "M</span>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:1fr 1fr;gap:7px;align-content:start;flex:1;overflow:hidden;'>" &
        IF(_nR > 0, _cardsR, "<div style='grid-column:span 2;font-size:12px;color:#B91C1C;padding:18px;text-align:center;font-weight:700;'>Sin vendedores en alerta crítica con el filtro actual.</div>") &
      "</div>" &
      "<div style='margin-top:6px;font-size:10.5px;font-weight:800;color:#991B1B;display:flex;justify-content:space-between;'><span>🚨 Acción: Coaching semanal, GPS &amp; precios</span><span>" & IF(_nR > 6, "+" & (_nR - 6) & " más en tabla →", FORMAT(DIVIDE(_vR,_totV,0),"0.0%") & " venta") & "</span></div>" &
    "</div>" &
    "<div style='background:#FFFBEB;border:2px solid #F59E0B;border-radius:10px;padding:9px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
      "<div style='background:#B45309;color:#FFF;padding:6px 10px;border-radius:7px;display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;'>" &
        "<span style='font-size:12px;font-weight:900;'>🟡 ALTO VOLUMEN (Meta &ge;100% · Cuidar Mg)</span>" &
        "<span style='font-size:11px;font-weight:800;background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:10px;'>" & _nY & " ven · RD$ " & FORMAT(DIVIDE(_vY,1000000,0),"#,##0.0") & "M</span>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:1fr 1fr;gap:7px;align-content:start;flex:1;overflow:hidden;'>" &
        IF(_nY > 0, _cardsY, "<div style='grid-column:span 2;font-size:12px;color:#B45309;padding:18px;text-align:center;font-weight:700;'>Sin vendedores en este cuadrante con el filtro actual.</div>") &
      "</div>" &
      "<div style='margin-top:6px;font-size:10.5px;font-weight:800;color:#92400E;display:flex;justify-content:space-between;'><span>⚡ Acción: Mix SKU rentable &amp; control descuentos</span><span>" & IF(_nY > 6, "+" & (_nY - 6) & " más en tabla →", FORMAT(DIVIDE(_vY,_totV,0),"0.0%") & " venta") & "</span></div>" &
    "</div>" &
  "</div>" &
"</div>"
```

#### 🔹 `HTML_Tooltip_Resumen_Ejecutivo`
- **Explicación:** Genera un tooltip enriquecido en HTML/SVG con ficha detallada del registro seleccionado.
```dax
HTML_Tooltip_Resumen_Ejecutivo =
VAR _v = [Ventas Netas]
VAR _mt = [Meta Comercial]
VAR _brecha = _v - _mt
VAR _cp = [% Cumplimiento Meta]
VAR _mg = [% Margen]
VAR _mgVal = [Margen Bruto]
VAR _otif = [% OTIF Entregas]
VAR _desp = [Total Despachos]
VAR _gpsm = [Desviacion GPS Entrega (m)]
VAR _rec = [% Recuperacion Cartera]
VAR _mor = [Cartera en Mora]
VAR _ctxProv = IF(HASONEVALUE(Dim_Geografia_RD[Provincia]), "📍 " & SELECTEDVALUE(Dim_Geografia_RD[Provincia]), IF(HASONEVALUE(Dim_Geografia_RD[Macro_Region]), "🗺️ " & SELECTEDVALUE(Dim_Geografia_RD[Macro_Region]), "🇩🇴 Consolidado Nacional RD"))
VAR _cpCol = IF(_cp >= 1.00, "#059669", IF(_cp >= 0.94, "#2563EB", IF(_cp >= 0.88, "#D97706", "#DC2626")))
VAR _cpBadge = IF(_cp >= 1.00, "🟢 Meta Superada", IF(_cp >= 0.94, "🔵 En Ruta", IF(_cp >= 0.88, "🟡 En Seguimiento", "🔴 Brecha vs Meta")))
VAR _otCol = IF(_otif >= 0.88, "#059669", IF(_otif >= 0.84, "#2563EB", IF(_otif >= 0.80, "#D97706", "#DC2626")))
VAR _recCol = IF(_rec >= 0.92, "#059669", IF(_rec >= 0.84, "#D97706", "#DC2626"))
VAR _brechaTxt = IF(_brecha >= 0, "+RD$ " & FORMAT(DIVIDE(_brecha,1000000,0),"#,##0.0") & "M sobre meta", "-RD$ " & FORMAT(DIVIDE(ABS(_brecha),1000000,0),"#,##0.0") & "M bajo meta")
VAR _accion =
    IF(
        _cp < 0.94 && _otif < 0.84,
        "🚨 Priorizar plan de choque comercial para cerrar brecha de meta y corregir demoras OTIF en ruta.",
        IF(
            _mor > _v * 0.15,
            "💳 Activar gestión intensiva de cobranza sobre cartera en mora y validar límites de crédito.",
            IF(
                _otif < 0.84,
                "🚛 Optimizar despacho y precisión GPS en flota para elevar OTIF por encima del 88%.",
                "🏆 Territorio sólido: replicar buenas prácticas de los líderes y escalar mix de SKUs Clase A."
            )
        )
    )
VAR _top1Cli = COALESCE(MAXX(TOPN(1, VALUES(Dim_Clientes[Cliente]), [Ventas Netas], DESC), Dim_Clientes[Cliente]), "N/D")
VAR _top1Ven = COALESCE(MAXX(TOPN(1, VALUES(Dim_Vendedores[Vendedor]), [Ventas Netas], DESC), Dim_Vendedores[Vendedor]), "N/D")
VAR _top1Prd = COALESCE(MAXX(TOPN(1, VALUES(Dim_Productos[Producto]), [Ventas Netas], DESC), Dim_Productos[Producto]), "N/D")
VAR _top1Chof = COALESCE(MAXX(TOPN(1, VALUES(Dim_Choferes[Chofer]), [Total Despachos], DESC), Dim_Choferes[Chofer]), "N/D")
VAR _top5Cli =
    CONCATENATEX(
        TOPN(5, FILTER(ADDCOLUMNS(VALUES(Dim_Clientes[Cliente]), "_v", [Ventas Netas], "_rec", [% Recuperacion Cartera], "_mor", [Cartera en Mora]), [_v] > 0), [_v], DESC),
        VAR _sc = IF([_mor] = 0 && [_rec] >= 0.92, "#059669", IF([_rec] >= 0.80, "#D97706", "#DC2626"))
        VAR _ic = IF([_mor] = 0 && [_rec] >= 0.92, "🟢", IF([_rec] >= 0.80, "🟡", "🔴"))
        RETURN
        "<div style='padding:6px 8px;border-bottom:1px solid #E2E8F0;flex:1;display:flex;flex-direction:column;justify-content:center;'>" &
          "<div style='font-size:11.5px;font-weight:800;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & _ic & " " & Dim_Clientes[Cliente] & "</div>" &
          "<div style='display:flex;justify-content:space-between;font-size:11px;color:#334155;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.00") & "M</b><span style='color:" & _sc & ";font-weight:900;'>Cobro " & FORMAT([_rec],"0%") & "</span></div>" &
        "</div>",
        "",
        [_v], DESC
    )
VAR _top5Ven =
    CONCATENATEX(
        TOPN(5, FILTER(ADDCOLUMNS(VALUES(Dim_Vendedores[Codigo_Vendedor]), "_nom", COALESCE(CALCULATE(MIN(Dim_Vendedores[Vendedor])),"Ven"), "_foto", COALESCE(CALCULATE(MIN(Dim_Vendedores[Foto_URL])),"https://randomuser.me/api/portraits/men/11.jpg"), "_v", [Ventas Netas], "_mt", [Meta Comercial], "_cp", [% Cumplimiento Meta]), [_v] > 0), [_v], DESC),
        VAR _vc = IF([_cp] >= 1.00, "#059669", IF([_cp] >= 0.94, "#2563EB", IF([_cp] >= 0.88, "#D97706", "#DC2626")))
        RETURN
        "<div style='display:flex;align-items:center;gap:7px;padding:5px 8px;border-bottom:1px solid #E2E8F0;flex:1;'>" &
          "<img src='" & [_foto] & "' style='width:30px;height:30px;border-radius:50%;border:2px solid " & _vc & ";object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:800;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='display:flex;justify-content:space-between;font-size:10.5px;color:#334155;margin-top:1px;'><span><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b> / " & FORMAT(DIVIDE([_mt],1000000,0),"#,##0.0") & "M</span><b style='color:" & _vc & ";'>" & FORMAT([_cp],"0.0%") & "</b></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )
VAR _top5Prd =
    CONCATENATEX(
        TOPN(5, FILTER(ADDCOLUMNS(VALUES(Dim_Productos[Producto]), "_v", [Ventas Netas], "_mg", [% Margen], "_rot", COALESCE(CALCULATE(MIN(Dim_Productos[Rotacion_ABC])), "A")), [_v] > 0), [_v], DESC),
        VAR _mc = IF([_mg] >= 0.27, "#059669", IF([_mg] >= 0.22, "#D97706", "#DC2626"))
        RETURN
        "<div style='padding:6px 8px;border-bottom:1px solid #E2E8F0;flex:1;display:flex;flex-direction:column;justify-content:center;'>" &
          "<div style='font-size:11.5px;font-weight:800;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>📦 " & Dim_Productos[Producto] & "</div>" &
          "<div style='display:flex;justify-content:space-between;font-size:11px;color:#334155;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:" & _mc & ";font-weight:900;'>Mg " & FORMAT([_mg],"0.0%") & " · " & [_rot] & "</span></div>" &
        "</div>",
        "",
        [_v], DESC
    )
VAR _top5Chof =
    CONCATENATEX(
        TOPN(5, FILTER(ADDCOLUMNS(VALUES(Dim_Choferes[Codigo_Chofer]), "_nom", COALESCE(CALCULATE(MIN(Dim_Choferes[Chofer])),"Chofer"), "_foto", COALESCE(CALCULATE(MIN(Dim_Choferes[Foto_URL])),"https://randomuser.me/api/portraits/men/45.jpg"), "_dp", [Total Despachos], "_ot", [% OTIF Entregas], "_gps", [Desviacion GPS Entrega (m)]), [_dp] > 0), [_dp], DESC),
        VAR _cc = IF([_ot] >= 0.88, "#059669", IF([_ot] >= 0.84, "#2563EB", IF([_ot] >= 0.80, "#D97706", "#DC2626")))
        RETURN
        "<div style='display:flex;align-items:center;gap:7px;padding:5px 8px;border-bottom:1px solid #E2E8F0;flex:1;'>" &
          "<img src='" & [_foto] & "' style='width:30px;height:30px;border-radius:50%;border:2px solid " & _cc & ";object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:800;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='display:flex;justify-content:space-between;font-size:10.5px;color:#334155;margin-top:1px;'><span><b>" & FORMAT([_dp],"#,##0") & " desp</b> · 🛰️ " & FORMAT([_gps],"#,##0") & "m</span><b style='color:" & _cc & ";'>" & FORMAT([_ot],"0.0%") & "</b></div>" &
          "</div>" &
        "</div>",
        "",
        [_dp], DESC
    )
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:3px solid #0F172A;border-radius:14px;overflow:hidden;display:flex;flex-direction:column;'>" &
  "<div style='background:linear-gradient(90deg,#0F172A 0%,#1E3A8A 100%);color:#FFF;padding:11px 16px;display:flex;justify-content:space-between;align-items:center;flex-shrink:0;'>" &
    "<div>" &
      "<div style='font-size:16.5px;font-weight:900;letter-spacing:0.3px;'>📋 BRIEFING EJECUTIVO NARRATIVO 360° · COMERCIAL, FLOTA &amp; FINANZAS</div>" &
      "<div style='font-size:11.5px;color:#E2E8F0;margin-top:2px;'>" & _ctxProv & " · <b>" & FORMAT([Clientes Activos],"#,##0") & " Clientes</b> · <b>" & FORMAT([Total Facturas],"#,##0") & " Facturas e-CF</b> · <b>" & FORMAT(_desp,"#,##0") & " Despachos</b></div>" &
    "</div>" &
    "<div style='background:" & _cpCol & ";color:#FFF;font-size:13px;font-weight:900;padding:6px 14px;border-radius:8px;white-space:nowrap;'>" & _cpBadge & " (" & FORMAT(_cp,"0.0%") & ")</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:repeat(5,1fr);gap:8px;padding:9px 14px;background:#F1F5F9;border-bottom:1.5px solid #CBD5E1;flex-shrink:0;'>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid #1E3A8A;border-radius:8px;padding:7px 10px;'><div style='font-size:10px;font-weight:800;color:#475569;'>💰 VENTAS NETAS</div><div style='font-size:18px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</div><div style='font-size:10px;font-weight:700;color:#475569;'>Ticket RD$ " & FORMAT([Ticket Promedio],"#,##0") & "</div></div>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid " & _cpCol & ";border-radius:8px;padding:7px 10px;'><div style='font-size:10px;font-weight:800;color:#475569;'>🎯 META &amp; BRECHA</div><div style='font-size:18px;font-weight:900;color:" & _cpCol & ";'>RD$ " & FORMAT(DIVIDE(_mt,1000000,0),"#,##0.0") & "M</div><div style='font-size:10px;font-weight:800;color:" & _cpCol & ";'>" & _brechaTxt & "</div></div>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid #7C3AED;border-radius:8px;padding:7px 10px;'><div style='font-size:10px;font-weight:800;color:#475569;'>📊 MARGEN BRUTO</div><div style='font-size:18px;font-weight:900;color:#5B21B6;'>" & FORMAT(_mg,"0.0%") & "</div><div style='font-size:10px;font-weight:700;color:#475569;'>Utilidad RD$ " & FORMAT(DIVIDE(_mgVal,1000000,0),"#,##0.0") & "M</div></div>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid " & _otCol & ";border-radius:8px;padding:7px 10px;'><div style='font-size:10px;font-weight:800;color:#475569;'>🚛 OTIF &amp; GPS FLOTA</div><div style='font-size:18px;font-weight:900;color:" & _otCol & ";'>" & FORMAT(_otif,"0.0%") & "</div><div style='font-size:10px;font-weight:700;color:#475569;'>" & FORMAT(_desp,"#,##0") & " desp · 🛰️ " & FORMAT(_gpsm,"#,##0") & "m</div></div>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid " & _recCol & ";border-radius:8px;padding:7px 10px;'><div style='font-size:10px;font-weight:800;color:#475569;'>🏦 COBRO &amp; MORA</div><div style='font-size:18px;font-weight:900;color:" & _recCol & ";'>" & FORMAT(_rec,"0.0%") & "</div><div style='font-size:10px;font-weight:800;color:" & IF(_mor>0,"#DC2626","#059669") & ";'>Mora RD$ " & FORMAT(DIVIDE(_mor,1000000,0),"#,##0.0") & "M</div></div>" &
  "</div>" &
  "<div style='padding:9px 15px;background:#FFFBEB;border-bottom:1.5px solid #FDE68A;font-size:12px;line-height:1.45;color:#0F172A;flex-shrink:0;'>" &
    "<div><b>🧠 HISTORIA EJECUTIVA:</b> En <b>" & _ctxProv & "</b> se facturaron <b style='color:#1E3A8A;'>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</b> frente a una meta de <b>RD$ " & FORMAT(DIVIDE(_mt,1000000,0),"#,##0.0") & "M</b> (<b style='color:" & _cpCol & ";'>" & FORMAT(_cp,"0.0%") & " · " & _brechaTxt & "</b>), generando un margen bruto de <b style='color:#5B21B6;'>" & FORMAT(_mg,"0.0%") & "</b> y un OTIF logístico de <b style='color:" & _otCol & ";'>" & FORMAT(_otif,"0.0%") & "</b>. " &
    "Encabezan la operación: cliente <b>🏢 " & _top1Cli & "</b>, vendedor <b>🏆 " & _top1Ven & "</b>, producto <b>📦 " & _top1Prd & "</b> y chofer <b>🚛 " & _top1Chof & "</b>.</div>" &
    "<div style='margin-top:4px;font-size:11.5px;color:#1E293B;'><b>🎯 ACCIÓN SUGERIDA:</b> " & _accion & "</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1.14fr 1fr 1.14fr;gap:9px;padding:10px 14px;flex:1;min-height:0;'>" &
    "<div style='border:1.5px solid #CBD5E1;border-radius:9px;overflow:hidden;display:flex;flex-direction:column;'>" &
      "<div style='background:#1E3A8A;color:#FFF;padding:6px 9px;font-size:11.5px;font-weight:900;flex-shrink:0;'>🏢 TOP 5 CLIENTES</div>" &
      "<div style='display:flex;flex-direction:column;flex:1;'>" & _top5Cli & "</div>" &
    "</div>" &
    "<div style='border:1.5px solid #CBD5E1;border-radius:9px;overflow:hidden;display:flex;flex-direction:column;'>" &
      "<div style='background:#047857;color:#FFF;padding:6px 9px;font-size:11.5px;font-weight:900;flex-shrink:0;'>🧑‍💼 TOP 5 VENDEDORES (META)</div>" &
      "<div style='display:flex;flex-direction:column;flex:1;'>" & _top5Ven & "</div>" &
    "</div>" &
    "<div style='border:1.5px solid #CBD5E1;border-radius:9px;overflow:hidden;display:flex;flex-direction:column;'>" &
      "<div style='background:#6D28D9;color:#FFF;padding:6px 9px;font-size:11.5px;font-weight:900;flex-shrink:0;'>📦 TOP 5 PRODUCTOS (SKU)</div>" &
      "<div style='display:flex;flex-direction:column;flex:1;'>" & _top5Prd & "</div>" &
    "</div>" &
    "<div style='border:1.5px solid #CBD5E1;border-radius:9px;overflow:hidden;display:flex;flex-direction:column;'>" &
      "<div style='background:#0369A1;color:#FFF;padding:6px 9px;font-size:11.5px;font-weight:900;flex-shrink:0;'>🚛 TOP 5 CHOFERES (OTIF)</div>" &
      "<div style='display:flex;flex-direction:column;flex:1;'>" & _top5Chof & "</div>" &
    "</div>" &
  "</div>" &
  "<div style='background:#0F172A;color:#F8FAFC;padding:7px 16px;font-size:11px;font-weight:800;display:flex;justify-content:space-between;flex-shrink:0;'>" &
    "<span>🇩🇴 DGII e-CF Activo · Cuadre Ventas = Cobros Diff 0.00 · 32 Provincias RD</span>" &
    "<span>ERP_CRM_CONSUMO_RD_PRO · Storytelling Ejecutivo 360°</span>" &
  "</div>" &
"</div>"
```

#### 🔹 `% Participacion Ventas` • **Formato:** `0.0%`
- **Explicación:** Ratio o porcentaje calculado de forma segura (DIVIDE) para '% Participacion Ventas'.
```dax
% Participacion Ventas =
DIVIDE([Ventas Netas], CALCULATE([Ventas Netas], ALLSELECTED(Dim_Geografia_RD)), 0)
```

#### 🔹 `Vendedor Top 1 Provincia`
- **Explicación:** Identifica el elemento líder o ranking principal bajo el contexto de filtros activo.
```dax
Vendedor Top 1 Provincia =
COALESCE(
    MAXX(
        TOPN(1, VALUES(Dim_Vendedores[Vendedor]), [Ventas Netas], DESC),
        Dim_Vendedores[Vendedor]
    ),
    "N/D"
)
```

#### 🔹 `Foto Vendedor Top 1 Provincia`
- **Explicación:** Identifica el elemento líder o ranking principal bajo el contexto de filtros activo.
```dax
Foto Vendedor Top 1 Provincia =
VAR _cod =
    MAXX(
        TOPN(1, VALUES(Dim_Vendedores[Codigo_Vendedor]), [Ventas Netas], DESC),
        Dim_Vendedores[Codigo_Vendedor]
    )
RETURN
    COALESCE(
        CALCULATE(MIN(Dim_Vendedores[Foto_URL]), Dim_Vendedores[Codigo_Vendedor] = _cod),
        "https://randomuser.me/api/portraits/men/32.jpg"
    )
dataCategory: ImageUrl
```

#### 🔹 `Etiqueta Top1 Ventas vs Meta`
- **Explicación:** Consolida el objetivo comercial o presupuestario definido en Fact_Metas_Comerciales.
```dax
Etiqueta Top1 Ventas vs Meta =
VAR _ven = [Vendedor Top 1 Provincia]
VAR _v = DIVIDE([Ventas Netas], 1000000, 0)
VAR _m = DIVIDE([Meta Comercial], 1000000, 0)
VAR _cp = [% Cumplimiento Meta]
RETURN
    _ven & " | RD$ " & FORMAT(_v, "#,##0.0") & "M vs " & FORMAT(_m, "#,##0.0") & "M (" & FORMAT(_cp, "0.0%") & ")"
```

#### 🔹 `Color Semaforo Meta Provincia`
- **Explicación:** Consolida el objetivo comercial o presupuestario definido en Fact_Metas_Comerciales.
```dax
Color Semaforo Meta Provincia =
VAR _cp = [% Cumplimiento Meta]
RETURN
    IF(_cp >= 1.00, "#10B981", IF(_cp >= 0.94, "#2563EB", IF(_cp >= 0.88, "#F59E0B", "#EF4444")))
```

#### 🔹 `HTML_Mapa_RD_Top1_Ventas_vs_Meta`
- **Explicación:** Renderiza visualización HTML/SVG georreferenciada de República Dominicana (32 provincias) con métricas dinámicas.
```dax
HTML_Mapa_RD_Top1_Ventas_vs_Meta =
VAR _totV = MAX(1, [Ventas Netas])
VAR _selProvs = VALUES(Dim_Geografia_RD[Provincia])
VAR _provPolys =
    CONCATENATEX(
        ALL(Dim_Geografia_RD[Provincia]),
        VAR _pName = Dim_Geografia_RD[Provincia]
        VAR _isSel = CONTAINS(_selProvs, Dim_Geografia_RD[Provincia], _pName)
        VAR _v = IF(_isSel, COALESCE(CALCULATE([Ventas Netas], Dim_Geografia_RD[Provincia] = _pName), 0), 0)
        VAR _cp = IF(_v > 0, COALESCE(CALCULATE([% Cumplimiento Meta], Dim_Geografia_RD[Provincia] = _pName), 0), 0)
        VAR _d =
            SWITCH(
                _pName,
            "Azua", "M240,214L246,211L247,212L251,216L251,239L256,248L268,261L283,267L281,284L289,292L287,305L299,319L304,318L322,329L325,342L330,347L324,372L304,375L309,365L306,346L293,341L283,341L282,344L279,345L279,354L271,359L258,357L253,363L250,359L235,378L226,382L224,381L223,379L227,371L222,361L225,357L218,358L208,353L205,346L211,345L212,345L214,336L219,333L209,319L213,324L220,321L189,307L182,299L187,298L197,287L205,284L203,264L209,261L215,269L222,257L218,243L222,233L233,228L234,226L233,221L239,220Z",
            "Bahoruco", "M101,291L140,304L149,297L162,299L171,295L176,294L189,307L220,321L213,324L208,320L209,325L204,324L205,330L185,339L188,343L176,348L173,361L164,362L152,343L133,351L122,342L83,326L81,323L81,315L86,295Z",
            "Barahona", "M209,319L219,333L214,336L212,344L205,347L213,357L225,357L222,361L227,371L226,377L221,378L217,370L200,365L203,366L193,380L205,402L201,413L156,472L156,461L149,450L142,455L123,440L124,432L127,434L130,433L134,427L130,415L135,414L136,413L126,407L126,400L128,397L131,396L141,398L132,375L138,367L144,372L153,374L158,374L167,371L174,359L172,352L188,343L185,339L205,330L204,324L209,325Z",
            "Dajabón", "M58,65L79,74L107,71L109,77L128,88L119,101L117,135L111,136L106,135L111,144L106,151L92,147L90,149L89,154L81,159L69,157L61,148L60,148L60,151L55,147L48,136L63,126L68,129L71,110L69,94L57,78Z",
            "Distrito Nacional", "M436,341L436,339L438,337L438,331L430,323L433,322L433,319L434,317L436,315L438,316L440,318L440,321L443,322L445,325L448,324L456,322L459,325L457,332L449,335L447,338L445,339L438,341Z",
            "Duarte", "M385,99L400,107L403,117L402,125L409,138L423,140L426,150L472,167L478,167L481,162L504,166L499,174L486,181L490,191L458,192L458,202L456,203L449,203L451,191L438,184L432,187L413,177L403,180L401,176L397,180L392,175L386,180L378,176L369,179L354,164L351,153L356,147L361,122L378,113L374,109L382,104Z",
            "El Seibo", "M616,202L633,215L644,214L644,208L659,205L676,214L691,216L678,234L686,250L686,258L685,260L672,275L661,275L661,287L653,286L643,305L627,319L629,307L618,309L604,297L592,293L600,264L575,234L579,222L594,231L605,233L606,232L608,230L607,228L603,223L599,221L596,215L596,211L607,208L616,213L618,210L617,205L616,203L613,203L615,202Z",
            "Elías Piña", "M111,144L120,147L123,151L123,155L146,169L143,185L131,189L124,183L117,182L114,183L105,210L92,210L90,212L82,222L84,228L81,233L80,238L84,236L84,244L85,248L81,254L94,263L91,270L95,276L103,278L103,289L45,283L59,274L61,239L52,232L49,223L49,221L37,218L28,224L27,224L27,220L38,210L48,212L51,204L66,194L66,187L77,184L81,172L78,171L83,164L82,163L80,160L89,154L90,149L92,147L106,151L108,147Z",
            "Espaillat", "M351,50L374,66L395,71L411,69L410,80L395,88L386,88L387,93L385,99L378,96L371,85L360,90L355,100L341,87L336,99L338,118L331,140L324,143L319,128L312,133L299,128L306,126L306,104L314,99L322,66L337,62L347,64Z",
            "Hato Mayor", "M601,208L599,210L596,211L596,215L607,228L608,230L606,232L577,222L575,234L600,266L596,287L590,296L588,297L583,297L582,309L571,320L552,287L553,274L546,264L550,253L565,237L546,233L509,210L515,193L539,191L549,196L552,195L552,190L544,191L558,188L564,193L565,199L580,201L590,208Z",
            "Hermanas Mirabal", "M331,140L338,118L336,99L341,87L355,100L364,87L374,86L382,104L374,109L378,113L361,122L356,147L351,153L353,161L342,162Z",
            "Independencia", "M45,283L101,291L86,295L81,315L81,323L83,326L122,342L133,351L152,343L164,362L173,361L172,364L167,371L158,374L138,367L132,375L132,376L138,387L141,398L128,397L126,407L110,393L80,384L62,372L68,360L47,351L36,340L29,336L23,334L21,328L28,326L28,323L12,306L9,300L0,296L10,289L14,291L18,294L23,291L27,293L28,295L42,295Z",
            "La Altagracia", "M697,393L722,402L733,401L739,411L723,408L714,412L699,407L693,398ZM691,216L711,228L744,261L788,293L792,300L776,333L766,341L762,360L757,361L734,352L730,353L732,363L724,380L724,390L703,392L702,387L700,392L700,390L699,385L687,362L680,353L668,347L679,320L678,320L678,312L666,300L659,283L661,274L672,275L685,260L686,258L686,250L678,234Z",
            "La Romana", "M644,352L647,356L648,361L643,359L641,358ZM627,318L643,305L654,286L657,287L661,287L666,300L678,312L678,320L679,320L668,347L656,344L633,349L629,349L621,330Z",
            "La Vega", "M299,128L312,133L319,128L324,143L331,140L342,162L349,160L353,161L372,179L366,184L358,184L347,195L347,190L344,188L338,186L331,195L319,196L321,218L300,238L316,257L317,268L311,276L303,279L303,284L281,285L283,267L268,261L256,248L251,239L251,216L247,212L246,211L240,214L234,197L273,176L277,166L285,170L286,152L271,146L270,139L283,137Z",
            "María Trinidad Sánchez", "M434,57L443,59L456,72L452,88L460,96L459,112L465,126L484,150L476,151L479,158L474,163L477,165L478,167L426,150L423,140L409,138L402,125L403,117L400,107L385,99L386,88L395,88L409,81L416,62Z",
            "Monseñor Nouel", "M317,260L300,238L321,218L319,196L331,195L338,186L344,188L352,203L351,210L352,213L359,215L383,245L378,248L378,255L377,257L366,264L367,271L361,278L346,269L333,271Z",
            "Monte Cristi", "M101,5L111,6L135,17L169,22L171,34L188,41L183,57L185,70L178,71L180,78L181,83L177,90L171,88L169,92L166,92L154,85L135,92L130,85L128,88L109,78L107,71L80,74L60,68L53,54L60,46L55,34L50,40L49,35L74,18L76,8L81,12L84,7Z",
            "Monte Plata", "M484,192L538,228L555,237L565,237L549,255L544,254L539,259L523,291L510,288L501,294L490,294L477,308L474,298L470,298L469,297L470,290L466,290L460,279L449,282L440,278L440,283L434,288L423,289L418,285L407,284L400,272L385,266L377,257L379,247L388,241L403,242L406,237L410,237L414,234L422,237L425,232L438,237L447,221L445,211L449,203L458,202L458,192Z",
            "Pedernales", "M104,523L110,525L111,529L112,531L115,531L109,538L103,540L99,540L98,540L97,537ZM62,372L83,386L110,393L136,411L130,415L134,427L130,433L127,434L124,432L124,442L141,455L149,450L157,466L155,476L146,483L136,510L126,526L102,492L68,489L76,480L78,481L80,480L81,477L81,474L71,459L76,453L72,443L54,431L60,416L57,404L49,397Z",
            "Peravia", "M355,324L360,324L363,326L370,336L375,335L376,342L379,339L384,342L370,353L374,358L379,357L379,360L380,364L392,376L393,385L380,387L379,386L372,384L365,386L360,386L347,384L323,394L310,390L311,387L313,387L311,390L323,388L306,376L324,372L329,340L349,331L351,328Z",
            "Puerto Plata", "M214,0L228,6L251,6L263,24L271,22L296,39L319,41L322,35L327,34L335,34L351,50L351,60L345,65L324,64L314,94L295,88L295,72L279,64L279,77L271,81L257,68L232,64L218,52L209,53L201,45L171,34L171,14L178,19L188,18Z",
            "Samaná", "M596,129L601,131L593,146L614,144L614,147L612,152L602,159L599,170L575,166L559,170L513,161L509,181L511,188L510,190L511,193L515,193L509,210L484,192L490,191L486,181L499,174L504,166L481,162L480,163L478,167L474,163L479,158L476,151L484,150L481,147L480,144L494,149L520,144L529,138L547,138L576,148L578,142Z",
            "San Cristóbal", "M377,257L396,272L394,277L402,295L398,296L397,302L406,321L412,319L418,328L417,329L414,329L417,335L428,331L431,338L397,386L391,383L392,376L380,364L379,360L379,357L374,358L370,353L384,342L379,339L376,342L375,335L370,336L369,331L355,324L350,316L354,279L356,275L363,276L367,270L366,264Z",
            "San José de Ocoa", "M317,260L333,271L346,269L356,275L350,293L353,298L353,303L350,316L355,324L349,331L330,338L329,340L328,344L321,327L299,319L287,305L289,292L281,285L303,284L303,279L311,276L317,268L316,262Z",
            "San Juan", "M146,169L149,173L164,172L183,180L185,183L189,185L190,189L190,194L205,201L207,207L224,202L239,211L240,218L239,220L232,221L234,225L222,233L217,243L219,249L222,255L218,264L214,269L209,261L207,261L204,262L205,284L197,287L187,298L176,294L171,295L162,299L149,297L140,304L119,295L107,295L101,291L103,278L95,276L91,270L94,263L81,254L85,248L84,244L84,236L80,238L81,233L84,228L82,222L90,212L92,210L105,210L114,183L117,182L124,183L131,189L143,185Z",
            "San Pedro de Macorís", "M548,256L547,258L546,264L554,282L552,286L552,287L571,320L582,309L583,297L592,293L604,297L618,309L629,307L621,328L629,349L607,343L602,335L533,346L535,332L525,331L514,321L522,307L522,298L519,296L539,259Z",
            "Santiago", "M246,66L257,68L271,81L279,77L278,64L289,69L295,72L295,88L314,94L314,99L306,104L306,126L270,139L271,146L286,152L285,170L277,166L273,176L257,182L255,186L254,188L240,195L234,195L234,206L218,202L207,207L205,201L190,194L190,189L189,185L185,183L183,180L167,173L168,161L162,153L165,151L163,137L169,135L169,134L169,130L174,126L184,128L193,120L196,118L199,118L196,110L199,109L200,106L212,112L223,107L231,112L242,111L244,108L239,106L237,102L240,90L231,85L230,78L239,84Z",
            "Santiago Rodríguez", "M128,88L130,85L135,92L142,92L154,85L166,92L169,92L171,88L177,90L179,102L200,106L196,110L199,118L196,118L193,120L184,128L174,126L169,130L169,134L169,135L163,137L165,151L162,153L168,161L167,173L149,173L106,139L106,135L111,136L117,135L119,101L122,96Z",
            "Santo Domingo", "M396,272L397,271L400,272L408,285L418,285L423,289L434,288L440,283L440,278L449,282L460,279L466,290L470,290L469,297L470,298L474,298L477,308L490,294L501,294L510,288L514,288L523,291L519,296L522,298L522,307L514,321L525,331L535,332L533,346L519,337L513,336L511,338L510,347L503,345L496,335L457,332L459,325L445,325L436,315L430,323L438,331L438,337L436,339L436,341L430,342L428,331L417,335L416,323L413,321L412,319L406,321L397,302L398,296L402,295Z",
            "Sánchez Ramírez", "M371,179L378,176L386,180L392,175L397,180L401,176L403,180L413,177L432,187L438,184L451,191L445,211L447,221L440,235L438,237L434,237L425,232L422,237L414,234L410,237L406,237L403,242L388,241L384,243L383,245L359,215L352,213L351,210L352,203L348,199L347,195L358,184L366,184Z",
            "Valverde", "M188,41L203,46L205,51L209,53L218,52L232,64L246,66L239,84L230,78L231,85L240,90L237,102L239,106L244,108L242,111L231,112L223,107L212,112L179,101L177,90L181,83L180,77L178,71L184,70Z",
                ""
            )
        VAR _fill =
            IF(
                _v <= 0,
                "#E2E8F0",
                IF(_cp >= 1.00, "#10B981", IF(_cp >= 0.94, "#2563EB", IF(_cp >= 0.88, "#F59E0B", "#EF4444")))
            )
        VAR _stroke = IF(_v <= 0, "#CBD5E1", "#FFFFFF")
        RETURN
            IF(
                LEN(_d) > 0,
                "<path d='" & _d & "' fill='" & _fill & "' stroke='" & _stroke & "' stroke-width='1.8' stroke-linejoin='round'/>",
                ""
            ),
        ""
    )
VAR _callouts =
    CONCATENATEX(
        FILTER(
            ADDCOLUMNS(
                _selProvs,
                "_v", [Ventas Netas],
                "_m", [Meta Comercial],
                "_cp", [% Cumplimiento Meta]
            ),
            [_v] > 0 && Dim_Geografia_RD[Provincia] IN {"Santo Domingo", "Santiago", "La Altagracia", "Barahona"}
        ),
        VAR _pName = Dim_Geografia_RD[Provincia]
        VAR _ven = COALESCE(CALCULATE([Vendedor Top 1 Provincia], Dim_Geografia_RD[Provincia] = _pName), "N/D")
        VAR _sp = FIND(" ", _ven & " ", 1, 14)
        VAR _vShort = LEFT(_ven, MIN(14, _sp - 1))
        VAR _col = IF([_cp] >= 1.00, "#059669", IF([_cp] >= 0.94, "#1D4ED8", IF([_cp] >= 0.88, "#D97706", "#DC2626")))
        VAR _px = SWITCH(_pName, "Santo Domingo", 480, "Santiago", 268, "La Altagracia", 715, 190)
        VAR _py = SWITCH(_pName, "Santo Domingo", 322, "Santiago", 136, "La Altagracia", 300, 392)
        VAR _bx = SWITCH(_pName, "Santo Domingo", 438, "Santiago", 10, "La Altagracia", 578, 214)
        VAR _by = SWITCH(_pName, "Santo Domingo", 458, "Santiago", -42, "La Altagracia", 48, 466)
        VAR _ax = SWITCH(_pName, "Santo Domingo", 538, "Santiago", 150, "La Altagracia", 678, 314)
        VAR _ay = SWITCH(_pName, "Santo Domingo", 458, "Santiago", 18, "La Altagracia", 108, 466)
        VAR _tit = SWITCH(_pName, "Santo Domingo", "SANTO DOMINGO", "Santiago", "SANTIAGO", "La Altagracia", "LA ALTAGRACIA", "BARAHONA / SUR")
        RETURN
            "<line x1='" & _px & "' y1='" & _py & "' x2='" & _ax & "' y2='" & _ay & "' stroke='#0F172A' stroke-width='2' stroke-dasharray='4 3'/>" &
            "<circle cx='" & _px & "' cy='" & _py & "' r='6' fill='" & _col & "' stroke='#FFFFFF' stroke-width='2.2'/>" &
            "<rect x='" & _bx & "' y='" & _by & "' width='204' height='60' rx='8' fill='#FFFFFF' stroke='" & _col & "' stroke-width='2.4'/>" &
            "<text x='" & (_bx + 10) & "' y='" & (_by + 19) & "' font-size='13' font-weight='900' fill='#0F172A'>" & _tit & "</text>" &
            "<text x='" & (_bx + 10) & "' y='" & (_by + 37) & "' font-size='12' font-weight='700' fill='#334155'>Top 1: " & _vShort & "</text>" &
            "<text x='" & (_bx + 10) & "' y='" & (_by + 53) & "' font-size='12' font-weight='900' fill='" & _col & "'>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M vs " & FORMAT(DIVIDE([_m],1000000,0),"#,##0.0") & "M (" & FORMAT([_cp],"0%") & ")</text>",
        ""
    )
VAR _top5Cards =
    CONCATENATEX(
        TOPN(
            5,
            FILTER(
                ADDCOLUMNS(
                    _selProvs,
                    "_v", [Ventas Netas],
                    "_m", [Meta Comercial],
                    "_cp", [% Cumplimiento Meta]
                ),
                [_v] > 0
            ),
            [_v], DESC
        ),
        VAR _pName = Dim_Geografia_RD[Provincia]
        VAR _nVen = COALESCE(CALCULATE(DISTINCTCOUNT(Fact_Ventas[Codigo_Vendedor]), Dim_Geografia_RD[Provincia] = _pName), 0)
        VAR _ven = COALESCE(CALCULATE([Vendedor Top 1 Provincia], Dim_Geografia_RD[Provincia] = _pName), "Líder")
        VAR _foto = COALESCE(CALCULATE([Foto Vendedor Top 1 Provincia], Dim_Geografia_RD[Provincia] = _pName), "https://randomuser.me/api/portraits/men/32.jpg")
        VAR _c = IF([_cp] >= 1.00, "#059669", IF([_cp] >= 0.94, "#2563EB", IF([_cp] >= 0.88, "#D97706", "#DC2626")))
        VAR _bg = IF([_cp] >= 1.00, "#DCFCE7", IF([_cp] >= 0.94, "#DBEAFE", IF([_cp] >= 0.88, "#FEF3C7", "#FEE2E2")))
        VAR _barW = INT(ROUND(MIN(100, MAX(12, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:8px;background:#F8FAFC;border:1.5px solid #E2E8F0;border-left:5px solid " & _c & ";border-radius:8px;padding:6px 8px;flex:1;'>" &
          "<img src='" & _foto & "' style='width:34px;height:34px;border-radius:50%;object-fit:cover;border:2px solid " & _c & ";flex-shrink:0;'/>" &
          "<div style='flex:1;min-width:0;'>" &
            "<div style='display:flex;justify-content:space-between;align-items:center;gap:4px;'>" &
              "<span style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>📍 " & _pName & " <span style='color:#64748B;font-size:10px;font-weight:700;'>(" & FORMAT(_nVen,"#,##0") & " ven)</span></span>" &
              "<span style='background:" & _bg & ";color:" & _c & ";font-size:10px;font-weight:900;padding:1px 6px;border-radius:5px;white-space:nowrap;'>" & FORMAT([_cp],"0.0%") & "</span>" &
            "</div>" &
            "<div style='font-size:10px;color:#475569;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>🏆 Top 1: " & _ven & "</div>" &
            "<div style='display:flex;justify-content:space-between;align-items:center;margin-top:2px;font-size:10px;font-weight:800;color:#0F172A;'>" &
              "<span>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M <span style='color:#64748B;font-weight:700;'>/ Meta " & FORMAT(DIVIDE([_m],1000000,0),"#,##0.0") & "M</span></span>" &
              "<span style='color:" & _c & ";'>" & FORMAT(DIVIDE([_v],_totV,0),"0.0%") & "</span>" &
            "</div>" &
            "<div style='background:#E2E8F0;height:4px;border-radius:3px;overflow:hidden;margin-top:2px;'><div style='background:" & _c & ";width:" & _barW & "%;height:100%;'></div></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:10px 12px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:5px;margin-bottom:7px;flex-shrink:0;'>" &
    "<span style='font-size:12.5px;font-weight:900;color:#0F172A;'>🇩🇴 MAPA COROPLÉTICO RD (32 PROVINCIAS) · VENDEDOR TOP 1 &amp; VENTAS VS META</span>" &
    "<span style='font-size:10px;font-weight:800;color:#334155;'>🟢 &ge;100% · 🔵 94-99% · 🟡 88-93% · 🔴 &lt;88%</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1.38fr 0.62fr;gap:10px;flex:1;min-height:0;'>" &
    "<div style='background:#F8FAFC;border:1.5px solid #E2E8F0;border-radius:10px;padding:4px;display:flex;align-items:center;justify-content:center;min-height:0;overflow:hidden;'>" &
      "<svg viewBox='0 -48 793 605' preserveAspectRatio='xMidYMid meet' style='width:100%;height:100%;display:block;'>" &
        _provPolys &
        _callouts &
      "</svg>" &
    "</div>" &
    "<div style='display:flex;flex-direction:column;gap:5px;height:100%;min-height:0;'>" &
      "<div style='font-size:10.5px;font-weight:900;color:#1E3A8A;text-transform:uppercase;letter-spacing:0.3px;flex-shrink:0;'>🏆 Top 5 Plazas · Líder &amp; Meta</div>" &
      _top5Cards &
    "</div>" &
  "</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Mapa_RD_Top1_Ventas_vs_Meta`):**

![HTML_Mapa_RD_Top1_Ventas_vs_Meta](docs/screenshots/html_visuals/html_mapa_rd_ventas_meta.png)

#### 🔹 `Chofer Top 1 Provincia`
- **Explicación:** Indicador operativo de logística, despachos, eficiencia de flota y costos de distribución.
```dax
Chofer Top 1 Provincia =
COALESCE(
    MAXX(
        TOPN(1, VALUES(Dim_Choferes[Chofer]), [Total Despachos], DESC),
        Dim_Choferes[Chofer]
    ),
    "N/D"
)
```

#### 🔹 `Foto Chofer Top 1 Provincia`
- **Explicación:** Indicador operativo de logística, despachos, eficiencia de flota y costos de distribución.
```dax
Foto Chofer Top 1 Provincia =
VAR _cod =
    MAXX(
        TOPN(1, VALUES(Dim_Choferes[Codigo_Chofer]), [Total Despachos], DESC),
        Dim_Choferes[Codigo_Chofer]
    )
RETURN
    COALESCE(
        CALCULATE(MIN(Dim_Choferes[Foto_URL]), Dim_Choferes[Codigo_Chofer] = _cod),
        "https://randomuser.me/api/portraits/men/45.jpg"
    )
dataCategory: ImageUrl
```

#### 🔹 `HTML_Mapa_RD_Choferes_Logistica`
- **Explicación:** Renderiza visualización HTML/SVG georreferenciada de República Dominicana (32 provincias) con métricas dinámicas.
```dax
HTML_Mapa_RD_Choferes_Logistica =
VAR _totDesp = MAX(1, [Total Despachos])
VAR _selProvs = VALUES(Dim_Geografia_RD[Provincia])
VAR _provPolys =
    CONCATENATEX(
        ALL(Dim_Geografia_RD[Provincia]),
        VAR _pName = Dim_Geografia_RD[Provincia]
        VAR _isSel = CONTAINS(_selProvs, Dim_Geografia_RD[Provincia], _pName)
        VAR _dp = IF(_isSel, COALESCE(CALCULATE([Total Despachos], Dim_Geografia_RD[Provincia] = _pName), 0), 0)
        VAR _ot = IF(_dp > 0, COALESCE(CALCULATE([% OTIF Entregas], Dim_Geografia_RD[Provincia] = _pName), 0), 0)
        VAR _d =
            SWITCH(
                _pName,
            "Azua", "M240,214L246,211L247,212L251,216L251,239L256,248L268,261L283,267L281,284L289,292L287,305L299,319L304,318L322,329L325,342L330,347L324,372L304,375L309,365L306,346L293,341L283,341L282,344L279,345L279,354L271,359L258,357L253,363L250,359L235,378L226,382L224,381L223,379L227,371L222,361L225,357L218,358L208,353L205,346L211,345L212,345L214,336L219,333L209,319L213,324L220,321L189,307L182,299L187,298L197,287L205,284L203,264L209,261L215,269L222,257L218,243L222,233L233,228L234,226L233,221L239,220Z",
            "Bahoruco", "M101,291L140,304L149,297L162,299L171,295L176,294L189,307L220,321L213,324L208,320L209,325L204,324L205,330L185,339L188,343L176,348L173,361L164,362L152,343L133,351L122,342L83,326L81,323L81,315L86,295Z",
            "Barahona", "M209,319L219,333L214,336L212,344L205,347L213,357L225,357L222,361L227,371L226,377L221,378L217,370L200,365L203,366L193,380L205,402L201,413L156,472L156,461L149,450L142,455L123,440L124,432L127,434L130,433L134,427L130,415L135,414L136,413L126,407L126,400L128,397L131,396L141,398L132,375L138,367L144,372L153,374L158,374L167,371L174,359L172,352L188,343L185,339L205,330L204,324L209,325Z",
            "Dajabón", "M58,65L79,74L107,71L109,77L128,88L119,101L117,135L111,136L106,135L111,144L106,151L92,147L90,149L89,154L81,159L69,157L61,148L60,148L60,151L55,147L48,136L63,126L68,129L71,110L69,94L57,78Z",
            "Distrito Nacional", "M436,341L436,339L438,337L438,331L430,323L433,322L433,319L434,317L436,315L438,316L440,318L440,321L443,322L445,325L448,324L456,322L459,325L457,332L449,335L447,338L445,339L438,341Z",
            "Duarte", "M385,99L400,107L403,117L402,125L409,138L423,140L426,150L472,167L478,167L481,162L504,166L499,174L486,181L490,191L458,192L458,202L456,203L449,203L451,191L438,184L432,187L413,177L403,180L401,176L397,180L392,175L386,180L378,176L369,179L354,164L351,153L356,147L361,122L378,113L374,109L382,104Z",
            "El Seibo", "M616,202L633,215L644,214L644,208L659,205L676,214L691,216L678,234L686,250L686,258L685,260L672,275L661,275L661,287L653,286L643,305L627,319L629,307L618,309L604,297L592,293L600,264L575,234L579,222L594,231L605,233L606,232L608,230L607,228L603,223L599,221L596,215L596,211L607,208L616,213L618,210L617,205L616,203L613,203L615,202Z",
            "Elías Piña", "M111,144L120,147L123,151L123,155L146,169L143,185L131,189L124,183L117,182L114,183L105,210L92,210L90,212L82,222L84,228L81,233L80,238L84,236L84,244L85,248L81,254L94,263L91,270L95,276L103,278L103,289L45,283L59,274L61,239L52,232L49,223L49,221L37,218L28,224L27,224L27,220L38,210L48,212L51,204L66,194L66,187L77,184L81,172L78,171L83,164L82,163L80,160L89,154L90,149L92,147L106,151L108,147Z",
            "Espaillat", "M351,50L374,66L395,71L411,69L410,80L395,88L386,88L387,93L385,99L378,96L371,85L360,90L355,100L341,87L336,99L338,118L331,140L324,143L319,128L312,133L299,128L306,126L306,104L314,99L322,66L337,62L347,64Z",
            "Hato Mayor", "M601,208L599,210L596,211L596,215L607,228L608,230L606,232L577,222L575,234L600,266L596,287L590,296L588,297L583,297L582,309L571,320L552,287L553,274L546,264L550,253L565,237L546,233L509,210L515,193L539,191L549,196L552,195L552,190L544,191L558,188L564,193L565,199L580,201L590,208Z",
            "Hermanas Mirabal", "M331,140L338,118L336,99L341,87L355,100L364,87L374,86L382,104L374,109L378,113L361,122L356,147L351,153L353,161L342,162Z",
            "Independencia", "M45,283L101,291L86,295L81,315L81,323L83,326L122,342L133,351L152,343L164,362L173,361L172,364L167,371L158,374L138,367L132,375L132,376L138,387L141,398L128,397L126,407L110,393L80,384L62,372L68,360L47,351L36,340L29,336L23,334L21,328L28,326L28,323L12,306L9,300L0,296L10,289L14,291L18,294L23,291L27,293L28,295L42,295Z",
            "La Altagracia", "M697,393L722,402L733,401L739,411L723,408L714,412L699,407L693,398ZM691,216L711,228L744,261L788,293L792,300L776,333L766,341L762,360L757,361L734,352L730,353L732,363L724,380L724,390L703,392L702,387L700,392L700,390L699,385L687,362L680,353L668,347L679,320L678,320L678,312L666,300L659,283L661,274L672,275L685,260L686,258L686,250L678,234Z",
            "La Romana", "M644,352L647,356L648,361L643,359L641,358ZM627,318L643,305L654,286L657,287L661,287L666,300L678,312L678,320L679,320L668,347L656,344L633,349L629,349L621,330Z",
            "La Vega", "M299,128L312,133L319,128L324,143L331,140L342,162L349,160L353,161L372,179L366,184L358,184L347,195L347,190L344,188L338,186L331,195L319,196L321,218L300,238L316,257L317,268L311,276L303,279L303,284L281,285L283,267L268,261L256,248L251,239L251,216L247,212L246,211L240,214L234,197L273,176L277,166L285,170L286,152L271,146L270,139L283,137Z",
            "María Trinidad Sánchez", "M434,57L443,59L456,72L452,88L460,96L459,112L465,126L484,150L476,151L479,158L474,163L477,165L478,167L426,150L423,140L409,138L402,125L403,117L400,107L385,99L386,88L395,88L409,81L416,62Z",
            "Monseñor Nouel", "M317,260L300,238L321,218L319,196L331,195L338,186L344,188L352,203L351,210L352,213L359,215L383,245L378,248L378,255L377,257L366,264L367,271L361,278L346,269L333,271Z",
            "Monte Cristi", "M101,5L111,6L135,17L169,22L171,34L188,41L183,57L185,70L178,71L180,78L181,83L177,90L171,88L169,92L166,92L154,85L135,92L130,85L128,88L109,78L107,71L80,74L60,68L53,54L60,46L55,34L50,40L49,35L74,18L76,8L81,12L84,7Z",
            "Monte Plata", "M484,192L538,228L555,237L565,237L549,255L544,254L539,259L523,291L510,288L501,294L490,294L477,308L474,298L470,298L469,297L470,290L466,290L460,279L449,282L440,278L440,283L434,288L423,289L418,285L407,284L400,272L385,266L377,257L379,247L388,241L403,242L406,237L410,237L414,234L422,237L425,232L438,237L447,221L445,211L449,203L458,202L458,192Z",
            "Pedernales", "M104,523L110,525L111,529L112,531L115,531L109,538L103,540L99,540L98,540L97,537ZM62,372L83,386L110,393L136,411L130,415L134,427L130,433L127,434L124,432L124,442L141,455L149,450L157,466L155,476L146,483L136,510L126,526L102,492L68,489L76,480L78,481L80,480L81,477L81,474L71,459L76,453L72,443L54,431L60,416L57,404L49,397Z",
            "Peravia", "M355,324L360,324L363,326L370,336L375,335L376,342L379,339L384,342L370,353L374,358L379,357L379,360L380,364L392,376L393,385L380,387L379,386L372,384L365,386L360,386L347,384L323,394L310,390L311,387L313,387L311,390L323,388L306,376L324,372L329,340L349,331L351,328Z",
            "Puerto Plata", "M214,0L228,6L251,6L263,24L271,22L296,39L319,41L322,35L327,34L335,34L351,50L351,60L345,65L324,64L314,94L295,88L295,72L279,64L279,77L271,81L257,68L232,64L218,52L209,53L201,45L171,34L171,14L178,19L188,18Z",
            "Samaná", "M596,129L601,131L593,146L614,144L614,147L612,152L602,159L599,170L575,166L559,170L513,161L509,181L511,188L510,190L511,193L515,193L509,210L484,192L490,191L486,181L499,174L504,166L481,162L480,163L478,167L474,163L479,158L476,151L484,150L481,147L480,144L494,149L520,144L529,138L547,138L576,148L578,142Z",
            "San Cristóbal", "M377,257L396,272L394,277L402,295L398,296L397,302L406,321L412,319L418,328L417,329L414,329L417,335L428,331L431,338L397,386L391,383L392,376L380,364L379,360L379,357L374,358L370,353L384,342L379,339L376,342L375,335L370,336L369,331L355,324L350,316L354,279L356,275L363,276L367,270L366,264Z",
            "San José de Ocoa", "M317,260L333,271L346,269L356,275L350,293L353,298L353,303L350,316L355,324L349,331L330,338L329,340L328,344L321,327L299,319L287,305L289,292L281,285L303,284L303,279L311,276L317,268L316,262Z",
            "San Juan", "M146,169L149,173L164,172L183,180L185,183L189,185L190,189L190,194L205,201L207,207L224,202L239,211L240,218L239,220L232,221L234,225L222,233L217,243L219,249L222,255L218,264L214,269L209,261L207,261L204,262L205,284L197,287L187,298L176,294L171,295L162,299L149,297L140,304L119,295L107,295L101,291L103,278L95,276L91,270L94,263L81,254L85,248L84,244L84,236L80,238L81,233L84,228L82,222L90,212L92,210L105,210L114,183L117,182L124,183L131,189L143,185Z",
            "San Pedro de Macorís", "M548,256L547,258L546,264L554,282L552,286L552,287L571,320L582,309L583,297L592,293L604,297L618,309L629,307L621,328L629,349L607,343L602,335L533,346L535,332L525,331L514,321L522,307L522,298L519,296L539,259Z",
            "Santiago", "M246,66L257,68L271,81L279,77L278,64L289,69L295,72L295,88L314,94L314,99L306,104L306,126L270,139L271,146L286,152L285,170L277,166L273,176L257,182L255,186L254,188L240,195L234,195L234,206L218,202L207,207L205,201L190,194L190,189L189,185L185,183L183,180L167,173L168,161L162,153L165,151L163,137L169,135L169,134L169,130L174,126L184,128L193,120L196,118L199,118L196,110L199,109L200,106L212,112L223,107L231,112L242,111L244,108L239,106L237,102L240,90L231,85L230,78L239,84Z",
            "Santiago Rodríguez", "M128,88L130,85L135,92L142,92L154,85L166,92L169,92L171,88L177,90L179,102L200,106L196,110L199,118L196,118L193,120L184,128L174,126L169,130L169,134L169,135L163,137L165,151L162,153L168,161L167,173L149,173L106,139L106,135L111,136L117,135L119,101L122,96Z",
            "Santo Domingo", "M396,272L397,271L400,272L408,285L418,285L423,289L434,288L440,283L440,278L449,282L460,279L466,290L470,290L469,297L470,298L474,298L477,308L490,294L501,294L510,288L514,288L523,291L519,296L522,298L522,307L514,321L525,331L535,332L533,346L519,337L513,336L511,338L510,347L503,345L496,335L457,332L459,325L445,325L436,315L430,323L438,331L438,337L436,339L436,341L430,342L428,331L417,335L416,323L413,321L412,319L406,321L397,302L398,296L402,295Z",
            "Sánchez Ramírez", "M371,179L378,176L386,180L392,175L397,180L401,176L403,180L413,177L432,187L438,184L451,191L445,211L447,221L440,235L438,237L434,237L425,232L422,237L414,234L410,237L406,237L403,242L388,241L384,243L383,245L359,215L352,213L351,210L352,203L348,199L347,195L358,184L366,184Z",
            "Valverde", "M188,41L203,46L205,51L209,53L218,52L232,64L246,66L239,84L230,78L231,85L240,90L237,102L239,106L244,108L242,111L231,112L223,107L212,112L179,101L177,90L181,83L180,77L178,71L184,70Z",
                ""
            )
        VAR _fill =
            IF(
                _dp <= 0,
                "#E2E8F0",
                IF(_ot >= 0.88, "#10B981", IF(_ot >= 0.84, "#2563EB", IF(_ot >= 0.80, "#F59E0B", "#EF4444")))
            )
        VAR _stroke = IF(_dp <= 0, "#CBD5E1", "#FFFFFF")
        RETURN
            IF(
                LEN(_d) > 0,
                "<path d='" & _d & "' fill='" & _fill & "' stroke='" & _stroke & "' stroke-width='1.8' stroke-linejoin='round'/>",
                ""
            ),
        ""
    )
VAR _callouts =
    CONCATENATEX(
        FILTER(
            ADDCOLUMNS(
                _selProvs,
                "_dp", [Total Despachos],
                "_ot", [% OTIF Entregas],
                "_gps", [Desviacion GPS Entrega (m)]
            ),
            [_dp] > 0 && Dim_Geografia_RD[Provincia] IN {"Santo Domingo", "Santiago", "La Altagracia", "Barahona"}
        ),
        VAR _pName = Dim_Geografia_RD[Provincia]
        VAR _chof = COALESCE(CALCULATE([Chofer Top 1 Provincia], Dim_Geografia_RD[Provincia] = _pName), "N/D")
        VAR _sp = FIND(" ", _chof & " ", 1, 14)
        VAR _cShort = LEFT(_chof, MIN(14, _sp - 1))
        VAR _col = IF([_ot] >= 0.88, "#059669", IF([_ot] >= 0.84, "#1D4ED8", IF([_ot] >= 0.80, "#D97706", "#DC2626")))
        VAR _px = SWITCH(_pName, "Santo Domingo", 480, "Santiago", 268, "La Altagracia", 715, 190)
        VAR _py = SWITCH(_pName, "Santo Domingo", 322, "Santiago", 136, "La Altagracia", 300, 392)
        VAR _bx = SWITCH(_pName, "Santo Domingo", 438, "Santiago", 10, "La Altagracia", 578, 214)
        VAR _by = SWITCH(_pName, "Santo Domingo", 458, "Santiago", -42, "La Altagracia", 48, 466)
        VAR _ax = SWITCH(_pName, "Santo Domingo", 538, "Santiago", 150, "La Altagracia", 678, 314)
        VAR _ay = SWITCH(_pName, "Santo Domingo", 458, "Santiago", 18, "La Altagracia", 108, 466)
        VAR _tit = SWITCH(_pName, "Santo Domingo", "SANTO DOMINGO", "Santiago", "SANTIAGO", "La Altagracia", "LA ALTAGRACIA", "BARAHONA / SUR")
        RETURN
            "<line x1='" & _px & "' y1='" & _py & "' x2='" & _ax & "' y2='" & _ay & "' stroke='#0F172A' stroke-width='2' stroke-dasharray='4 3'/>" &
            "<circle cx='" & _px & "' cy='" & _py & "' r='6' fill='" & _col & "' stroke='#FFFFFF' stroke-width='2.2'/>" &
            "<rect x='" & _bx & "' y='" & _by & "' width='204' height='60' rx='8' fill='#FFFFFF' stroke='" & _col & "' stroke-width='2.4'/>" &
            "<text x='" & (_bx + 10) & "' y='" & (_by + 19) & "' font-size='13' font-weight='900' fill='#0F172A'>" & _tit & "</text>" &
            "<text x='" & (_bx + 10) & "' y='" & (_by + 37) & "' font-size='12' font-weight='700' fill='#334155'>Chofer #1: " & _cShort & "</text>" &
            "<text x='" & (_bx + 10) & "' y='" & (_by + 53) & "' font-size='12' font-weight='900' fill='" & _col & "'>OTIF " & FORMAT([_ot],"0.0%") & " · " & FORMAT([_dp],"#,##0") & " desp · " & FORMAT([_gps],"#,##0") & "m</text>",
        ""
    )
VAR _top5Cards =
    CONCATENATEX(
        TOPN(
            5,
            FILTER(
                ADDCOLUMNS(
                    _selProvs,
                    "_dp", [Total Despachos],
                    "_ot", [% OTIF Entregas],
                    "_fl", [Costo Logistico Total],
                    "_gps", [Desviacion GPS Entrega (m)]
                ),
                [_dp] > 0
            ),
            [_dp], DESC
        ),
        VAR _pName = Dim_Geografia_RD[Provincia]
        VAR _nChof = COALESCE(CALCULATE(DISTINCTCOUNT(Fact_Entregas_Logistica[Codigo_Chofer]), Dim_Geografia_RD[Provincia] = _pName), 0)
        VAR _chof = COALESCE(CALCULATE([Chofer Top 1 Provincia], Dim_Geografia_RD[Provincia] = _pName), "Chofer")
        VAR _foto = COALESCE(CALCULATE([Foto Chofer Top 1 Provincia], Dim_Geografia_RD[Provincia] = _pName), "https://randomuser.me/api/portraits/men/45.jpg")
        VAR _c = IF([_ot] >= 0.88, "#059669", IF([_ot] >= 0.84, "#2563EB", IF([_ot] >= 0.80, "#D97706", "#DC2626")))
        VAR _bg = IF([_ot] >= 0.88, "#DCFCE7", IF([_ot] >= 0.84, "#DBEAFE", IF([_ot] >= 0.80, "#FEF3C7", "#FEE2E2")))
        VAR _barW = INT(ROUND(MIN(100, MAX(12, [_ot] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:8px;background:#F8FAFC;border:1.5px solid #E2E8F0;border-left:5px solid " & _c & ";border-radius:8px;padding:6px 8px;flex:1;'>" &
          "<img src='" & _foto & "' style='width:34px;height:34px;border-radius:50%;object-fit:cover;border:2px solid " & _c & ";flex-shrink:0;'/>" &
          "<div style='flex:1;min-width:0;'>" &
            "<div style='display:flex;justify-content:space-between;align-items:center;gap:4px;'>" &
              "<span style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>📍 " & _pName & " <span style='color:#64748B;font-size:10px;font-weight:700;'>(" & FORMAT(_nChof,"#,##0") & " chof)</span></span>" &
              "<span style='background:" & _bg & ";color:" & _c & ";font-size:10px;font-weight:900;padding:1px 6px;border-radius:5px;white-space:nowrap;'>" & FORMAT([_ot],"0.0%") & "</span>" &
            "</div>" &
            "<div style='font-size:10px;color:#475569;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>🚛 Top 1: " & _chof & "</div>" &
            "<div style='display:flex;justify-content:space-between;align-items:center;margin-top:2px;font-size:10px;font-weight:800;color:#0F172A;'>" &
              "<span>" & FORMAT([_dp],"#,##0") & " desp · <span style='color:#64748B;font-weight:700;'>RD$ " & FORMAT(DIVIDE([_fl],1000000,0),"#,##0.0") & "M</span></span>" &
              "<span style='color:" & _c & ";'>🛰️ " & FORMAT([_gps],"#,##0") & "m</span>" &
            "</div>" &
            "<div style='background:#E2E8F0;height:4px;border-radius:3px;overflow:hidden;margin-top:2px;'><div style='background:" & _c & ";width:" & _barW & "%;height:100%;'></div></div>" &
          "</div>" &
        "</div>",
        "",
        [_dp], DESC
    )
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:10px 12px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:5px;margin-bottom:7px;flex-shrink:0;'>" &
    "<span style='font-size:12.5px;font-weight:900;color:#0F172A;'>🚛 MAPA LOGÍSTICO RD (32 PROVINCIAS) · CHOFER TOP 1 &amp; OTIF / GPS</span>" &
    "<span style='font-size:10px;font-weight:800;color:#334155;'>🟢 &ge;88% · 🔵 84-87% · 🟡 80-83% · 🔴 &lt;80%</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1.38fr 0.62fr;gap:10px;flex:1;min-height:0;'>" &
    "<div style='background:#F8FAFC;border:1.5px solid #E2E8F0;border-radius:10px;padding:4px;display:flex;align-items:center;justify-content:center;min-height:0;overflow:hidden;'>" &
      "<svg viewBox='0 -48 793 605' preserveAspectRatio='xMidYMid meet' style='width:100%;height:100%;display:block;'>" &
        _provPolys &
        _callouts &
      "</svg>" &
    "</div>" &
    "<div style='display:flex;flex-direction:column;gap:5px;height:100%;min-height:0;'>" &
      "<div style='font-size:10.5px;font-weight:900;color:#0369A1;text-transform:uppercase;letter-spacing:0.3px;flex-shrink:0;'>🚛 Top 5 Plazas · Chofer &amp; OTIF</div>" &
      _top5Cards &
    "</div>" &
  "</div>" &
"</div>"
```

**🖼️ Vista previa real en Power BI (`HTML_Mapa_RD_Choferes_Logistica`):**

![HTML_Mapa_RD_Choferes_Logistica](docs/screenshots/html_visuals/html_mapa_rd_choferes.png)

---

### 🧭 Guía Paso a Paso: Cómo Entender y Usar las Medidas DAX
Todas las métricas están centralizadas en la tabla **`_Medidas`** y siguen estándares de ingeniería BI:
- **Cero valores en blanco (`COALESCE`):** Las medidas base envuelven agregaciones para evitar tarjetas vacías al aplicar filtros estrictos.
- **Formato Dominicano (`RD$`):** Moneda en Pesos Dominicanos (`RD$ #,##0`) y variaciones porcentuales (`+0.0%` / `pp`).
- **Inteligencia de Tiempo (`SPLY` / `YoY`):** Comparan automáticamente el período seleccionado contra el mismo período del año anterior usando `Dim_Calendario[Fecha]`.

| Paso | Qué quieres analizar | Carpeta en `_Medidas` | Cómo usarla en tus visuales |
|---|---|---|---|
| **1** | **Ventas, Costos y Margen** | `01. Ventas y Rentabilidad` | Coloca `Ventas Netas`, `Margen Bruto` y `% Margen` en Tarjetas KPI o gráficos de línea con `Dim_Calendario[Anio_Mes]`. |
| **2** | **Metas y Quiebre de Pedidos** | `02. Metas, Pedidos y OKRs` | Cruza `Ventas Netas` vs `Meta Comercial` y `% Cumplimiento Pedido-Factura` por `Dim_Vendedores` o `Dim_Supervisores`. |
| **3** | **Preventa y Validación GPS** | `03. CRM Preventa y GPS` | Usa `% Visitas Presenciales GPS` y `% Efectividad Visitas` en matrices de vendedores para auditar cobertura en calle. |
| **4** | **Logística, OTIF y Flota** | `04. Logística y Flota GPS` | Evalúa `% OTIF Entregas`, `% Entregas GPS Verificadas` y `% Costo Logístico s/Venta` por `Dim_Choferes` y `Dim_Geografia_RD`. |
| **5** | **Perecederos (FEFO) y CxC** | `05. Producción, FEFO y CxC` | Monitorea `% Tasa Merma`, `Cartera Pendiente CxC` y `% Morosidad Cartera` con `Dim_Productos[Clasificacion_Perecedero]`. |
| **6** | **Finanzas, Nómina y ROI** | `06. Finanzas, RRHH, ROI y OKRs` | Combina `EBITDA`, `% Margen EBITDA` y `ROI Marketing` en el tablero financiero y OKRs gerenciales. |
| **7** | **Pareto 80/20 y Clasificación** | `07. ABC, Pareto, ML y Semáforos` | Agrega `Clase ABC Producto`, `Clase ABC Cliente` y `Cluster ML Cliente` en tablas y gráficos de dispersión. |
| **8** | **Tarjetas KPI y Badges HTML/SVG** | `08. Visuales HTML y SVG` | Asigna estas medidas al visual **HTML Content** para renderizar KPIs ejecutivos, barras de progreso y narrativas dinámicas. |
| **9** | **Mapas RD y Cuadrantes** | `09. Geo-Mapas, Clusters, Cuadrante y Narrativa` | Úsalas en mapas coropléticos de las 32 provincias y en la matriz del cuadrante de vendedores. |

### 🛠️ Cómo Crear y Aplicar la Tabla `_Medidas` desde Cero en Power BI Desktop
1. **Crear el contenedor de medidas:** En la pestaña *Inicio*, haz clic en **Especificar datos**, nombra la tabla `_Medidas` y presiona **Cargar**.
2. **Agregar las medidas DAX:** Haz clic derecho sobre `_Medidas` → **Nueva medida**, pega la fórmula DAX del manual y asigna su **Formato** (`RD$ #,##0`, `0.0%`, `#,##0`).
3. **Organizar en Carpetas (`Display Folders`):** Ve a la **Vista de Modelo**, selecciona una o varias medidas y en el panel *Propiedades* → **Carpeta de presentación** escribe el nombre de la carpeta (ej. `01. Ventas y Rentabilidad`).
4. **Activar ícono oficial de tabla de medidas:** Oculta la columna inicial `Columna1` (clic derecho → *Ocultar en la vista de informe*). Power BI convertirá `_Medidas` automáticamente en una tabla dedicada de medidas en la parte superior del panel *Datos*.
5. **Aplicar en visuales:** Arrastra las medidas a Tarjetas KPI, Gráficos de Línea/Barras, Matrices o al visual **HTML Content** (para las carpetas `08.` y `09.`).
---

## 📁 Estructura del Repositorio

```text
Consumo_Perecederos_BI_Pro/
├── PowerBI_Enterprise_360/
│   ├── ERP_CRM_Consumo_RD_360.pbip               # Proyecto Power BI (abrir con Power BI Desktop)
│   ├── ERP_CRM_Consumo_RD_360.Report/            # Definición PBIR (15 páginas, visuales, tema)
│   ├── ERP_CRM_Consumo_RD_360.SemanticModel/     # Modelo Semántico TMDL (22 tablas, 153 medidas)
│   ├── assets/                                   # Logos y recursos visuales HD
│   └── maps/                                     # GeoJSON / TopoJSON de República Dominicana
├── sql_server/                                   # Scripts SQL (DDL, FK, Vistas Analíticas, QA y ER)
├── docs/
│   ├── MANUAL_MEDIDAS_DAX.md                     # Manual técnico completo de las 153 medidas DAX
│   └── screenshots/                              # Capturas reales HD del dashboard y modelo
└── README.md                                     # Documentación integral (Arquitectura, Relaciones y DAX)
```

---

## ⚙️ Guía Rápida de Uso

### 1. Acceso Online Público (Sin instalación)
- 🌐 **[Abrir Dashboard Interactivo en Vivo (Power BI)](https://app.powerbi.com/view?r=eyJrIjoiZDJmNmUzZjctNWM4YS00NjA2LThmNTEtNWZjZTA5MmQ4MjM2IiwidCI6IjMwOTE4NjllLTFiNWMtNDlhNy1iZWQwLTA1ODJiMjBlYzg0NSIsImMiOjJ9)** *(acceso público, sin iniciar sesión)*.

### 2. Clonar el repositorio (Uso local)
```bash
git clone https://github.com/JUANCITOPENA/Consumo-Perecederos-BI-Pro-PowerBI-360.git
cd Consumo-Perecederos-BI-Pro-PowerBI-360
```

### 3. Desplegar la estructura en SQL Server
1. Ejecuta `sql_server/00_DDL_Completo_ERP_CRM_CONSUMO_RD_PRO.sql` en SSMS.
2. Ejecuta `sql_server/01_Relaciones_FK_y_Diagrama_SSMS.sql` y `sql_server/02_Vistas_Analiticas_ERP_CRM_RD.sql`.

### 4. Abrir en Power BI Desktop
1. Abre `PowerBI_Enterprise_360/ERP_CRM_Consumo_RD_360.pbip` en **Power BI Desktop** (con soporte **PBIP / PBIR / TMDL** habilitado).
2. Actualiza la conexión a tu instancia de SQL Server si aplica y presiona **Actualizar**.

---

## 👨‍💻 Autor & Arquitectura Oficial

<table>
  <tr>
    <td align="center" width="160">
      <img src="https://avatars.githubusercontent.com/u/38921558?v=4" width="120" alt="Ing. Juancito Peña Vizcaíno" /><br />
      <strong>Ing. Juancito Peña Vizcaíno</strong><br />
      <sub>República Dominicana 🇩🇴</sub>
    </td>
    <td>
      <p>
        <img src="https://img.shields.io/badge/Data%20Analyst-000000?style=flat-square" alt="Data Analyst" />
        <img src="https://img.shields.io/badge/Full%20Stack%20Dev-DA291C?style=flat-square" alt="Full Stack Dev" />
        <img src="https://img.shields.io/badge/AI%20%26%20API%20Expert-0D6EFD?style=flat-square" alt="AI & API Expert" />
        <img src="https://img.shields.io/badge/L%C3%ADder%20I%2BD%2Bi-FFC107?style=flat-square&logoColor=black" alt="Líder I+D+i" />
      </p>
      <p>
        <strong>Ingeniero en Sistemas y Computación</strong> con Postgrado en <strong>Ingeniería de Software</strong> y Maestría en <strong>Sistemas Mención Gerencial</strong> (<em>Universidad Dominicana O&amp;M</em>). Con más de <strong>15 años de trayectoria</strong>, transformo problemas de alta complejidad en soluciones escalables. Centrado en <strong>I+D+i (Investigación, Desarrollo e Innovación)</strong>, arquitecturas de <strong>IA Generativa (RAG / LLMs)</strong>, agentes autónomos con bases de datos y orquestación de APIs empresariales.
      </p>
      <p>
        🔬 <strong>Mi motor es el aprendizaje a través de los retos:</strong> me apasionan los <em>casos de uso reales</em>, las <strong>pruebas técnicas rigurosas</strong> y el diseño de soluciones directas a problemas de ingeniería. 🎓 Como <strong>docente universitario</strong> y creador del canal educativo <strong>@JuancitoDevV</strong>, comparto conocimiento práctico mediante proyectos de código abierto. 🚀
      </p>
      <p>
        <a href="https://www.linkedin.com/in/juancitope%C3%B1a/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
        <a href="https://www.youtube.com/@JuancitoDevV" target="_blank"><img src="https://img.shields.io/badge/YouTube-@JuancitoDevV-DC2626?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube" /></a>
        <a href="https://github.com/JUANCITOPENA" target="_blank"><img src="https://img.shields.io/badge/GitHub-JUANCITOPENA-000000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" /></a>
        <a href="https://twitter.com/JuancitoPenaV" target="_blank"><img src="https://img.shields.io/badge/X-@JuancitoPenaV-000000?style=for-the-badge&logo=x&logoColor=white" alt="X" /></a>
        <a href="mailto:juancito.pena@gmail.com"><img src="https://img.shields.io/badge/Email-juancito.pena%40gmail.com-0D6EFD?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
      </p>
    </td>
  </tr>
</table>

---

<div align="center">
  <sub>© 2026 <strong>Ing. Juancito Peña Vizcaíno (@JuancitoDevV)</strong> • Construido con estándares de Arquitectura Kimball, TMDL Estricto y Diseño Ejecutivo WCAG AAA.</sub>
</div>
