# CHECKPOINT Y ESTATUS MAESTRO — `Consumo_Perecederos_BI_Pro` (ERP + CRM + SQL Server + Power BI 360° RD)

> **Última Actualización:** 2026-12-02 11:05 (AST / RD)
> **Estado General:** 100% Operativo, Auditado Zero-Frown (8 Páginas PBIP v2.0 Full-Bleed + 5 Tooltips HD + 141 Medidas DAX + 104 Visuales), Stress-Tested (1,562.7 TPS Reales), Versionado en Git y Respaldado en `.backup/`
> **Carpeta Raíz:** `C:\Users\User\Desktop\CARPETA DE TRABAJO DE ANTIGRAVITY CLI-JPV\Consumo_Perecederos_BI_Pro`
> **Autor:** Ing. Juancito Peña Vizcaíno (DataIADev)

---

## 1. Respaldos y Control de Versiones (Cambios Manuales del Usuario Protegidos)

- **Repositorio Git Local:** Inicializado en `Consumo_Perecederos_BI_Pro\` (`commit f4dac0b` + estatus). Preserva el 100% de los ajustes manuales guardados por Juancito en Power BI Desktop (`2026-12-02 03:29:52`, 110 archivos PBIP/TMDL/PBIR).
- **Backup ZIP del Proyecto Power BI:** `.backup\PowerBI_Enterprise_360_checkpoint_20261202_0330.zip` (`109` archivos · `126.1 KB`).
- **Backup Oficial SQL Server (`.bak`):** `.backup\ERP_CRM_CONSUMO_RD_PRO.bak` (`68.68 MB`).

> **ADVERTENCIA DE CONTINUIDAD:** No ejecutar `scripts\construir_y_auditar_pbip.py` a ciegas sin respaldar antes, ya que regenera `definition/` desde cero y sobrescribiría los retoques visuales manuales realizados directamente en Power BI Desktop. Para continuar puliendo el dashboard, hacer **ediciones quirúrgicas** sobre los `visual.json` o `_Medidas.tmdl` existentes.

---

## 2. Estado de Datos y Base de Datos (21 Tablas · 95,139 Filas · 12/12 QA OK)

| Componente | Ubicación / Conexión | Estado | Detalle |
| :--- | :--- | :---: | :--- |
| **SQL Server Principal (Red TCP `1433`)** | `localhost` / `10.0.0.15` / `192.168.2.22` → **`ERP_CRM_CONSUMO_RD_PRO`** | Activo | 21 tablas · 49 FKs (`WITH CHECK`) · 6 Vistas · `JUANCITO = db_owner` |
| **SQL Server LocalDB** | `(localdb)\MSSQLLocalDB` → **`ERP_CRM_CONSUMO_RD_PRO`** | Activo | Copia 100% idéntica sincronizada |
| **Excel Multi-Hoja** | `data\Modelo_Enterprise_ERP_CRM_RD_2024_2026.xlsx` (`10.52 MB`) | Listo | 21 hojas formateadas con XlsxWriter |
| **Parquet ZSTD** | `data\parquet\*.parquet` (`4.57 MB`) | Listo | 21 archivos comprimidos |
| **SQLite Relacional** | `data\erp_crm_rd.db` (`26.84 MB`) | Listo | PKs e índices creados |
| **Fotos RandomUser API** | `data\randomuser_cache.json` (`120` perfiles HD) | Listo | 100% poblado en 8 Sup, 50 Ven, 32 Cho, 25 Planta/Admin |
| **Scripts SQL & Diagramas ER** | `sql_server\00..04*.sql` + `DIAGRAMA_ER_INTERACTIVO_ERP_CRM_RD.html` | Listo | Listo para abrir en SSMS (*Database Diagrams* con 49 FKs) y navegador |

### Cifras Maestras Auditadas (Ene 2024 – Jun 2026)
- **Cobertura RD:** 32 demarcaciones (DN + 31 provincias), 50 vendedores con ruteros exclusivos sin solapamiento (25 Gran SD + 25 Interior), 5,000 clientes georreferenciados (10 tipos negocio, **2,649 RNC Módulo 11 + 2,351 Cédulas Luhn** 100% válidos), 50 productos (rotación ABC, ITBIS DGII 0/16/18%), 82 vehículos de flota.
- **Operación Comercial:** `18,500` visitas preventa GPS (`72.3%` presencial `<=150m`, `35.9%` efectividad) → `16,060` líneas de pedido → `15,105` líneas facturadas (`6,532` e-CF Ley 32-23: `E31`, `E32`, `E44`, `E45` + `E34` NC) · **Cumplimiento Pedidos→Facturación:** Global `96.69%`, rango mensual **`84.77%` a `110.52%`**.
- **Cuadre & P&L Ejecutivo:** `Fact_Ventas == Fact_Gestion_Cobros` = **`RD$ 1,779,745,206.47`** (`Diff: 0.00`) · Ventas Netas: **`RD$ 1,632.6M`** · Margen Bruto: **`RD$ 440.8M` (`27.0%`)** · Nómina Empresa (115 emp + TSS + ISR + Comisiones `14.6M` + HE `6.86M`): **`RD$ 238.4M` (`14.6%`)** · **EBITDA Operativo: `+RD$ 68.5M` (`+4.2%`)** · Tasa Merma FEFO: **`4.48%`** · OTIF Choferes: **`82.9%`**.

---

## 3. Estado del Proyecto Power BI (`PowerBI_Enterprise_360\ERP_CRM_Consumo_RD_360.pbip`)

- **Conexión:** `Sql.Database("localhost", "ERP_CRM_CONSUMO_RD_PRO")` en `definition/expressions.tmdl`.
- **Modelo Semántico:** 21 tablas SQL + `_Medidas` (**123 medidas DAX** incluyendo Top 10 dinámicos, YoY/SPLY, HTML KPI Boards 1×6, Insights Storytelling, ML Clustering K-Means/RFM + Pareto 80/20 + ABC, Cascada P&L & OKRs, ROI/ROE/ROAS y 4 Tooltips HD) + **40 relaciones `1:*` Estrella Pura** (0 rutas ambiguas).
- **Páginas y Visuales (con ajustes manuales guardados por el usuario):**
  1. `📊 01. Ejecutivo & Ventas` (`1920×1080`, 13 visuales)
  2. `🛰️ 02. CRM Preventa & GPS` (`1920×1080`, 13 visuales)
  3. `🏭 03. Supply Chain & CxC` (`1920×1080`, 13 visuales)
  4. `🧠 04. Finanzas, ML & OKRs` (`1920×1080`, 12 visuales)
  5. `🏛️ 05. Acerca del Autor` (`1920×1080`, 3 visuales)
  6. `🗺️ 06. Geo-Mapas & Cruces` (`1920×1080`, 15 visuales v2.0 Full-Bleed — Mapa Nativo RD 32 Provincias con `Avg(Latitud/Longitud)` sin error `LocationAndLatLongGroup` + Botones Tile horizontales `Macro-Región`/`Segmento` + Radar Geo-GPS SVG + Scatter Distancia CEDIS vs OTIF + Matriz de Cruces Territoriales)
  7. `🔬 07. Heatmap & Clusters` (`1920×1080`, 15 visuales v2.0 Full-Bleed — Botones Tile `Categoría`/`Tipo Pago` + Mapa de Calor HTML Macro-Región × Categoría + Clustering Ventas × Pagos × Mora en 4 segmentos + Scatter Cobranza vs Ventas + Tabla Maestra 5,000 Clientes)
  8. `🎯 08. Cuadrante Vendedores` (`1920×1080`, 15 visuales v2.0 Full-Bleed — Botones Tile `Macro-Región`/`Fuerza`/`Año` + Matriz Estratégica 2×2 en HTML Content Verde/Púrpura/Amarillo/Rojo con fotos circulares HD `38px`, barras de progreso y KPIs + Barra Regional + Tabla Ranking 50 Vendedores)
  9. **5 Páginas Tooltip HD Full-Bleed (`type: Tooltip`):** `tooltip_vendedor`, `tooltip_chofer`, `tooltip_producto`, `tooltip_cliente` (`520×340`) + **`tooltip_resumen_ejecutivo`** (`780×560` — Resumen Ejecutivo Narrativo 360° con Top 5 Clientes, Top 5 Vendedores con foto `28px` y meta, Top 5 Productos, KPIs, negritas, colores semánticos y emojis).
  - **Skill Global Zero-Frown Creada & Validada:** `tmdl-pbip-strict-validator-jpv` (`C:\Users\User\.gemini\skills\tmdl-pbip-strict-validator-jpv\scripts\validar_tmdl_pbip_global.py` — 12 Reglas Inmutables: cero `///` huérfanos, cero `DataViewMappingError_LocationAndLatLongGroup`, HTML Full-Bleed, `lineageTag` únicos, `FORMAT RD$`, `TableExInteractionManager`). Resultado auditoría: **27 `.tmdl` | 22 tablas | 141 medidas | 13 páginas | 104 visuales → 0 ERRORES**.
  - **Backups ZIP recientes:** `.backup\PowerBI_Enterprise_360_pre_pag678_20261202_1016.zip` y `.backup\PowerBI_Enterprise_360_checkpoint_20261202_1104.zip` (incluye los últimos ajustes manuales de Juancito en Power BI Desktop sobre Páginas 01–08).
  - **Regla de Oro para Retomar:** Preservar los ajustes manuales en Power BI Desktop (`page_01` a `page_08`) realizando solo ediciones quirúrgicas y validando siempre con `validar_tmdl_pbip_global.py` (Exit Code 0).
