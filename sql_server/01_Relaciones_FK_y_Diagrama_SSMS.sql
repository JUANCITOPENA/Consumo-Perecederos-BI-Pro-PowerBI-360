-- ============================================================================
-- SCRIPT 01: INTEGRIDAD REFERENCIAL (FOREIGN KEYS) Y SOPORTE DIAGRAMA SSMS
-- Base de Datos : ERP_CRM_CONSUMO_RD_PRO
-- Servidor      : (localdb)\MSSQLLocalDB
-- Estándar      : Constelación Kimball Enterprise (10 Dimensiones + 10 Hechos + 1 Agg)
-- Nota SSMS     : Tras ejecutar este script, abra SSMS -> ERP_CRM_CONSUMO_RD_PRO
--                 -> Database Diagrams -> New Database Diagram -> Seleccione las
--                 21 tablas y SSMS dibujará todas las relaciones 1:* automáticamente.
-- ============================================================================
USE [ERP_CRM_CONSUMO_RD_PRO];
GO

SET NOCOUNT ON;
GO

-- 1. Miembro Desconocido / Orgánico en Dim_Campanas_Marketing (Estándar Kimball)
IF NOT EXISTS (SELECT 1 FROM dbo.Dim_Campanas_Marketing WHERE Codigo_Campana = N'SIN-CAMPANA')
BEGIN
    INSERT INTO dbo.Dim_Campanas_Marketing
        (Codigo_Campana, Nombre_Campana, Canal_Marketing, Fecha_Inicio, Fecha_Fin, Presupuesto_RD, Objetivo_Comercial)
    VALUES
        (N'SIN-CAMPANA', N'Venta Orgánica (Sin Campaña)', N'Orgánico / Preventa Regular', '2023-01-01', '2026-12-31', 0.00, N'Operación regular sin campaña promocional');
END;
GO

-- 2. Garantizar restricción UNIQUE en Fact_Gestion_Cobros(ID_Venta) para enlace 1:1 con Entregas
IF NOT EXISTS (SELECT 1 FROM sys.key_constraints WHERE name = N'UQ_Fact_Gestion_Cobros_ID_Venta')
BEGIN
    ALTER TABLE dbo.Fact_Gestion_Cobros
    ADD CONSTRAINT UQ_Fact_Gestion_Cobros_ID_Venta UNIQUE (ID_Venta);
END;
GO

-- ============================================================================
-- A. RELACIONES ENTRE DIMENSIONES (COPO DE NIEVE CONTROLADO / JERARQUÍAS RD)
-- ============================================================================
-- Dim_Vendedores -> Dim_Supervisores, Dim_Geografia_RD, Dim_Flota_Vehiculos
IF OBJECT_ID(N'dbo.FK_Dim_Vendedores_Supervisor', N'F') IS NULL
    ALTER TABLE dbo.Dim_Vendedores WITH CHECK ADD CONSTRAINT FK_Dim_Vendedores_Supervisor
        FOREIGN KEY (Codigo_Supervisor) REFERENCES dbo.Dim_Supervisores (Codigo_Supervisor);

IF OBJECT_ID(N'dbo.FK_Dim_Vendedores_Provincia', N'F') IS NULL
    ALTER TABLE dbo.Dim_Vendedores WITH CHECK ADD CONSTRAINT FK_Dim_Vendedores_Provincia
        FOREIGN KEY (Codigo_Provincia_Base) REFERENCES dbo.Dim_Geografia_RD (Codigo_Provincia);

IF OBJECT_ID(N'dbo.FK_Dim_Vendedores_Vehiculo', N'F') IS NULL
    ALTER TABLE dbo.Dim_Vendedores WITH CHECK ADD CONSTRAINT FK_Dim_Vendedores_Vehiculo
        FOREIGN KEY (Codigo_Vehiculo) REFERENCES dbo.Dim_Flota_Vehiculos (Codigo_Vehiculo);

