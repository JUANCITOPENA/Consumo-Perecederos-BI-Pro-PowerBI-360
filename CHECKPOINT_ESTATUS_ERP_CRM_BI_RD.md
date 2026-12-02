# CHECKPOINT Y ESTATUS MAESTRO — `Consumo_Perecederos_BI_Pro` (ERP + CRM + SQL Server + Power BI 360° RD)

> **Última Actualización:** 2026-12-02 03:31 (AST / RD)
> **Estado General:** 100% Operativo, Auditado, Versionado en Git y Respaldado en `.backup/`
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
  6. 4 Páginas Tooltip HD (`520×340`, `type: ReportPage`): `tooltip_vendedor`, `tooltip_chofer`, `tooltip_producto`, `tooltip_cliente`.
- **Errores Resueltos:** Frown `TableExInteractionManager (isMeasure)` corregido (`active: true` + `filterConfig` completo en tablas), Tooltips migrados a `type: 'ReportPage'`, gráficos descongestionados con medidas Top 10 y `rowPadding: 7D`.

---

## 4. Próximos Pasos Sugeridos para Continuar

1. Revisar/afinar en detalle los cambios manuales recientes en cada una de las 4 páginas del dashboard (colores condicionales por columna, mapas GPS con `Latitud`/`Longitud` de los 5,000 clientes y visitas/entregas, o páginas adicionales de Marketing/RRHH).
2. Si se requiere replicar en otra PC física de oficina (`192.168.2.22`), correr `python scripts\cargar_sqlserver.py 192.168.2.22` o restaurar `.backup\ERP_CRM_CONSUMO_RD_PRO.bak`.
3. Fase futura ERP/CRM Web/Móvil usando directamente `ERP_CRM_CONSUMO_RD_PRO` como base de datos real (.NET 9/10 Minimal API + Scalar / React / Flutter).
