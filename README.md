<div align="center">

<img src="PowerBI_Enterprise_360/assets/logo_consumo_rd_360.png" alt="ERP/CRM Consumo RD 360° Logo" width="180" />

# 🚀 ERP / CRM Consumo & Perecederos RD 360° — Enterprise BI Suite

**Plataforma End-to-End de Inteligencia de Negocios, Ingeniería de Datos, SQL Server Enterprise y Power BI Modular (PBIP / PBIR / TMDL)**

[![Ver en Power BI Service](https://img.shields.io/badge/🚀%20Ver%20Dashboard%20Online-Power%20BI%20Service-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://app.powerbi.com/groups/167169bb-d19c-4844-bbcb-4629c76e31d7/reports/040db232-5836-4172-8ee7-e335c6929864?pbi_source=Substrate&login_hint=JUANCITOPENA%40JUANCITOPENAV.onmicrosoft.com)
[![Power BI](https://img.shields.io/badge/Power%20BI-PBIP%20%7C%20PBIR%20%7C%20TMDL-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](PowerBI_Enterprise_360/ERP_CRM_Consumo_RD_360.pbip)
[![DAX](https://img.shields.io/badge/DAX-153%20Medidas-0078D4?style=for-the-badge)](docs/MANUAL_MEDIDAS_DAX.md)
[![SQL Server](https://img.shields.io/badge/SQL%20Server-Enterprise%20DDL%20%26%20QA-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)](sql_server/)
[![Python](https://img.shields.io/badge/Python-ETL%20%26%20PBIP%20Engine-3776AB?style=for-the-badge&logo=python&logoColor=white)](scripts/)
[![Kimball](https://img.shields.io/badge/Arquitectura-Star%20Schema%20(22%20Tablas%20%7C%2040%20Rel.)-10B981?style=for-the-badge)](docs/ARQUITECTURA_Y_RELACIONES.md)

<br />

<img src="docs/screenshots/00_portada.jpg" alt="Portada Dashboard Power BI — ERP/CRM Consumo RD 360°" width="100%" />

</div>

---

## 🎯 Visión Ejecutiva del Proyecto

**ERP / CRM Consumo & Perecederos RD 360°** es una solución analítica integral diseñada para empresas de **distribución masiva, alimentos y productos perecederos en República Dominicana** (moneda `RD$`, geografía nacional por regiones/provincias y control FEFO de frescura).

El proyecto cubre el ciclo completo de datos **End-to-End**:
1. **Generación & Simulación Realista (Python):** Motor transaccional multi-año (2023–2026) con estacionalidad comercial, rutas GPS, cadena de frío, cuentas por cobrar (CxC), nómina y campañas de marketing.
2. **Data Warehouse en SQL Server:** Scripts completos de DDL, llaves foráneas, vistas analíticas, auditoría QA y pruebas de estrés (`sql_server/`).
3. **Modelo Semántico Power BI (TMDL):** Esquema en Estrella (Kimball) con **22 tablas** (10 Dimensiones, 10 Hechos, 1 Agregada, 1 Tabla de Medidas) y **40 relaciones activas**.
4. **Reporte Ejecutivo Modular (PBIR):** **9 páginas ejecutivas** + **6 tooltips HD**, visuales HTML/SVG personalizados, geo-mapas de República Dominicana, análisis ABC/Pareto, clustering de clientes y cuadrante de vendedores.

---

## 🏗️ Arquitectura End-to-End

```mermaid
flowchart LR
    A["🐍 Motor ETL Python<br/>(scripts/)"] --> B["🗄️ SQL Server Enterprise<br/>(DDL, FK, Vistas, QA)"]
    A --> C["📦 Exportador Multidestino<br/>(Parquet / Excel / SQLite)"]
    B --> D["🧠 Modelo Semántico TMDL<br/>(22 Tablas | 40 Rel. | 153 DAX)"]
    C --> D
    D --> E["📊 Reporte Power BI PBIR<br/>(9 Páginas + 6 Tooltips HD)"]
```

---

## 🕸️ Modelo Semántico en Power BI (22 Tablas • 40 Relaciones)

<p align="center">
  <img src="docs/screenshots/modelo_estrella_relaciones.jpg" alt="Diagrama del Modelo Semántico en Power BI — Esquema en Estrella" width="100%" />
</p>

> 👉 Ver el diagrama Mermaid y la matriz completa de las 40 relaciones TMDL en **[docs/ARQUITECTURA_Y_RELACIONES.md](docs/ARQUITECTURA_Y_RELACIONES.md)**.

---

## 📊 Catálogo de Páginas del Dashboard (15 Vistas)

### Páginas Ejecutivas (9)
| # | Página | Enfoque Analítico Principal | Visuales |
|---|---|---|---|
| `00` | **🏠 00. Portada** | Navegación ejecutiva, branding corporativo y accesos directos a módulos | 11 |
| `01` | **📊 01. Ejecutivo & Ventas** | Ventas Netas vs Meta, Margen Bruto, Mix de Categorías, Top Provincias y Productos ABC | 16 |
| `02` | **🛰️ 02. CRM Preventa & GPS** | Efectividad de vendedores, visitas preventa GPS, pedidos vs facturación y flota de choferes | 16 |
| `03` | **🏭 03. Supply Chain & CxC** | Control FEFO (perecederos), producción, estado de stock y aging de Cuentas por Cobrar | 16 |
| `04` | **🧠 04. Finanzas, ML & OKRs** | Rentabilidad neta, nómina por departamento, ROI de marketing y semáforos OKR | 13 |
| `05` | **🏛️ 05. Acerca del Autor** | Ficha técnica de autoría, stack tecnológico y gobernanza BI | 3 |
| `06` | **🗺️ 06. Geo-Mapas & Cruces** | Distribución geográfica en República Dominicana (GeoJSON) y cruces multidimensionales | 15 |
| `07` | **🔬 07. Heatmap & Clusters** | Segmentación de clientes (Scatter/Clusters), comportamiento de pagos y mapas de calor | 15 |
| `08` | **🎯 08. Cuadrante Vendedores** | Matriz de desempeño comercial (Volumen vs Rentabilidad/Cumplimiento) por año | 15 |

### Tooltips HD Personalizados (6)
- `🚛 Tooltip Chofer HD` • `🏢 Tooltip Cliente HD` • `📦 Tooltip Producto HD` • `📋 Tooltip Resumen Ejecutivo` • `📦 Tooltip Top 10 Productos` • `💼 Tooltip Vendedor HD`

---

## 📚 Documentación Técnica Completa

| Documento | Descripción |
|---|---|
| 📐 **[Manual Completo de Medidas DAX (153 Medidas)](docs/MANUAL_MEDIDAS_DAX.md)** | Fórmulas DAX documentadas por carpeta funcional (`01` a `09`), formatos y lógica de negocio. |
| 🕸️ **[Arquitectura y Matriz de Relaciones (40 Relaciones)](docs/ARQUITECTURA_Y_RELACIONES.md)** | Diagrama Mermaid ER del Esquema en Estrella y tabla completa de relaciones TMDL. |
| 📖 **[Diccionario y Auditoría Enterprise RD](docs/DICCIONARIO_Y_AUDITORIA_ENTERPRISE_RD.md)** | Definición de tablas, granularidad y reglas de negocio del dominio comercial RD. |
| ⭐ **[Mapeo y Auditoría del Modelo Estrella](docs/MAPEO_Y_AUDITORIA_MODELO_ESTRELLA.md)** | Trazabilidad entre origen transaccional, SQL Server y Modelo Semántico. |
| 🗺️ **[Plan Maestro ERP/CRM BI RD](docs/PLAN_MAESTRO_ERP_CRM_BI_RD.md)** | Alcance funcional, módulos cubiertos y estándares de diseño. |
| 🗄️ **[Diagrama ER SQL Server](sql_server/DIAGRAMA_ER_ERP_CRM_CONSUMO_RD_PRO.md)** | Modelo entidad-relación físico y reporte de Stress Test en SQL Server. |

---

## 📐 Resumen del Motor DAX (153 Medidas)

El modelo centraliza todas las métricas en la tabla `_Medidas` organizadas en 9 carpetas:
- **01. Ventas y Rentabilidad** (18 medidas)
- **02. Metas, Pedidos y OKRs** (11 medidas)
- **03. CRM Preventa y GPS** (11 medidas)
- **04. Logística y Flota GPS** (14 medidas)
- **05. Producción, FEFO y CxC** (21 medidas)
- **06. Finanzas, RRHH, ROI y OKRs** (18 medidas)
- **07. ABC, Pareto, ML y Semáforos** (15 medidas)
- **08. Visuales HTML y SVG** (19 medidas)
- **09. Geo-Mapas, Clusters, Cuadrante y Narrativa** (26 medidas)

👉 Ver el código completo de las 153 medidas en **[docs/MANUAL_MEDIDAS_DAX.md](docs/MANUAL_MEDIDAS_DAX.md)**.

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

## 📁 Estructura del Repositorio

```text
Consumo_Perecederos_BI_Pro/
├── PowerBI_Enterprise_360/
│   ├── ERP_CRM_Consumo_RD_360.pbip               # Proyecto Power BI (abrir con Power BI Desktop)
│   ├── ERP_CRM_Consumo_RD_360.Report/            # Definición PBIR (15 páginas, visuales, tema)
│   ├── ERP_CRM_Consumo_RD_360.SemanticModel/     # Modelo Semántico TMDL (22 tablas, 153 medidas)
│   ├── assets/                                   # Logos y recursos visuales HD
│   └── maps/                                     # GeoJSON / TopoJSON de República Dominicana
├── scripts/                                      # Motor Python ETL, generador de datos y PBIP Builder
├── sql_server/                                   # DDL, FK, Vistas Analíticas, QA y Stress Test
├── docs/                                         # Manual DAX, Relaciones, Diccionario y Capturas
└── README.md                                     # Documentación principal
```

---

## ⚙️ Guía Rápida de Instalación y Ejecución

### 1. Clonar el repositorio
```bash
git clone https://github.com/JUANCITOPENA/Consumo-Perecederos-BI-Pro-PowerBI-360.git
cd Consumo-Perecederos-BI-Pro-PowerBI-360
```

### 2. Generar los datos (Parquet / Excel / SQLite)
> *Nota: Los binarios pesados (`*.xlsx`, `*.db`, `data/parquet/`) están excluidos del repositorio vía `.gitignore` para mantenerlo ligero y reproducible.*
```bash
pip install pandas numpy pyarrow openpyxl faker
python scripts/generar_modelo_estrella_pro.py
```

### 3. (Opcional) Desplegar en SQL Server
1. Ejecuta `sql_server/00_DDL_Completo_ERP_CRM_CONSUMO_RD_PRO.sql` en SSMS.
2. Ejecuta `python scripts/cargar_sqlserver.py` para poblar las tablas.
3. Ejecuta `sql_server/01_Relaciones_FK_y_Diagrama_SSMS.sql` y `02_Vistas_Analiticas_ERP_CRM_RD.sql`.

### 4. Abrir el Dashboard (Online o Local)
- **🌐 Acceso Online (Power BI Service):** [Abrir Dashboard Interactivo en Power BI Service](https://app.powerbi.com/groups/167169bb-d19c-4844-bbcb-4629c76e31d7/reports/040db232-5836-4172-8ee7-e335c6929864?pbi_source=Substrate&login_hint=JUANCITOPENA%40JUANCITOPENAV.onmicrosoft.com) *(requiere cuenta autorizada en el workspace)*.
- **💻 Acceso Local (Power BI Desktop):**
  1. Asegúrate de tener **Power BI Desktop** actualizado (con soporte para proyectos **PBIP / PBIR / TMDL** habilitado en *Opciones > Características de versión preliminar*).
  2. Abre `PowerBI_Enterprise_360/ERP_CRM_Consumo_RD_360.pbip`.
  3. Actualiza la ruta de origen en Power Query si es necesario y presiona **Actualizar**.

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
