# Plan Maestro: Modelo de Datos Enterprise ERP + CRM + Supply Chain + BI (República Dominicana 2024–2026)

> Copia sincronizada en proyecto del plan maestro de arquitectura de datos para `Consumo_Perecederos_BI_Pro`.
> Ver detalle completo interactivo en el artefacto de conversación `plan_arquitectura_erp_crm_rd.md`.

## Resumen Ejecutivo del Alcance
- **Cobertura Nacional:** 32 demarcaciones oficiales de República Dominicana (Distrito Nacional + 31 Provincias) con coordenadas GPS reales y CEDIS central en Santo Domingo.
- **Estructura Comercial sin Solapamiento:** 8 Supervisores + 50 Vendedores (25 en Gran Santo Domingo + 25 en el interior según densidad comercial/poblacional) + 5,000 Clientes georreferenciados en 10 tipos de negocios.
- **Fotos Reales:** Integración con `randomuser.me/api/` (con caché local JSON) para Supervisores, Vendedores, Choferes y Empleados.
- **Catálogo:** 50 Productos con rotación ABC (rápida/media/lenta), vida útil perecedera y fiscalidad real DGII (ITBIS 0%, 16%, 18%).
- **Fiscalidad DGII:** RNC (Módulo 11) y Cédula (Luhn Módulo 10) ficticios matemáticamente válidos + Facturación Electrónica e-CF (`E31`, `E32`, `E34`, `E44`, `E45`) con vigencia estatal.
- **Flota Nacional (82 unidades):** 50 vehículos comerciales (10 carros/SUVs + 15 motores en SD; 25 carros/camionetas en provincias) + 32 unidades de reparto (camionetas urbanas, camiones medianos y camiones grandes refrigerados desde CEDIS).
- **Flujo End-to-End (19 Tablas = 10 Dimensiones + 9 Hechos):** Marketing → Visitas Preventa GPS (Haversine metros/km) → Pedidos (~17,000 líneas con cumplimiento dinámico **85%–110%**: quiebres reales + upselling/ajuste caja master/backorder) → Producción & Inventario FEFO → Facturación e-CF (~15,000 líneas) → Entregas Logística GPS Chofer (OTIF) → Cobros CxC (Cuadre 0.00) → Nómina RRHH RD (Salarios, Horas Extras 35%/100%, Comisiones, Incentivos, TSS/ISR).
- **Salidas Triple Formato:** Excel Multi-Hoja (`.xlsx`) + Parquet (`.parquet`) + Base Relacional SQLite (`.db` lista para migrar a SQL Server y construir el futuro ERP/CRM).