-- Dim_Choferes -> Dim_Flota_Vehiculos
IF OBJECT_ID(N'dbo.FK_Dim_Choferes_Vehiculo', N'F') IS NULL
    ALTER TABLE dbo.Dim_Choferes WITH CHECK ADD CONSTRAINT FK_Dim_Choferes_Vehiculo
        FOREIGN KEY (Codigo_Vehiculo) REFERENCES dbo.Dim_Flota_Vehiculos (Codigo_Vehiculo);

-- Dim_Clientes -> Dim_Geografia_RD, Dim_Vendedores (Exclusividad Territorial 1:N)
IF OBJECT_ID(N'dbo.FK_Dim_Clientes_Provincia', N'F') IS NULL
    ALTER TABLE dbo.Dim_Clientes WITH CHECK ADD CONSTRAINT FK_Dim_Clientes_Provincia
        FOREIGN KEY (Codigo_Provincia) REFERENCES dbo.Dim_Geografia_RD (Codigo_Provincia);

IF OBJECT_ID(N'dbo.FK_Dim_Clientes_Vendedor', N'F') IS NULL
    ALTER TABLE dbo.Dim_Clientes WITH CHECK ADD CONSTRAINT FK_Dim_Clientes_Vendedor
        FOREIGN KEY (Codigo_Vendedor) REFERENCES dbo.Dim_Vendedores (Codigo_Vendedor);
GO

-- ============================================================================
-- B. RELACIONES DE TABLAS DE HECHOS HACIA DIMENSIONES CONFORMADAS (1:*)
-- ============================================================================