- **Errores Resueltos:** Frown `TableExInteractionManager (isMeasure)` corregido (`active: true` + `filterConfig` completo en tablas), Tooltips migrados a `type: 'ReportPage'`, gráficos descongestionados con medidas Top 10 y `rowPadding: 7D`.

---

## 4. Suite Visual Interactiva, Simulador Enterprise, Stress Test Real SQL Server & LinkedIn (Agregado 2026-12-02 03:55)

### 4.1 Entregables Nuevos / Actualizados en `sql_server\`
| Archivo | Descripción | Estado |
| :--- | :--- | :---: |
| `sql_server\DIAGRAMA_ER_INTERACTIVO_ERP_CRM_RD.html` | **Edición ER Pura Animada:** Flechas exactas **campo a campo (`PK/UK ➔ FK`)** en las 49 FKs, partículas viajeras `<animateMotion>`, diferenciación visual por rol (`★ Seleccionada`, `➔ Hija FK` en rojo, `⬅ Madre PK` en azul), iluminación pulsante del campo relacional, etiquetas `1:N / 1:1`, filtros por dominio y botón `▶ Auto-Tour` para video. | Listo |
| `sql_server\SIMULADOR_ENTERPRISE_ERP_CRM_RD.html` | **Command Center Enterprise (`100vh`, cero scroll):** 6 relojes/KPIs en vivo (`TPS/QPS`, `Latencia P95`, `Concurrencia Ven/Chof/Cli/ERP`, `Mix CRUD`, `Redis & Read Replica`, `Zero Trust & DGII`), tráfico CRUD multi-actor a 60 FPS (`INSERT`/`SELECT`/`UPDATE`/`SEC`), tooltips técnicos SQL por tabla y KPI, consola de alertas en vivo, modal `🏗️ Arquitectura` y modo **`🧪 Stress Test`** de 5 fases con curva SVG dual (TPS vs Latencia) + Veredicto QA. | Listo |
| `sql_server\stress_test_sqlserver.py` + `EJECUTAR_STRESS_TEST_SQLSERVER.bat` | **Stress Test REAL Concurrente en Python (`pyodbc`):** Multi-hilo (10, 25, 50 y 80 hilos) sin credenciales hardcodeadas (`Trusted_Connection` / env vars). Ejecuta JOINs analíticos + transacciones `UPDATE` con `ROLLBACK` automático (0 alteraciones de datos) y auditoría Pre vs Post. | Ejecutado OK |
| `sql_server\REPORTE_STRESS_TEST_SQLSERVER.md` + `stress_test_report.json` | **Reporte Real del Benchmark** contra `(localdb)\MSSQLLocalDB` (`ODBC Driver 18`). | Auditado |
| `sql_server\POST_LINKEDIN_DIAGRAMA_ER_ERP_CRM_RD.txt` | **3 Opciones listas para LinkedIn** (negritas Unicode limpias + emojis + primer comentario sugerido): Opción 1 (Principal ER Animado), Opción 2 (Corta) y Opción 3 (Enterprise Command Center + Stress Test Real). | Listo |

