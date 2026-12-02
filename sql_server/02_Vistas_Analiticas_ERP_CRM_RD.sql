-- ============================================================================
-- SCRIPT 02: VISTAS ANALÍTICAS EJECUTIVAS (ERP + CRM + LOGÍSTICA + RRHH + BI)
-- Base de Datos : ERP_CRM_CONSUMO_RD_PRO
-- ============================================================================
USE [ERP_CRM_CONSUMO_RD_PRO];
GO

-- 1. P&L Mensual Ejecutivo (Ventas, Margen, Nómina, Logística, Marketing, EBITDA)
CREATE OR ALTER VIEW dbo.vw_Resumen_PnL_Mensual AS
WITH v_mes AS (
    SELECT
        c.Anio, c.Mes_Num, c.Anio_Mes, c.Anio_Mes_Orden,
        SUM(v.Subtotal_Neto) AS Ventas_Netas_RD,
        SUM(v.ITBIS_Neto)    AS ITBIS_Neto_RD,
        SUM(v.Total_Neto)    AS Total_Facturado_RD,
        SUM(v.Costo_Neto)    AS Costo_Ventas_RD,
        SUM(v.Margen_Neto)   AS Margen_Bruto_RD
    FROM dbo.Fact_Ventas v
    INNER JOIN dbo.Dim_Calendario c ON v.Fecha = c.Fecha
    GROUP BY c.Anio, c.Mes_Num, c.Anio_Mes, c.Anio_Mes_Orden
),
nom_mes AS (
    SELECT c.Anio_Mes, SUM(n.Costo_Total_Empresa_RD) AS Costo_Nomina_RD, SUM(n.Comisiones_RD) AS Comisiones_RD, SUM(n.Monto_Horas_Extras_RD) AS Horas_Extras_RD
    FROM dbo.Fact_Nomina_RRHH n
    INNER JOIN dbo.Dim_Calendario c ON n.Fecha_Mes = c.Fecha
    GROUP BY c.Anio_Mes
),
log_mes AS (
    SELECT c.Anio_Mes, SUM(e.Costo_Flete_Total_RD) AS Costo_Logistica_RD
    FROM dbo.Fact_Entregas_Logistica e
    INNER JOIN dbo.Dim_Calendario c ON e.Fecha_Despacho = c.Fecha
    GROUP BY c.Anio_Mes
),
mkt_mes AS (
    SELECT c.Anio_Mes, SUM(m.Inversion_Real_RD) AS Inversion_Marketing_RD
    FROM dbo.Fact_Marketing_Inversion m
    INNER JOIN dbo.Dim_Calendario c ON m.Fecha_Mes = c.Fecha
    GROUP BY c.Anio_Mes
)
SELECT
    v.Anio, v.Mes_Num, v.Anio_Mes, v.Anio_Mes_Orden,
    v.Ventas_Netas_RD,
    v.Margen_Bruto_RD,
    CAST(v.Margen_Bruto_RD / NULLIF(v.Ventas_Netas_RD, 0) AS DECIMAL(8,4)) AS Margen_Bruto_Pct,
    ISNULL(n.Costo_Nomina_RD, 0) AS Costo_Nomina_RD,
    ISNULL(n.Comisiones_RD, 0) AS Comisiones_RD,
    ISNULL(n.Horas_Extras_RD, 0) AS Horas_Extras_RD,
    ISNULL(l.Costo_Logistica_RD, 0) AS Costo_Logistica_RD,
    ISNULL(m.Inversion_Marketing_RD, 0) AS Inversion_Marketing_RD,
    (v.Margen_Bruto_RD - ISNULL(n.Costo_Nomina_RD, 0) - ISNULL(l.Costo_Logistica_RD, 0) - ISNULL(m.Inversion_Marketing_RD, 0)) AS EBITDA_Operativo_RD
FROM v_mes v
LEFT JOIN nom_mes n ON v.Anio_Mes = n.Anio_Mes
LEFT JOIN log_mes l ON v.Anio_Mes = l.Anio_Mes
LEFT JOIN mkt_mes m ON v.Anio_Mes = m.Anio_Mes;
GO