-- 1. Fact_Visitas_Preventa
IF OBJECT_ID(N'dbo.FK_Visitas_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Visitas_Preventa WITH CHECK ADD CONSTRAINT FK_Visitas_Calendario
        FOREIGN KEY (Fecha_Visita) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Visitas_Vendedor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Visitas_Preventa WITH CHECK ADD CONSTRAINT FK_Visitas_Vendedor
        FOREIGN KEY (Codigo_Vendedor) REFERENCES dbo.Dim_Vendedores (Codigo_Vendedor);

IF OBJECT_ID(N'dbo.FK_Visitas_Supervisor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Visitas_Preventa WITH CHECK ADD CONSTRAINT FK_Visitas_Supervisor
        FOREIGN KEY (Codigo_Supervisor) REFERENCES dbo.Dim_Supervisores (Codigo_Supervisor);

IF OBJECT_ID(N'dbo.FK_Visitas_Cliente', N'F') IS NULL
    ALTER TABLE dbo.Fact_Visitas_Preventa WITH CHECK ADD CONSTRAINT FK_Visitas_Cliente
        FOREIGN KEY (Codigo_Cliente) REFERENCES dbo.Dim_Clientes (Codigo_Cliente);

IF OBJECT_ID(N'dbo.FK_Visitas_Provincia', N'F') IS NULL
    ALTER TABLE dbo.Fact_Visitas_Preventa WITH CHECK ADD CONSTRAINT FK_Visitas_Provincia
        FOREIGN KEY (Codigo_Provincia) REFERENCES dbo.Dim_Geografia_RD (Codigo_Provincia);

-- 2. Fact_Pedidos
IF OBJECT_ID(N'dbo.FK_Pedidos_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Pedidos WITH CHECK ADD CONSTRAINT FK_Pedidos_Calendario
        FOREIGN KEY (Fecha_Pedido) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Pedidos_Visita', N'F') IS NULL
    ALTER TABLE dbo.Fact_Pedidos WITH CHECK ADD CONSTRAINT FK_Pedidos_Visita
        FOREIGN KEY (ID_Visita) REFERENCES dbo.Fact_Visitas_Preventa (ID_Visita);

IF OBJECT_ID(N'dbo.FK_Pedidos_Cliente', N'F') IS NULL
    ALTER TABLE dbo.Fact_Pedidos WITH CHECK ADD CONSTRAINT FK_Pedidos_Cliente
        FOREIGN KEY (Codigo_Cliente) REFERENCES dbo.Dim_Clientes (Codigo_Cliente);

IF OBJECT_ID(N'dbo.FK_Pedidos_Vendedor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Pedidos WITH CHECK ADD CONSTRAINT FK_Pedidos_Vendedor
        FOREIGN KEY (Codigo_Vendedor) REFERENCES dbo.Dim_Vendedores (Codigo_Vendedor);

IF OBJECT_ID(N'dbo.FK_Pedidos_Supervisor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Pedidos WITH CHECK ADD CONSTRAINT FK_Pedidos_Supervisor
        FOREIGN KEY (Codigo_Supervisor) REFERENCES dbo.Dim_Supervisores (Codigo_Supervisor);

IF OBJECT_ID(N'dbo.FK_Pedidos_Provincia', N'F') IS NULL
    ALTER TABLE dbo.Fact_Pedidos WITH CHECK ADD CONSTRAINT FK_Pedidos_Provincia
        FOREIGN KEY (Codigo_Provincia) REFERENCES dbo.Dim_Geografia_RD (Codigo_Provincia);

IF OBJECT_ID(N'dbo.FK_Pedidos_Producto', N'F') IS NULL
    ALTER TABLE dbo.Fact_Pedidos WITH CHECK ADD CONSTRAINT FK_Pedidos_Producto
        FOREIGN KEY (Codigo_Producto) REFERENCES dbo.Dim_Productos (Codigo_Producto);

IF OBJECT_ID(N'dbo.FK_Pedidos_Campana', N'F') IS NULL
    ALTER TABLE dbo.Fact_Pedidos WITH CHECK ADD CONSTRAINT FK_Pedidos_Campana
        FOREIGN KEY (Codigo_Campana) REFERENCES dbo.Dim_Campanas_Marketing (Codigo_Campana);

-- 3. Fact_Ventas (Facturación Electrónica e-CF DGII)
IF OBJECT_ID(N'dbo.FK_Ventas_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Ventas WITH CHECK ADD CONSTRAINT FK_Ventas_Calendario
        FOREIGN KEY (Fecha) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Ventas_PedidoLinea', N'F') IS NULL
    ALTER TABLE dbo.Fact_Ventas WITH CHECK ADD CONSTRAINT FK_Ventas_PedidoLinea
        FOREIGN KEY (ID_Pedido_Linea) REFERENCES dbo.Fact_Pedidos (ID_Pedido_Linea);

IF OBJECT_ID(N'dbo.FK_Ventas_Vendedor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Ventas WITH CHECK ADD CONSTRAINT FK_Ventas_Vendedor
        FOREIGN KEY (Codigo_Vendedor) REFERENCES dbo.Dim_Vendedores (Codigo_Vendedor);

IF OBJECT_ID(N'dbo.FK_Ventas_Supervisor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Ventas WITH CHECK ADD CONSTRAINT FK_Ventas_Supervisor
        FOREIGN KEY (Codigo_Supervisor) REFERENCES dbo.Dim_Supervisores (Codigo_Supervisor);

IF OBJECT_ID(N'dbo.FK_Ventas_Cliente', N'F') IS NULL
    ALTER TABLE dbo.Fact_Ventas WITH CHECK ADD CONSTRAINT FK_Ventas_Cliente
        FOREIGN KEY (Codigo_Cliente) REFERENCES dbo.Dim_Clientes (Codigo_Cliente);

IF OBJECT_ID(N'dbo.FK_Ventas_Provincia', N'F') IS NULL
    ALTER TABLE dbo.Fact_Ventas WITH CHECK ADD CONSTRAINT FK_Ventas_Provincia
        FOREIGN KEY (Codigo_Provincia) REFERENCES dbo.Dim_Geografia_RD (Codigo_Provincia);

IF OBJECT_ID(N'dbo.FK_Ventas_Producto', N'F') IS NULL
    ALTER TABLE dbo.Fact_Ventas WITH CHECK ADD CONSTRAINT FK_Ventas_Producto
        FOREIGN KEY (Codigo_Producto) REFERENCES dbo.Dim_Productos (Codigo_Producto);

IF OBJECT_ID(N'dbo.FK_Ventas_Campana', N'F') IS NULL
    ALTER TABLE dbo.Fact_Ventas WITH CHECK ADD CONSTRAINT FK_Ventas_Campana
        FOREIGN KEY (Codigo_Campana) REFERENCES dbo.Dim_Campanas_Marketing (Codigo_Campana);

-- 4. Fact_Entregas_Logistica (GPS Choferes & Flota)
IF OBJECT_ID(N'dbo.FK_Entregas_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Entregas_Logistica WITH CHECK ADD CONSTRAINT FK_Entregas_Calendario
        FOREIGN KEY (Fecha_Despacho) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Entregas_Chofer', N'F') IS NULL
    ALTER TABLE dbo.Fact_Entregas_Logistica WITH CHECK ADD CONSTRAINT FK_Entregas_Chofer
        FOREIGN KEY (Codigo_Chofer) REFERENCES dbo.Dim_Choferes (Codigo_Chofer);

IF OBJECT_ID(N'dbo.FK_Entregas_Vehiculo', N'F') IS NULL
    ALTER TABLE dbo.Fact_Entregas_Logistica WITH CHECK ADD CONSTRAINT FK_Entregas_Vehiculo
        FOREIGN KEY (Codigo_Vehiculo) REFERENCES dbo.Dim_Flota_Vehiculos (Codigo_Vehiculo);

IF OBJECT_ID(N'dbo.FK_Entregas_Cliente', N'F') IS NULL
    ALTER TABLE dbo.Fact_Entregas_Logistica WITH CHECK ADD CONSTRAINT FK_Entregas_Cliente
        FOREIGN KEY (Codigo_Cliente) REFERENCES dbo.Dim_Clientes (Codigo_Cliente);

IF OBJECT_ID(N'dbo.FK_Entregas_Provincia', N'F') IS NULL
    ALTER TABLE dbo.Fact_Entregas_Logistica WITH CHECK ADD CONSTRAINT FK_Entregas_Provincia
        FOREIGN KEY (Codigo_Provincia) REFERENCES dbo.Dim_Geografia_RD (Codigo_Provincia);

IF OBJECT_ID(N'dbo.FK_Entregas_FacturaCobro', N'F') IS NULL
    ALTER TABLE dbo.Fact_Entregas_Logistica WITH CHECK ADD CONSTRAINT FK_Entregas_FacturaCobro
        FOREIGN KEY (ID_Venta) REFERENCES dbo.Fact_Gestion_Cobros (ID_Venta);

-- 5. Fact_Produccion
IF OBJECT_ID(N'dbo.FK_Produccion_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Produccion WITH CHECK ADD CONSTRAINT FK_Produccion_Calendario
        FOREIGN KEY (Fecha_Orden) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Produccion_Producto', N'F') IS NULL
    ALTER TABLE dbo.Fact_Produccion WITH CHECK ADD CONSTRAINT FK_Produccion_Producto
        FOREIGN KEY (Codigo_Producto) REFERENCES dbo.Dim_Productos (Codigo_Producto);

-- 6. Fact_Gestion_Almacen (Kardex FEFO)
IF OBJECT_ID(N'dbo.FK_Almacen_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Gestion_Almacen WITH CHECK ADD CONSTRAINT FK_Almacen_Calendario
        FOREIGN KEY (Fecha_Movimiento) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Almacen_Producto', N'F') IS NULL
    ALTER TABLE dbo.Fact_Gestion_Almacen WITH CHECK ADD CONSTRAINT FK_Almacen_Producto
        FOREIGN KEY (Codigo_Producto) REFERENCES dbo.Dim_Productos (Codigo_Producto);

-- 7. Fact_Gestion_Cobros (Cartera CxC)
IF OBJECT_ID(N'dbo.FK_Cobros_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Gestion_Cobros WITH CHECK ADD CONSTRAINT FK_Cobros_Calendario
        FOREIGN KEY (Fecha_Emision) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Cobros_Cliente', N'F') IS NULL
    ALTER TABLE dbo.Fact_Gestion_Cobros WITH CHECK ADD CONSTRAINT FK_Cobros_Cliente
        FOREIGN KEY (Codigo_Cliente) REFERENCES dbo.Dim_Clientes (Codigo_Cliente);

IF OBJECT_ID(N'dbo.FK_Cobros_Vendedor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Gestion_Cobros WITH CHECK ADD CONSTRAINT FK_Cobros_Vendedor
        FOREIGN KEY (Codigo_Vendedor) REFERENCES dbo.Dim_Vendedores (Codigo_Vendedor);

IF OBJECT_ID(N'dbo.FK_Cobros_Provincia', N'F') IS NULL
    ALTER TABLE dbo.Fact_Gestion_Cobros WITH CHECK ADD CONSTRAINT FK_Cobros_Provincia
        FOREIGN KEY (Codigo_Provincia) REFERENCES dbo.Dim_Geografia_RD (Codigo_Provincia);

-- 8. Fact_Metas_Comerciales
IF OBJECT_ID(N'dbo.FK_Metas_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Metas_Comerciales WITH CHECK ADD CONSTRAINT FK_Metas_Calendario
        FOREIGN KEY (Fecha_Mes) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Metas_Vendedor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Metas_Comerciales WITH CHECK ADD CONSTRAINT FK_Metas_Vendedor
        FOREIGN KEY (Codigo_Vendedor) REFERENCES dbo.Dim_Vendedores (Codigo_Vendedor);

IF OBJECT_ID(N'dbo.FK_Metas_Supervisor', N'F') IS NULL
    ALTER TABLE dbo.Fact_Metas_Comerciales WITH CHECK ADD CONSTRAINT FK_Metas_Supervisor
        FOREIGN KEY (Codigo_Supervisor) REFERENCES dbo.Dim_Supervisores (Codigo_Supervisor);

-- 9. Fact_Nomina_RRHH
IF OBJECT_ID(N'dbo.FK_Nomina_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Nomina_RRHH WITH CHECK ADD CONSTRAINT FK_Nomina_Calendario
        FOREIGN KEY (Fecha_Mes) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Nomina_Empleado', N'F') IS NULL
    ALTER TABLE dbo.Fact_Nomina_RRHH WITH CHECK ADD CONSTRAINT FK_Nomina_Empleado
        FOREIGN KEY (Codigo_Empleado) REFERENCES dbo.Dim_Empleados_RRHH (Codigo_Empleado);

-- 10. Fact_Marketing_Inversion
IF OBJECT_ID(N'dbo.FK_Marketing_Calendario', N'F') IS NULL
    ALTER TABLE dbo.Fact_Marketing_Inversion WITH CHECK ADD CONSTRAINT FK_Marketing_Calendario
        FOREIGN KEY (Fecha_Mes) REFERENCES dbo.Dim_Calendario (Fecha);

IF OBJECT_ID(N'dbo.FK_Marketing_Campana', N'F') IS NULL
    ALTER TABLE dbo.Fact_Marketing_Inversion WITH CHECK ADD CONSTRAINT FK_Marketing_Campana
        FOREIGN KEY (Codigo_Campana) REFERENCES dbo.Dim_Campanas_Marketing (Codigo_Campana);

-- 11. Agg_Resumen_Inventario (1:1 con Dim_Productos)
IF OBJECT_ID(N'dbo.FK_AggInventario_Producto', N'F') IS NULL
    ALTER TABLE dbo.Agg_Resumen_Inventario WITH CHECK ADD CONSTRAINT FK_AggInventario_Producto
        FOREIGN KEY (Codigo_Producto) REFERENCES dbo.Dim_Productos (Codigo_Producto);
GO

-- Verificar conteo total de Foreign Keys creadas y válidas
SELECT COUNT(*) AS Total_Foreign_Keys_Activas
FROM sys.foreign_keys
WHERE is_disabled = 0;
GO
