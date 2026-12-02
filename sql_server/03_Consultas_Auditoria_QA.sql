-- ============================================================================
-- SCRIPT 03: CONSULTAS DE AUDITORÍA QA GATE EN SSMS
-- Base de Datos : ERP_CRM_CONSUMO_RD_PRO
-- ============================================================================
USE [ERP_CRM_CONSUMO_RD_PRO];
GO

-- 1. Inventario de tablas y conteo exacto de registros
SELECT t.name AS Tabla, p.rows AS Filas
FROM sys.tables t
INNER JOIN sys.partitions p ON t.object_id = p.object_id AND p.index_id IN (0, 1)
ORDER BY t.name;

-- 2. Cuadre Contable Exacto: Fact_Ventas == Fact_Gestion_Cobros (Diff debe ser 0.00)
SELECT
    (SELECT SUM(Total_Neto) FROM dbo.Fact_Ventas) AS Total_Fact_Ventas_RD,
    (SELECT SUM(Total_Neto_Facturado) FROM dbo.Fact_Gestion_Cobros) AS Total_Fact_Cobros_RD,
    (SELECT SUM(Total_Neto) FROM dbo.Fact_Ventas) - (SELECT SUM(Total_Neto_Facturado) FROM dbo.Fact_Gestion_Cobros) AS Diferencia_Cuadre;

-- 3. Cumplimiento Pedidos -> Facturación por Mes (Banda 85% - 110%)
SELECT TOP 12 * FROM dbo.vw_Cumplimiento_Pedidos_Mensual ORDER BY Anio_Mes_Orden DESC;

-- 4. P&L Mensual Ejecutivo (Últimos 12 meses)
SELECT TOP 12 * FROM dbo.vw_Resumen_PnL_Mensual ORDER BY Anio_Mes_Orden DESC;

-- 5. Top 10 Vendedores por Ventas Netas + Auditoría GPS + Foto URL
SELECT TOP 10 * FROM dbo.vw_Efectividad_Vendedores_GPS ORDER BY Ventas_Netas_RD DESC;

-- 6. Desempeño de Choferes (OTIF + GPS Entrega)
SELECT TOP 10 * FROM dbo.vw_Desempeno_Choferes_OTIF_GPS ORDER BY OTIF_Pct DESC;

-- 7. Alertas de Inventario Crítico / Agotado al Cierre
SELECT * FROM dbo.vw_Alertas_Inventario_FEFO
WHERE Status_Stock_Cierre IN (N'Agotado', N'Stock Crítico / Reorden')
ORDER BY Inventario_Final ASC;

-- 8. Cobertura de Clientes y Ventas por Macro-Región y Provincia (32 Demarcaciones RD)
SELECT
    g.Macro_Region, g.Provincia,
    COUNT(DISTINCT cl.Codigo_Cliente) AS Total_Clientes,
    COUNT(DISTINCT v.ID_Venta) AS Total_Facturas,
    ISNULL(SUM(v.Subtotal_Neto), 0) AS Ventas_Netas_RD
FROM dbo.Dim_Geografia_RD g
LEFT JOIN dbo.Dim_Clientes cl ON g.Codigo_Provincia = cl.Codigo_Provincia
LEFT JOIN dbo.Fact_Ventas v ON g.Codigo_Provincia = v.Codigo_Provincia
GROUP BY g.Macro_Region, g.Provincia
ORDER BY Ventas_Netas_RD DESC;
GO