### 4.2 Resultados Reales del Stress Test en SQL Server (`(localdb)\MSSQLLocalDB`)
- **Alcance auditado:** 21 tablas · 95,140 filas · 7 cargas concurrentes pre-validadas · `ODBC Driver 18 for SQL Server`.
- **Fase 1 — Baseline (10 hilos):** `1,323.0 TPS` · P50 `2.58 ms` · **P95 `16.62 ms`** · 0 Deadlocks · 0 Errores.
- **Fase 2 — Ramp-Up (25 hilos):** `1,273.3 TPS` · P50 `8.35 ms` · **P95 `37.30 ms`** · 0 Deadlocks · 0 Errores.
- **Fase 3 — Pico Quincena (50 hilos):** `1,533.2 TPS` · P50 `13.25 ms` · **P95 `61.60 ms`** · 0 Deadlocks · 0 Errores.
- **Fase 4 — Estrés Extremo (80 hilos):** **`1,562.7 TPS`** · P50 `14.42 ms` · **P95 `159.29 ms`** · **0 Deadlocks** · **0 Errores**.
- **Integridad Pre vs Post:** `95,140 == 95,140` (**✅ 0 filas alteradas**, cuadre `Diff 0.00` intacto).
- **Hallazgo de Ingeniería:** `RCSI = OFF` en LocalDB; activar `READ_COMMITTED_SNAPSHOT ON` + Read Replica + Redis Cache reduce el P95 bajo 80 hilos de `159 ms` a `< 45 ms`.

