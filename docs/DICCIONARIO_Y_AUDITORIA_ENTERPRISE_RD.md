# Modelo Enterprise ERP + CRM + Supply Chain + Logística GPS + RRHH + Marketing (República Dominicana 2024–2026)

> **Proyecto:** `Consumo_Perecederos_BI_Pro`
> **Ubicación:** `C:\Users\User\Desktop\CARPETA DE TRABAJO DE ANTIGRAVITY CLI-JPV\Consumo_Perecederos_BI_Pro`
> **Período Cubierto:** `2024-01-01` a `2026-06-30` (`Dim_Calendario` desde `2023-12-01` para 0 blanks)
> **Estado QA Gate:** **12 / 12 CHECKS APROBADOS (100%)**

---

## 1. Cuatro Destinos Sincronizados (95,139 Filas en 21 Tablas)

| Destino | Ruta / Conexión | Peso / Rendimiento | Uso Principal |
| :--- | :--- | :---: | :--- |
| **1. Excel Multi-Hoja** | `data\Modelo_Enterprise_ERP_CRM_RD_2024_2026.xlsx` | `10.52 MB` | Importación directa a Power BI Desktop / auditoría visual |
| **2. Parquet ZSTD** | `data\parquet\*.parquet` (21 archivos) | `4.57 MB` | Analítica Python / Polars / DuckDB / Fabric |
| **3. SQLite 3 Relacional** | `data\erp_crm_rd.db` | `26.84 MB` | Prototipado rápido ERP/CRM offline y consultas SQL locales |
| **4. SQL Server LocalDB** | Servidor: `(localdb)\MSSQLLocalDB` · BD: **`ERP_CRM_CONSUMO_RD_PRO`** | 21 tablas + PKs + índices (`4.77s`) | Power BI (Import/DirectQuery) y Backend .NET / ERP-CRM real |

---

## 2. Resultados Oficiales de Auditoría QA Gate (12/12 Aprobados)

| Check | Módulo Auditado | Resultado Verificado |
| :---: | :--- | :--- |
| **01** | **Cobertura Nacional RD** | **32 demarcaciones** (Distrito Nacional + 31 provincias), **8 Supervisores**, **50 Vendedores**, **32 Choferes**, **82 Vehículos**, **5,000 Clientes**, **50 Productos** |
| **02** | **Fotos RandomUser API** | **100% URLs HD reales** en los **115 perfiles** (8 Supervisores, 50 Vendedores, 32 Choferes, 25 Planta/Admin), cacheadas en `data\randomuser_cache.json` |
| **03** | **Validación Fiscal DGII** | **2,649 RNC** (9 dígitos Módulo 11) + **2,351 Cédulas** (11 dígitos Módulo 10 Luhn) = **100% válidos** |
| **04** | **Facturación e-CF (Ley 32-23)** | **6,532 comprobantes** de 13 caracteres (`E31`: 5,034 · `E32`: 1,429 · `E44`: 43 · `E45`: 26) con vigencia estatal DGII y notas de crédito `E34` |
| **05** | **Ruteros Exclusivos GPS** | **50 rutas sin solapamiento** (25 en Gran Santo Domingo + 25 en Interior); cada cliente pertenece exactamente a 1 vendedor |
| **06** | **Cuadre Ventas == Cobros** | **`RD$ 1,779,745,206.47 == RD$ 1,779,745,206.47`** (**Diferencia: `0.00`**) |
| **07** | **Integridad `Dim_Calendario`** | **0 fechas huérfanas** en las 10 tablas de hechos |
| **08** | **Pedidos → Facturación (85%–110%)** | Global: **`96.69%`** · Rango Mensual: **`84.77%` a `110.52%`** · **`15,105` líneas facturadas** (nacidas de `16,060` líneas de pedido) |
| **09** | **GPS Preventa & Logística (Haversine)** | Visitas Presenciales `<=150m`: **`72.3%`** · Efectividad Pedido: **`35.9%`** · **OTIF Chofer: `82.9%`** · Entregas GPS Verificadas: **`84.7%`** |
| **10** | **Almacén FEFO & Merma** | Tasa Merma Global: **`4.48%`** · Cierre 50 SKUs: **25 Óptimo, 10 Bajo, 12 Crítico/Reorden, 3 Agotado** |
| **11** | **Nómina RRHH RD & P&L Ejecutivo** | Ventas Netas: **`RD$ 1,632.6M`** · Margen Bruto: **`RD$ 440.8M` (`27.0%`)** · Nómina Empresa: **`RD$ 238.4M` (`14.6%`)** · **EBITDA: `+RD$ 68.5M` (`+4.2%`)** |
| **12** | **Comisiones, Horas Extras & Marketing** | Comisiones: **`RD$ 14.62M`** · Horas Extras (35%/100%): **`RD$ 6.86M`** · Inversión Marketing: **`RD$ 10.46M`** · Ventas Atribuidas: **`RD$ 587.8M`** |