-- 2. ScoreCard Vendedores: Efectividad, Eficiencia, Eficacia y Auditoría GPS
CREATE OR ALTER VIEW dbo.vw_Efectividad_Vendedores_GPS AS
WITH vis AS (
    SELECT
        Codigo_Vendedor,
        COUNT(*) AS Total_Visitas,
        SUM(CASE WHEN Genero_Pedido = N'Sí' THEN 1 ELSE 0 END) AS Visitas_Con_Pedido,
        SUM(CASE WHEN Canal_Gestion = N'Visita Presencial Verificada' THEN 1 ELSE 0 END) AS Visitas_Presenciales_GPS,
        SUM(CASE WHEN Canal_Gestion = N'Gestión Remota / Llamada' THEN 1 ELSE 0 END) AS Visitas_Remotas_Llamada,
        AVG(Distancia_GPS_Metros) AS Promedio_Distancia_GPS_Metros,
        AVG(CAST(Duracion_Minutos AS DECIMAL(10,2))) AS Promedio_Duracion_Min
    FROM dbo.Fact_Visitas_Preventa
    GROUP BY Codigo_Vendedor
),
ven AS (
    SELECT Codigo_Vendedor, COUNT(DISTINCT ID_Venta) AS Total_Facturas, SUM(Subtotal_Neto) AS Ventas_Netas_RD, SUM(Margen_Neto) AS Margen_Neto_RD
    FROM dbo.Fact_Ventas
    GROUP BY Codigo_Vendedor
),
met AS (
    SELECT Codigo_Vendedor, SUM(Meta_Venta_Neta) AS Meta_Total_RD
    FROM dbo.Fact_Metas_Comerciales
    GROUP BY Codigo_Vendedor
)
SELECT
    v.Codigo_Vendedor, v.Vendedor, v.Foto_URL, s.Supervisor, s.Foto_URL AS Foto_Supervisor_URL,
    v.Codigo_Ruta, v.Micro_Zona_Exclusiva, v.Macro_Region, v.Tipo_Fuerza,
    f.Marca + N' ' + f.Modelo AS Vehiculo_Asignado,
    ISNULL(vi.Total_Visitas, 0) AS Total_Visitas,
    ISNULL(vi.Visitas_Con_Pedido, 0) AS Visitas_Con_Pedido,
    CAST(ISNULL(vi.Visitas_Con_Pedido, 0) * 1.0 / NULLIF(vi.Total_Visitas, 0) AS DECIMAL(8,4)) AS Efectividad_Visitas_Pct,
    CAST(ISNULL(vi.Visitas_Presenciales_GPS, 0) * 1.0 / NULLIF(vi.Total_Visitas, 0) AS DECIMAL(8,4)) AS Tasa_Presencial_GPS_Pct,
    ISNULL(vi.Visitas_Remotas_Llamada, 0) AS Visitas_Remotas_Llamada,
    CAST(ISNULL(vi.Promedio_Distancia_GPS_Metros, 0) AS DECIMAL(12,1)) AS Promedio_Distancia_GPS_Metros,
    ISNULL(ve.Total_Facturas, 0) AS Total_Facturas,
    ISNULL(ve.Ventas_Netas_RD, 0) AS Ventas_Netas_RD,
    ISNULL(ve.Margen_Neto_RD, 0) AS Margen_Neto_RD,
    ISNULL(me.Meta_Total_RD, 0) AS Meta_Total_RD,
    CAST(ISNULL(ve.Ventas_Netas_RD, 0) / NULLIF(me.Meta_Total_RD, 0) AS DECIMAL(8,4)) AS Eficacia_Cumplimiento_Meta_Pct
FROM dbo.Dim_Vendedores v
INNER JOIN dbo.Dim_Supervisores s ON v.Codigo_Supervisor = s.Codigo_Supervisor
INNER JOIN dbo.Dim_Flota_Vehiculos f ON v.Codigo_Vehiculo = f.Codigo_Vehiculo
LEFT JOIN vis vi ON v.Codigo_Vendedor = vi.Codigo_Vendedor
LEFT JOIN ven ve ON v.Codigo_Vendedor = ve.Codigo_Vendedor
LEFT JOIN met me ON v.Codigo_Vendedor = me.Codigo_Vendedor;
GO

-- 3. ScoreCard Logística y Choferes: OTIF, GPS Entrega, Eficiencia Flete
CREATE OR ALTER VIEW dbo.vw_Desempeno_Choferes_OTIF_GPS AS
SELECT
    ch.Codigo_Chofer, ch.Chofer, ch.Foto_URL, ch.Licencia_Tipo, ch.Tipo_Ruta_Logistica, ch.Macro_Region_Asignada,
    fl.Marca + N' ' + fl.Modelo AS Vehiculo, fl.Tipo_Vehiculo, fl.Refrigerado,
    COUNT(e.ID_Entrega) AS Total_Despachos,
    SUM(CASE WHEN e.OTIF = N'Sí' THEN 1 ELSE 0 END) AS Entregas_OTIF,
    CAST(SUM(CASE WHEN e.OTIF = N'Sí' THEN 1 ELSE 0 END) * 1.0 / NULLIF(SUM(CASE WHEN e.OTIF IN (N'Sí', N'No') THEN 1 ELSE 0 END), 0) AS DECIMAL(8,4)) AS OTIF_Pct,
    CAST(SUM(CASE WHEN e.Verificacion_GPS_Entrega = N'Entrega Presencial Verificada' THEN 1 ELSE 0 END) * 1.0 / NULLIF(COUNT(e.ID_Entrega), 0) AS DECIMAL(8,4)) AS Entrega_GPS_Verificada_Pct,
    CAST(AVG(e.Desviacion_GPS_Metros) AS DECIMAL(12,1)) AS Desviacion_GPS_Prom_Metros,
    SUM(e.Distancia_CEDIS_Km) AS Total_Km_Recorridos,
    SUM(e.Peso_Despachado_Kg) AS Total_Peso_Kg,
    SUM(e.Costo_Combustible_RD) AS Total_Combustible_RD,
    SUM(e.Costo_Flete_Total_RD) AS Total_Costo_Flete_RD