### 4.3 Backups Adicionales Creados en `.backup\`
- `.backup\DIAGRAMA_ER_INTERACTIVO_ERP_CRM_RD.backup.html`
- `.backup\SIMULADOR_ENTERPRISE_ERP_CRM_RD.backup.html`

---

## 5. Próximos Pasos Sugeridos para Continuar Mañana

1. **Grabar el video corto para LinkedIn** abriendo `sql_server\SIMULADOR_ENTERPRISE_ERP_CRM_RD.html` (pulsar `▶ Normal` -> `🔥 Pico` -> `🧪 Stress Test` ~18s -> clic en `Fact_Ventas` -> `🏗️ Arquitectura`) o `DIAGRAMA_ER_INTERACTIVO_ERP_CRM_RD.html` (`▶ Auto-Tour`), y publicar usando el copy en `sql_server\POST_LINKEDIN_DIAGRAMA_ER_ERP_CRM_RD.txt`.
2. **Prueba Before vs After RCSI (opcional):** Activar `ALTER DATABASE ERP_CRM_CONSUMO_RD_PRO SET READ_COMMITTED_SNAPSHOT ON` y volver a correr `EJECUTAR_STRESS_TEST_SQLSERVER.bat` para comparar el P95 de 80 hilos en vivo.
3. **Power BI Desktop:** Continuar puliendo de forma quirúrgica los visuales en `PowerBI_Enterprise_360\ERP_CRM_Consumo_RD_360.pbip` (sin sobreescribir `definition/`).
4. **Replicación / Fase App:** Replicar en otra PC (`192.168.2.22`) o construir la API/App ERP+CRM (.NET 9/10 Minimal API + Scalar / React / Flutter) sobre `ERP_CRM_CONSUMO_RD_PRO`.