---

## 3. Catálogo de las 21 Tablas (Constelación Kimball sin Rutas Ambiguas)

### Dimensiones Conformadas (10)
1. `Dim_Calendario` (`943 × 19`) — PK: `Fecha`
2. `Dim_Geografia_RD` (`32 × 10`) — PK: `Codigo_Provincia` (32 demarcaciones con Lat/Lon y km desde CEDIS SD)
3. `Dim_Supervisores` (`8 × 9`) — PK: `Codigo_Supervisor` (con `Foto_URL`)
4. `Dim_Vendedores` (`50 × 16`) — PK: `Codigo_Vendedor` (con `Foto_URL`, `Codigo_Supervisor`, `Codigo_Ruta`, `Codigo_Vehiculo`)
5. `Dim_Choferes` (`32 × 11`) — PK: `Codigo_Chofer` (con `Foto_URL`, licencia Cat. 3/4, `Codigo_Vehiculo`)
6. `Dim_Flota_Vehiculos` (`82 × 12`) — PK: `Codigo_Vehiculo` (10 carros/SUVs SD + 15 motores SD + 25 vehículos interior + 12 reparto urbano SD + 20 camiones grandes troncales)
7. `Dim_Clientes` (`5,000 × 19`) — PK: `Codigo_Cliente` (10 tipos de negocio, RNC/Cédula DGII, Lat/Lon, rutero exclusivo)
8. `Dim_Productos` (`50 × 17`) — PK: `Codigo_Producto` (9 categorías, rotación ABC, peso kg, ITBIS DGII 0/16/18%, vida útil)
9. `Dim_Empleados_RRHH` (`115 × 12`) — PK: `Codigo_Empleado` (con `Foto_URL`, departamento, puesto, salario base)
10. `Dim_Campanas_Marketing` (`18 × 7`) — PK: `Codigo_Campana`

### Tablas de Hechos (10) + Snapshot Inventario (1)
11. `Fact_Visitas_Preventa` (`18,500 × 15`) — GPS Haversine metros/km, presencial vs llamada, efectividad de visita
12. `Fact_Pedidos` (`16,060 × 18`) — Demanda preventa vs facturado (85%–110%), motivos de quiebre y upselling
13. `Fact_Ventas` (`15,105 × 41`) — Facturación electrónica e-CF DGII, descuentos, ITBIS, ajustes/E34, márgenes netos
14. `Fact_Entregas_Logistica` (`6,354 × 23`) — Despachos desde CEDIS SD, GPS chofer Haversine, OTIF, combustible/flete
15. `Fact_Produccion` (`1,500 × 13`) — Órdenes planta/abastecimiento, horas parada, cuellos de botella
16. `Fact_Gestion_Almacen` (`19,546 × 21`) — Kardex FEFO por lote (entradas, producción, salidas, devoluciones, mermas)
17. `Fact_Gestion_Cobros` (`6,532 × 24`) — Cartera CxC por factura, aging mora, recuperado vs pendiente (cuadre `0.00`)
18. `Fact_Metas_Comerciales` (`1,500 × 7`) — Presupuesto Mes × Vendedor × Supervisor
19. `Fact_Nomina_RRHH` (`3,450 × 19`) — Nómina mensual RD (Salarios, HE 35%/100%, Comisiones, Incentivos, TSS AFP/SFS, ISR, Costo Patronal)
20. `Fact_Marketing_Inversion` (`212 × 9`) — Inversión mensual por campaña y macro-región, impresiones y leads
21. `Agg_Resumen_Inventario` (`50 × 23`) — Snapshot al `2026-06-30` con rotación anual, DOH, merma % y semáforo 🟢🟡🟠🔴

---

## 4. Scripts Reproducibles del Proyecto
- `scripts\maestros_rd.py`: Maestros RD, RandomUser API, generadores DGII RNC/Cédula, 50 rutas sin solapamiento, flota 82 vehículos y 5,000 clientes.
- `scripts\motor_erp_crm_rd.py`: Motor transaccional completo (Visitas GPS → Pedidos → Producción → Ventas e-CF → Almacén FEFO → Entregas GPS → Cobros → Metas → Nómina RRHH → Marketing).
- `scripts\exportador_multidestino.py`: Orquestador maestro + QA Gate 12 checks + exportación Excel/Parquet/SQLite/SQL Server.
- `scripts\cargar_sqlserver.py`: Cargador ultrarrápido Parquet → SQL Server `(localdb)\MSSQLLocalDB / ERP_CRM_CONSUMO_RD_PRO`.