FROM dbo.Dim_Choferes ch
INNER JOIN dbo.Dim_Flota_Vehiculos fl ON ch.Codigo_Vehiculo = fl.Codigo_Vehiculo
LEFT JOIN dbo.Fact_Entregas_Logistica e ON ch.Codigo_Chofer = e.Codigo_Chofer
GROUP BY ch.Codigo_Chofer, ch.Chofer, ch.Foto_URL, ch.Licencia_Tipo, ch.Tipo_Ruta_Logistica, ch.Macro_Region_Asignada, fl.Marca, fl.Modelo, fl.Tipo_Vehiculo, fl.Refrigerado;
GO

-- 4. Cumplimiento Pedidos vs Facturación (85% - 110%) y Causas de Quiebre / Upselling
CREATE OR ALTER VIEW dbo.vw_Cumplimiento_Pedidos_Mensual AS
SELECT
    c.Anio, c.Mes_Num, c.Anio_Mes, c.Anio_Mes_Orden,
    COUNT(p.ID_Pedido_Linea) AS Lineas_Pedidas,
    SUM(p.Cantidad_Pedida) AS Unidades_Pedidas,
    SUM(p.Cantidad_Facturada) AS Unidades_Facturadas,
    SUM(p.Variacion_Cantidad) AS Variacion_Neta_Unidades,
    CAST(SUM(p.Cantidad_Facturada) * 1.0 / NULLIF(SUM(p.Cantidad_Pedida), 0) AS DECIMAL(8,4)) AS Cumplimiento_Pedido_Facturacion_Pct,
    SUM(p.Monto_Pedido_Bruto) AS Monto_Pedido_RD,
    SUM(p.Monto_Facturado_Bruto) AS Monto_Facturado_RD
FROM dbo.Fact_Pedidos p
INNER JOIN dbo.Dim_Calendario c ON p.Fecha_Pedido = c.Fecha
GROUP BY c.Anio, c.Mes_Num, c.Anio_Mes, c.Anio_Mes_Orden;
GO

-- 5. Aging de Cartera CxC por Provincia y Tipo de Negocio
CREATE OR ALTER VIEW dbo.vw_Aging_Cartera_CxC AS
SELECT
    g.Macro_Region, g.Provincia, cl.Tipo_Negocio, cb.Rango_Antiguedad_Saldo,
    COUNT(cb.ID_Cobro) AS Cantidad_Facturas,
    SUM(cb.Total_Neto_Facturado) AS Total_Facturado_RD,
    SUM(cb.Monto_Cobrado) AS Monto_Cobrado_RD,
    SUM(cb.Saldo_Pendiente) AS Saldo_Pendiente_RD,
    AVG(CAST(cb.Dias_Mora AS DECIMAL(10,1))) AS Dias_Mora_Promedio
FROM dbo.Fact_Gestion_Cobros cb
INNER JOIN dbo.Dim_Clientes cl ON cb.Codigo_Cliente = cl.Codigo_Cliente
INNER JOIN dbo.Dim_Geografia_RD g ON cb.Codigo_Provincia = g.Codigo_Provincia
GROUP BY g.Macro_Region, g.Provincia, cl.Tipo_Negocio, cb.Rango_Antiguedad_Saldo;
GO

-- 6. Alertas de Inventario FEFO y Rotación ABC al Cierre
CREATE OR ALTER VIEW dbo.vw_Alertas_Inventario_FEFO AS
SELECT
    a.Codigo_Producto, a.Producto, a.Categoria, a.Clasificacion_Perecedero, a.Rotacion_ABC,
    p.Categoria_Fiscal_DGII, p.Tipo_Abastecimiento, p.Proveedor_Planta,
    a.Inventario_Final, a.Stock_Minimo, a.Stock_Maximo, a.Status_Stock_Cierre,
    a.Dias_Inventario_DOH, a.Indice_Rotacion_Anual, a.Tasa_Merma_Pct,
    a.Costo_Inventario_Final, a.Valor_Inventario_Venta, a.Costo_Merma_Vencimiento
FROM dbo.Agg_Resumen_Inventario a
INNER JOIN dbo.Dim_Productos p ON a.Codigo_Producto = p.Codigo_Producto;
GO
