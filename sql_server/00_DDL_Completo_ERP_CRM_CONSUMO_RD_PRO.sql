-- ============================================================================
-- SCRIPT 00: DDL MAESTRO COMPLETO (21 TABLAS + PKs + UQ + FKs + ÍNDICES)
-- Base de Datos : ERP_CRM_CONSUMO_RD_PRO
-- Generado      : 100% sincronizado con el esquema vivo en (localdb)\MSSQLLocalDB
-- ============================================================================
IF DB_ID(N'ERP_CRM_CONSUMO_RD_PRO') IS NULL
    CREATE DATABASE [ERP_CRM_CONSUMO_RD_PRO];
GO
USE [ERP_CRM_CONSUMO_RD_PRO];
GO

IF OBJECT_ID(N'dbo.[Dim_Calendario]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Calendario] (
    [Fecha] DATE NOT NULL,
    [Anio] BIGINT NULL,
    [Semestre] NVARCHAR(42) NULL,
    [Trimestre] NVARCHAR(42) NULL,
    [Anio_Trimestre] NVARCHAR(47) NULL,
    [Mes_Num] BIGINT NULL,
    [Mes_Nombre] NVARCHAR(50) NULL,
    [Mes_Corto] NVARCHAR(43) NULL,
    [Anio_Mes] NVARCHAR(47) NULL,
    [Anio_Mes_Orden] BIGINT NULL,
    [Fecha_Mes] DATE NULL,
    [Semana_Anio] BIGINT NULL,
    [Dia_Mes] BIGINT NULL,
    [Dia_Semana_Num] BIGINT NULL,
    [Dia_Semana] NVARCHAR(49) NULL,
    [Es_Fin_Semana] NVARCHAR(42) NULL,
    [Es_Quincena] NVARCHAR(42) NULL,
    [Es_Feriado_RD] NVARCHAR(42) NULL,
    [Temporada] NVARCHAR(74) NULL,
    CONSTRAINT [PK_Dim_Calendario] PRIMARY KEY CLUSTERED ([Fecha])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Campanas_Marketing]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Campanas_Marketing] (
    [Codigo_Campana] NVARCHAR(24) NOT NULL,
    [Nombre_Campana] NVARCHAR(77) NULL,
    [Canal_Marketing] NVARCHAR(70) NULL,
    [Fecha_Inicio] DATE NULL,
    [Fecha_Fin] DATE NULL,
    [Presupuesto_RD] BIGINT NULL,
    [Objetivo_Comercial] NVARCHAR(90) NULL,
    CONSTRAINT [PK_Dim_Campanas_Marketing] PRIMARY KEY CLUSTERED ([Codigo_Campana])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Choferes]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Choferes] (
    [Codigo_Chofer] NVARCHAR(24) NOT NULL,
    [Chofer] NVARCHAR(58) NULL,
    [Foto_URL] NVARCHAR(88) NULL,
    [Telefono] NVARCHAR(52) NULL,
    [Licencia_Tipo] NVARCHAR(60) NULL,
    [Tipo_Ruta_Logistica] NVARCHAR(61) NULL,
    [Macro_Region_Asignada] NVARCHAR(58) NULL,
    [Codigo_Vehiculo] NVARCHAR(24) NULL,
    [Base_Salida] NVARCHAR(59) NULL,
    [Salario_Base_RD] BIGINT NULL,
    [Fecha_Ingreso] DATE NULL,
    CONSTRAINT [PK_Dim_Choferes] PRIMARY KEY CLUSTERED ([Codigo_Chofer])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Clientes]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Clientes] (
    [Codigo_Cliente] NVARCHAR(24) NOT NULL,
    [Cliente] NVARCHAR(81) NULL,
    [Tipo_Negocio] NVARCHAR(73) NULL,
    [Segmento_Comercial] NVARCHAR(67) NULL,
    [Tipo_Documento_DGII] NVARCHAR(46) NULL,
    [RNC_Cedula] NVARCHAR(24) NULL,
    [Tipo_Comprobante_Default] NVARCHAR(43) NULL,
    [Codigo_Provincia] NVARCHAR(24) NULL,
    [Provincia] NVARCHAR(62) NULL,
    [Macro_Region] NVARCHAR(58) NULL,
    [Latitud] DECIMAL(12,6) NULL,
    [Longitud] DECIMAL(12,6) NULL,
    [Codigo_Vendedor] NVARCHAR(24) NULL,
    [Codigo_Ruta] NVARCHAR(24) NULL,
    [Dia_Visita_Rutero] NVARCHAR(49) NULL,
    [Frecuencia_Visita] NVARCHAR(49) NULL,
    [Metodos_Pago_Habilitados] NVARCHAR(87) NULL,
    [Limite_Credito_RD] BIGINT NULL,
    [Fecha_Alta_Cliente] DATE NULL,
    CONSTRAINT [PK_Dim_Clientes] PRIMARY KEY CLUSTERED ([Codigo_Cliente])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Empleados_RRHH]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Empleados_RRHH] (
    [Codigo_Empleado] NVARCHAR(24) NOT NULL,
    [Codigo_Rol_Ref] NVARCHAR(24) NULL,
    [Nombre_Completo] NVARCHAR(59) NULL,
    [Foto_URL] NVARCHAR(88) NULL,
    [Departamento] NVARCHAR(65) NULL,
    [Puesto] NVARCHAR(81) NULL,
    [Macro_Region] NVARCHAR(58) NULL,
    [Fecha_Ingreso] DATE NULL,
    [Salario_Base_RD] BIGINT NULL,
    [Elegible_Horas_Extras] NVARCHAR(42) NULL,
    [Elegible_Comisiones] NVARCHAR(42) NULL,
    [Estado_Empleado] NVARCHAR(46) NULL,
    CONSTRAINT [PK_Dim_Empleados_RRHH] PRIMARY KEY CLUSTERED ([Codigo_Empleado])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Flota_Vehiculos]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Flota_Vehiculos] (
    [Codigo_Vehiculo] NVARCHAR(24) NOT NULL,
    [Placa_RD] NVARCHAR(47) NULL,
    [Flota_Operacion] NVARCHAR(72) NULL,
    [Marca] NVARCHAR(55) NULL,
    [Modelo] NVARCHAR(65) NULL,
    [Tipo_Vehiculo] NVARCHAR(65) NULL,
    [Anio_Fabricacion] BIGINT NULL,
    [Capacidad_Kg] BIGINT NULL,
    [Refrigerado] NVARCHAR(42) NULL,
    [Consumo_Km_Galon] DECIMAL(18,2) NULL,
    [Costo_Mantenimiento_Mensual_RD] BIGINT NULL,
    [Base_Operacion] NVARCHAR(59) NULL,
    CONSTRAINT [PK_Dim_Flota_Vehiculos] PRIMARY KEY CLUSTERED ([Codigo_Vehiculo])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Geografia_RD]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Geografia_RD] (
    [Codigo_Provincia] NVARCHAR(24) NOT NULL,
    [Provincia] NVARCHAR(62) NULL,
    [Ciudad_Cabecera] NVARCHAR(74) NULL,
    [Macro_Region] NVARCHAR(58) NULL,
    [Latitud_Centro] DECIMAL(12,6) NULL,
    [Longitud_Centro] DECIMAL(12,6) NULL,
    [Distancia_CEDIS_Km] DECIMAL(18,2) NULL,
    [Tiempo_Transito_Horas] DECIMAL(18,2) NULL,
    [Peso_Mercado_Pct] DECIMAL(12,4) NULL,
    [Serie_Cedula] NVARCHAR(43) NULL,
    CONSTRAINT [PK_Dim_Geografia_RD] PRIMARY KEY CLUSTERED ([Codigo_Provincia])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Productos]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Productos] (
    [Codigo_Producto] NVARCHAR(24) NOT NULL,
    [Producto] NVARCHAR(81) NULL,
    [Categoria] NVARCHAR(62) NULL,
    [Clasificacion_Perecedero] NVARCHAR(64) NULL,
    [Vida_Util_Dias] BIGINT NULL,
    [Rotacion_ABC] NVARCHAR(50) NULL,
    [Peso_Unitario_Kg] DECIMAL(18,2) NULL,
    [Precio_Compra_Base] DECIMAL(18,2) NULL,
    [Precio_Venta_Base] DECIMAL(18,2) NULL,
    [Margen_Unitario_Base] DECIMAL(18,2) NULL,
    [Porcentaje_Margen_Base] DECIMAL(12,4) NULL,
    [Tasa_ITBIS] DECIMAL(12,4) NULL,
    [Categoria_Fiscal_DGII] NVARCHAR(68) NULL,
    [Stock_Minimo] BIGINT NULL,
    [Stock_Maximo] BIGINT NULL,
    [Tipo_Abastecimiento] NVARCHAR(57) NULL,
    [Proveedor_Planta] NVARCHAR(67) NULL,
    CONSTRAINT [PK_Dim_Productos] PRIMARY KEY CLUSTERED ([Codigo_Producto])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Supervisores]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Supervisores] (
    [Codigo_Supervisor] NVARCHAR(24) NOT NULL,
    [Supervisor] NVARCHAR(59) NULL,
    [Foto_URL] NVARCHAR(88) NULL,
    [Email_Corporativo] NVARCHAR(82) NULL,
    [Telefono] NVARCHAR(52) NULL,
    [Zona_Supervision] NVARCHAR(81) NULL,
    [Macro_Region] NVARCHAR(58) NULL,
    [Salario_Base_RD] BIGINT NULL,
    [Fecha_Ingreso] DATE NULL,
    CONSTRAINT [PK_Dim_Supervisores] PRIMARY KEY CLUSTERED ([Codigo_Supervisor])
);
GO

IF OBJECT_ID(N'dbo.[Dim_Vendedores]', N'U') IS NULL
CREATE TABLE dbo.[Dim_Vendedores] (
    [Codigo_Vendedor] NVARCHAR(24) NOT NULL,
    [Vendedor] NVARCHAR(59) NULL,
    [Foto_URL] NVARCHAR(88) NULL,
    [Email_Corporativo] NVARCHAR(84) NULL,
    [Telefono] NVARCHAR(52) NULL,
    [Codigo_Supervisor] NVARCHAR(24) NULL,
    [Codigo_Ruta] NVARCHAR(24) NULL,
    [Micro_Zona_Exclusiva] NVARCHAR(108) NULL,
    [Codigo_Provincia_Base] NVARCHAR(24) NULL,
    [Macro_Region] NVARCHAR(58) NULL,
    [Tipo_Fuerza] NVARCHAR(59) NULL,
    [Nivel_Comercial] NVARCHAR(63) NULL,
    [Codigo_Vehiculo] NVARCHAR(24) NULL,
    [Salario_Base_RD] BIGINT NULL,
    [Comision_Pct] DECIMAL(12,4) NULL,
    [Fecha_Ingreso] DATE NULL,
    CONSTRAINT [PK_Dim_Vendedores] PRIMARY KEY CLUSTERED ([Codigo_Vendedor])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Entregas_Logistica]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Entregas_Logistica] (
    [ID_Entrega] NVARCHAR(24) NOT NULL,
    [ID_Venta] NVARCHAR(24) NULL,
    [Fecha_Despacho] DATE NULL,
    [Fecha_Entrega_Prometida] DATE NULL,
    [Fecha_Entrega_Real] DATE NULL,
    [Codigo_Chofer] NVARCHAR(24) NULL,
    [Codigo_Vehiculo] NVARCHAR(24) NULL,
    [Codigo_Cliente] NVARCHAR(24) NULL,
    [Codigo_Provincia] NVARCHAR(24) NULL,
    [Distancia_CEDIS_Km] DECIMAL(18,2) NULL,
    [Peso_Despachado_Kg] DECIMAL(18,2) NULL,
    [Tiempo_Transito_Horas] DECIMAL(18,2) NULL,
    [Lat_Entrega] DECIMAL(12,6) NULL,
    [Lon_Entrega] DECIMAL(12,6) NULL,
    [Desviacion_GPS_Metros] DECIMAL(18,2) NULL,
    [Desviacion_GPS_Km] DECIMAL(18,2) NULL,
    [Verificacion_GPS_Entrega] NVARCHAR(73) NULL,
    [Estatus_Entrega] NVARCHAR(58) NULL,
    [Entregado_A_Tiempo] NVARCHAR(49) NULL,
    [Entregado_Completo] NVARCHAR(49) NULL,
    [OTIF] NVARCHAR(49) NULL,
    [Costo_Combustible_RD] DECIMAL(18,2) NULL,
    [Costo_Flete_Total_RD] DECIMAL(18,2) NULL,
    CONSTRAINT [PK_Fact_Entregas_Logistica] PRIMARY KEY CLUSTERED ([ID_Entrega])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Gestion_Almacen]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Gestion_Almacen] (
    [ID_Movimiento] NVARCHAR(24) NOT NULL,
    [Fecha_Movimiento] DATE NULL,
    [Tipo_Movimiento] NVARCHAR(60) NULL,
    [Referencia_Doc] NVARCHAR(56) NULL,
    [Codigo_Producto] NVARCHAR(24) NULL,
    [Lote] NVARCHAR(50) NULL,
    [Fecha_Entrada] DATE NULL,
    [Fecha_Salida] DATE NULL,
    [Fecha_Vencimiento] DATE NULL,
    [Dias_En_Almacen] BIGINT NULL,
    [Dias_Para_Vencer] BIGINT NULL,
    [Estatus_Producto] NVARCHAR(51) NULL,
    [Cantidad_Entrada] BIGINT NULL,
    [Cantidad_Salida] BIGINT NULL,
    [Saldo_Stock_Lote] BIGINT NULL,
    [Inventario_Total_SKU] BIGINT NULL,
    [Status_Stock_SKU] NVARCHAR(63) NULL,
    [Costo_Unitario] DECIMAL(18,2) NULL,
    [Costo_Movimiento] DECIMAL(18,2) NULL,
    [Costo_Inventario_SKU] DECIMAL(18,2) NULL,
    [Observacion] NVARCHAR(62) NULL,
    CONSTRAINT [PK_Fact_Gestion_Almacen] PRIMARY KEY CLUSTERED ([ID_Movimiento])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Gestion_Cobros]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Gestion_Cobros] (
    [ID_Cobro] NVARCHAR(24) NOT NULL,
    [ID_Venta] NVARCHAR(24) NULL,
    [eNCF] NVARCHAR(25) NULL,
    [Fecha_Emision] DATE NULL,
    [Fecha_Vencimiento_Pago] DATE NULL,
    [Fecha_Ultimo_Pago] DATE NULL,
    [Codigo_Cliente] NVARCHAR(24) NULL,
    [Codigo_Vendedor] NVARCHAR(24) NULL,
    [Codigo_Provincia] NVARCHAR(24) NULL,
    [Tipo_Pago] NVARCHAR(55) NULL,
    [Plazo_Credito_Dias] BIGINT NULL,
    [Dias_Mora] BIGINT NULL,
    [Rango_Antiguedad_Saldo] NVARCHAR(73) NULL,
    [Estatus_Entrega] NVARCHAR(58) NULL,
    [Status_Pagos] NVARCHAR(62) NULL,
    [Subtotal_Bruto_Factura] DECIMAL(18,2) NULL,
    [Descuento_Factura] DECIMAL(18,2) NULL,
    [ITBIS_Bruto_Factura] DECIMAL(18,2) NULL,
    [Total_Bruto_Factura] DECIMAL(18,2) NULL,
    [Ajuste_Ingresos_Factura] DECIMAL(18,2) NULL,
    [Total_Neto_Facturado] DECIMAL(18,2) NULL,
    [Monto_Cobrado] DECIMAL(18,2) NULL,
    [Saldo_Pendiente] DECIMAL(18,2) NULL,
    [Porcentaje_Recuperado] DECIMAL(12,4) NULL,
    CONSTRAINT [PK_Fact_Gestion_Cobros] PRIMARY KEY CLUSTERED ([ID_Cobro])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Marketing_Inversion]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Marketing_Inversion] (
    [ID_Inversion_Mkt] NVARCHAR(24) NOT NULL,
    [Fecha_Mes] DATE NULL,
    [Codigo_Campana] NVARCHAR(24) NULL,
    [Macro_Region] NVARCHAR(58) NULL,
    [Presupuesto_Asignado_RD] DECIMAL(18,2) NULL,
    [Inversion_Real_RD] DECIMAL(18,2) NULL,
    [Impresiones_Alcance] BIGINT NULL,
    [Clientes_Impactados] BIGINT NULL,
    [Leads_Generados] BIGINT NULL,
    CONSTRAINT [PK_Fact_Marketing_Inversion] PRIMARY KEY CLUSTERED ([ID_Inversion_Mkt])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Metas_Comerciales]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Metas_Comerciales] (
    [ID_Meta] NVARCHAR(24) NOT NULL,
    [Fecha_Mes] DATE NULL,
    [Codigo_Vendedor] NVARCHAR(24) NULL,
    [Codigo_Supervisor] NVARCHAR(24) NULL,
    [Meta_Venta_Neta] DECIMAL(18,2) NULL,
    [Meta_Margen_Neto] DECIMAL(18,2) NULL,
    [Meta_Unidades] BIGINT NULL,
    CONSTRAINT [PK_Fact_Metas_Comerciales] PRIMARY KEY CLUSTERED ([ID_Meta])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Nomina_RRHH]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Nomina_RRHH] (
    [ID_Nomina] NVARCHAR(24) NOT NULL,
    [Fecha_Mes] DATE NULL,
    [Codigo_Empleado] NVARCHAR(24) NULL,
    [Codigo_Rol_Ref] NVARCHAR(24) NULL,
    [Departamento] NVARCHAR(65) NULL,
    [Salario_Base_RD] DECIMAL(18,2) NULL,
    [Horas_Extras_35] DECIMAL(18,2) NULL,
    [Horas_Extras_100] DECIMAL(18,2) NULL,
    [Monto_Horas_Extras_RD] DECIMAL(18,2) NULL,
    [Comisiones_RD] DECIMAL(18,2) NULL,
    [Incentivos_Bonos_RD] DECIMAL(18,2) NULL,
    [Viaticos_Combustible_RD] DECIMAL(18,2) NULL,
    [Total_Devengado_RD] DECIMAL(18,2) NULL,
    [Deduccion_AFP_RD] DECIMAL(18,2) NULL,
    [Deduccion_SFS_RD] DECIMAL(18,2) NULL,
    [Retencion_ISR_RD] DECIMAL(18,2) NULL,
    [Salario_Neto_RD] DECIMAL(18,2) NULL,
    [Costo_Patronal_TSS_RD] DECIMAL(18,2) NULL,
    [Costo_Total_Empresa_RD] DECIMAL(18,2) NULL,
    CONSTRAINT [PK_Fact_Nomina_RRHH] PRIMARY KEY CLUSTERED ([ID_Nomina])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Pedidos]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Pedidos] (
    [ID_Pedido_Linea] NVARCHAR(24) NOT NULL,
    [ID_Pedido] NVARCHAR(24) NULL,
    [ID_Visita] NVARCHAR(24) NULL,
    [Fecha_Pedido] DATE NULL,
    [Codigo_Cliente] NVARCHAR(24) NULL,
    [Codigo_Vendedor] NVARCHAR(24) NULL,
    [Codigo_Supervisor] NVARCHAR(24) NULL,
    [Codigo_Provincia] NVARCHAR(24) NULL,
    [Codigo_Producto] NVARCHAR(24) NULL,
    [Codigo_Campana] NVARCHAR(24) NULL,
    [Cantidad_Pedida] BIGINT NULL,
    [Cantidad_Facturada] BIGINT NULL,
    [Variacion_Cantidad] BIGINT NULL,
    [Ratio_Cumplimiento_Pedido] DECIMAL(12,4) NULL,
    [Monto_Pedido_Bruto] DECIMAL(18,2) NULL,
    [Monto_Facturado_Bruto] DECIMAL(18,2) NULL,
    [Estado_Pedido] NVARCHAR(67) NULL,
    [Motivo_Variacion] NVARCHAR(91) NULL,
    CONSTRAINT [PK_Fact_Pedidos] PRIMARY KEY CLUSTERED ([ID_Pedido_Linea])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Produccion]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Produccion] (
    [ID_Orden_Prod] NVARCHAR(24) NOT NULL,
    [Fecha_Orden] DATE NULL,
    [Fecha_Mes] DATE NULL,
    [Codigo_Producto] NVARCHAR(24) NULL,
    [Tipo_Abastecimiento] NVARCHAR(57) NULL,
    [Planta_Proveedor] NVARCHAR(67) NULL,
    [Cantidad_Planificada] BIGINT NULL,
    [Cantidad_Producida] BIGINT NULL,
    [Merma_Planta_Unidades] BIGINT NULL,
    [Cumplimiento_Plan_Pct] DECIMAL(12,4) NULL,
    [Horas_Parada_Maquina] DECIMAL(18,2) NULL,
    [Costo_Produccion_RD] DECIMAL(18,2) NULL,
    [Motivo_Incumplimiento] NVARCHAR(72) NULL,
    CONSTRAINT [PK_Fact_Produccion] PRIMARY KEY CLUSTERED ([ID_Orden_Prod])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Ventas]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Ventas] (
    [ID_Linea] NVARCHAR(24) NOT NULL,
    [ID_Venta] NVARCHAR(24) NULL,
    [ID_Pedido] NVARCHAR(24) NULL,
    [ID_Pedido_Linea] NVARCHAR(24) NULL,
    [eNCF] NVARCHAR(25) NULL,
    [Tipo_eCF] NVARCHAR(43) NULL,
    [Fecha_Vencimiento_eNCF] DATE NULL,
    [Estado_DGII] NVARCHAR(60) NULL,
    [eNCF_Nota_Credito] NVARCHAR(25) NULL,
    [Fecha] DATE NULL,
    [Codigo_Vendedor] NVARCHAR(24) NULL,
    [Codigo_Supervisor] NVARCHAR(24) NULL,
    [Codigo_Cliente] NVARCHAR(24) NULL,
    [Codigo_Provincia] NVARCHAR(24) NULL,
    [Codigo_Producto] NVARCHAR(24) NULL,
    [Codigo_Campana] NVARCHAR(24) NULL,
    [Tipo_Pago] NVARCHAR(55) NULL,
    [Lote] NVARCHAR(50) NULL,
    [Cantidad] BIGINT NULL,
    [Precio_Compra] DECIMAL(18,2) NULL,
    [Precio_Lista] DECIMAL(18,2) NULL,
    [Porcentaje_Descuento] DECIMAL(12,4) NULL,
    [Descuento_Monto] DECIMAL(18,2) NULL,
    [Precio_Venta] DECIMAL(18,2) NULL,
    [Tasa_ITBIS] DECIMAL(12,4) NULL,
    [Costos] DECIMAL(18,2) NULL,
    [Subtotal] DECIMAL(18,2) NULL,
    [ITBIS] DECIMAL(18,2) NULL,
    [Total] DECIMAL(18,2) NULL,
    [Margen] DECIMAL(18,2) NULL,
    [Porcentaje_Margen] DECIMAL(12,4) NULL,
    [Tipo_Ajuste] NVARCHAR(77) NULL,
    [Ajuste_Ingresos_Totales] DECIMAL(18,2) NULL,
    [Subtotal_Neto] DECIMAL(18,2) NULL,
    [ITBIS_Neto] DECIMAL(18,2) NULL,
    [Total_Neto] DECIMAL(18,2) NULL,
    [Costo_Neto] DECIMAL(18,2) NULL,
    [Margen_Neto] DECIMAL(18,2) NULL,
    [Porcentaje_Margen_Neto] DECIMAL(12,4) NULL,
    [Estatus_Entrega] NVARCHAR(58) NULL,
    [Status_Pagos] NVARCHAR(62) NULL,
    CONSTRAINT [PK_Fact_Ventas] PRIMARY KEY CLUSTERED ([ID_Linea])
);
GO

IF OBJECT_ID(N'dbo.[Fact_Visitas_Preventa]', N'U') IS NULL
CREATE TABLE dbo.[Fact_Visitas_Preventa] (
    [ID_Visita] NVARCHAR(24) NOT NULL,
    [Fecha_Visita] DATE NULL,
    [Codigo_Vendedor] NVARCHAR(24) NULL,
    [Codigo_Supervisor] NVARCHAR(24) NULL,
    [Codigo_Cliente] NVARCHAR(24) NULL,
    [Codigo_Provincia] NVARCHAR(24) NULL,
    [Planificada_En_Rutero] NVARCHAR(42) NULL,
    [Lat_Visita] DECIMAL(12,6) NULL,
    [Lon_Visita] DECIMAL(12,6) NULL,
    [Distancia_GPS_Metros] DECIMAL(18,2) NULL,
    [Distancia_GPS_Km] DECIMAL(18,2) NULL,
    [Canal_Gestion] NVARCHAR(68) NULL,
    [Duracion_Minutos] BIGINT NULL,
    [Genero_Pedido] NVARCHAR(42) NULL,
    [Motivo_No_Pedido] NVARCHAR(79) NULL,
    CONSTRAINT [PK_Fact_Visitas_Preventa] PRIMARY KEY CLUSTERED ([ID_Visita])
);
GO

IF OBJECT_ID(N'dbo.[Agg_Resumen_Inventario]', N'U') IS NULL
CREATE TABLE dbo.[Agg_Resumen_Inventario] (
    [Codigo_Producto] NVARCHAR(24) NOT NULL,
    [Producto] NVARCHAR(81) NULL,
    [Categoria] NVARCHAR(62) NULL,
    [Clasificacion_Perecedero] NVARCHAR(64) NULL,
    [Vida_Util_Dias] BIGINT NULL,
    [Rotacion_ABC] NVARCHAR(50) NULL,
    [Stock_Minimo] BIGINT NULL,
    [Stock_Maximo] BIGINT NULL,
    [Total_Entradas] BIGINT NULL,
    [Cantidad_Movimientos] BIGINT NULL,
    [Total_Salidas_Venta] BIGINT NULL,
    [Total_Devoluciones] DECIMAL(18,2) NULL,
    [Total_Merma_Vencimiento] DECIMAL(18,2) NULL,
    [Costo_Merma_Vencimiento] DECIMAL(18,2) NULL,
    [Inventario_Final] BIGINT NULL,
    [Costo_Unitario_Cierre] DECIMAL(18,2) NULL,
    [Precio_Venta_Cierre] DECIMAL(18,2) NULL,
    [Costo_Inventario_Final] DECIMAL(18,2) NULL,
    [Valor_Inventario_Venta] DECIMAL(18,2) NULL,
    [Indice_Rotacion_Anual] DECIMAL(18,2) NULL,
    [Dias_Inventario_DOH] DECIMAL(18,2) NULL,
    [Tasa_Merma_Pct] DECIMAL(12,4) NULL,
    [Status_Stock_Cierre] NVARCHAR(63) NULL,
    CONSTRAINT [PK_Agg_Resumen_Inventario] PRIMARY KEY CLUSTERED ([Codigo_Producto])
);
GO

-- ============================================================================
-- FOREIGN KEYS OFICIALES (49 RELACIONES VERIFICADAS)
-- ============================================================================
IF NOT EXISTS (SELECT 1 FROM sys.key_constraints WHERE name = N'UQ_Fact_Gestion_Cobros_ID_Venta')
    ALTER TABLE dbo.[Fact_Gestion_Cobros] ADD CONSTRAINT [UQ_Fact_Gestion_Cobros_ID_Venta] UNIQUE ([ID_Venta]);
GO

IF OBJECT_ID(N'dbo.[FK_AggInventario_Producto]', N'F') IS NULL
    ALTER TABLE dbo.[Agg_Resumen_Inventario] WITH CHECK ADD CONSTRAINT [FK_AggInventario_Producto] FOREIGN KEY ([Codigo_Producto]) REFERENCES dbo.[Dim_Productos] ([Codigo_Producto]);
IF OBJECT_ID(N'dbo.[FK_Dim_Choferes_Vehiculo]', N'F') IS NULL
    ALTER TABLE dbo.[Dim_Choferes] WITH CHECK ADD CONSTRAINT [FK_Dim_Choferes_Vehiculo] FOREIGN KEY ([Codigo_Vehiculo]) REFERENCES dbo.[Dim_Flota_Vehiculos] ([Codigo_Vehiculo]);
IF OBJECT_ID(N'dbo.[FK_Dim_Clientes_Provincia]', N'F') IS NULL
    ALTER TABLE dbo.[Dim_Clientes] WITH CHECK ADD CONSTRAINT [FK_Dim_Clientes_Provincia] FOREIGN KEY ([Codigo_Provincia]) REFERENCES dbo.[Dim_Geografia_RD] ([Codigo_Provincia]);
IF OBJECT_ID(N'dbo.[FK_Dim_Clientes_Vendedor]', N'F') IS NULL
    ALTER TABLE dbo.[Dim_Clientes] WITH CHECK ADD CONSTRAINT [FK_Dim_Clientes_Vendedor] FOREIGN KEY ([Codigo_Vendedor]) REFERENCES dbo.[Dim_Vendedores] ([Codigo_Vendedor]);
IF OBJECT_ID(N'dbo.[FK_Dim_Vendedores_Provincia]', N'F') IS NULL
    ALTER TABLE dbo.[Dim_Vendedores] WITH CHECK ADD CONSTRAINT [FK_Dim_Vendedores_Provincia] FOREIGN KEY ([Codigo_Provincia_Base]) REFERENCES dbo.[Dim_Geografia_RD] ([Codigo_Provincia]);
IF OBJECT_ID(N'dbo.[FK_Dim_Vendedores_Supervisor]', N'F') IS NULL
    ALTER TABLE dbo.[Dim_Vendedores] WITH CHECK ADD CONSTRAINT [FK_Dim_Vendedores_Supervisor] FOREIGN KEY ([Codigo_Supervisor]) REFERENCES dbo.[Dim_Supervisores] ([Codigo_Supervisor]);
IF OBJECT_ID(N'dbo.[FK_Dim_Vendedores_Vehiculo]', N'F') IS NULL
    ALTER TABLE dbo.[Dim_Vendedores] WITH CHECK ADD CONSTRAINT [FK_Dim_Vendedores_Vehiculo] FOREIGN KEY ([Codigo_Vehiculo]) REFERENCES dbo.[Dim_Flota_Vehiculos] ([Codigo_Vehiculo]);
IF OBJECT_ID(N'dbo.[FK_Entregas_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Entregas_Logistica] WITH CHECK ADD CONSTRAINT [FK_Entregas_Calendario] FOREIGN KEY ([Fecha_Despacho]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Entregas_Chofer]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Entregas_Logistica] WITH CHECK ADD CONSTRAINT [FK_Entregas_Chofer] FOREIGN KEY ([Codigo_Chofer]) REFERENCES dbo.[Dim_Choferes] ([Codigo_Chofer]);
IF OBJECT_ID(N'dbo.[FK_Entregas_Cliente]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Entregas_Logistica] WITH CHECK ADD CONSTRAINT [FK_Entregas_Cliente] FOREIGN KEY ([Codigo_Cliente]) REFERENCES dbo.[Dim_Clientes] ([Codigo_Cliente]);
IF OBJECT_ID(N'dbo.[FK_Entregas_FacturaCobro]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Entregas_Logistica] WITH CHECK ADD CONSTRAINT [FK_Entregas_FacturaCobro] FOREIGN KEY ([ID_Venta]) REFERENCES dbo.[Fact_Gestion_Cobros] ([ID_Venta]);
IF OBJECT_ID(N'dbo.[FK_Entregas_Provincia]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Entregas_Logistica] WITH CHECK ADD CONSTRAINT [FK_Entregas_Provincia] FOREIGN KEY ([Codigo_Provincia]) REFERENCES dbo.[Dim_Geografia_RD] ([Codigo_Provincia]);
IF OBJECT_ID(N'dbo.[FK_Entregas_Vehiculo]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Entregas_Logistica] WITH CHECK ADD CONSTRAINT [FK_Entregas_Vehiculo] FOREIGN KEY ([Codigo_Vehiculo]) REFERENCES dbo.[Dim_Flota_Vehiculos] ([Codigo_Vehiculo]);
IF OBJECT_ID(N'dbo.[FK_Almacen_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Gestion_Almacen] WITH CHECK ADD CONSTRAINT [FK_Almacen_Calendario] FOREIGN KEY ([Fecha_Movimiento]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Almacen_Producto]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Gestion_Almacen] WITH CHECK ADD CONSTRAINT [FK_Almacen_Producto] FOREIGN KEY ([Codigo_Producto]) REFERENCES dbo.[Dim_Productos] ([Codigo_Producto]);
IF OBJECT_ID(N'dbo.[FK_Cobros_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Gestion_Cobros] WITH CHECK ADD CONSTRAINT [FK_Cobros_Calendario] FOREIGN KEY ([Fecha_Emision]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Cobros_Cliente]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Gestion_Cobros] WITH CHECK ADD CONSTRAINT [FK_Cobros_Cliente] FOREIGN KEY ([Codigo_Cliente]) REFERENCES dbo.[Dim_Clientes] ([Codigo_Cliente]);
IF OBJECT_ID(N'dbo.[FK_Cobros_Provincia]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Gestion_Cobros] WITH CHECK ADD CONSTRAINT [FK_Cobros_Provincia] FOREIGN KEY ([Codigo_Provincia]) REFERENCES dbo.[Dim_Geografia_RD] ([Codigo_Provincia]);
IF OBJECT_ID(N'dbo.[FK_Cobros_Vendedor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Gestion_Cobros] WITH CHECK ADD CONSTRAINT [FK_Cobros_Vendedor] FOREIGN KEY ([Codigo_Vendedor]) REFERENCES dbo.[Dim_Vendedores] ([Codigo_Vendedor]);
IF OBJECT_ID(N'dbo.[FK_Marketing_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Marketing_Inversion] WITH CHECK ADD CONSTRAINT [FK_Marketing_Calendario] FOREIGN KEY ([Fecha_Mes]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Marketing_Campana]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Marketing_Inversion] WITH CHECK ADD CONSTRAINT [FK_Marketing_Campana] FOREIGN KEY ([Codigo_Campana]) REFERENCES dbo.[Dim_Campanas_Marketing] ([Codigo_Campana]);
IF OBJECT_ID(N'dbo.[FK_Metas_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Metas_Comerciales] WITH CHECK ADD CONSTRAINT [FK_Metas_Calendario] FOREIGN KEY ([Fecha_Mes]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Metas_Supervisor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Metas_Comerciales] WITH CHECK ADD CONSTRAINT [FK_Metas_Supervisor] FOREIGN KEY ([Codigo_Supervisor]) REFERENCES dbo.[Dim_Supervisores] ([Codigo_Supervisor]);
IF OBJECT_ID(N'dbo.[FK_Metas_Vendedor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Metas_Comerciales] WITH CHECK ADD CONSTRAINT [FK_Metas_Vendedor] FOREIGN KEY ([Codigo_Vendedor]) REFERENCES dbo.[Dim_Vendedores] ([Codigo_Vendedor]);
IF OBJECT_ID(N'dbo.[FK_Nomina_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Nomina_RRHH] WITH CHECK ADD CONSTRAINT [FK_Nomina_Calendario] FOREIGN KEY ([Fecha_Mes]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Nomina_Empleado]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Nomina_RRHH] WITH CHECK ADD CONSTRAINT [FK_Nomina_Empleado] FOREIGN KEY ([Codigo_Empleado]) REFERENCES dbo.[Dim_Empleados_RRHH] ([Codigo_Empleado]);
IF OBJECT_ID(N'dbo.[FK_Pedidos_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Pedidos] WITH CHECK ADD CONSTRAINT [FK_Pedidos_Calendario] FOREIGN KEY ([Fecha_Pedido]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Pedidos_Campana]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Pedidos] WITH CHECK ADD CONSTRAINT [FK_Pedidos_Campana] FOREIGN KEY ([Codigo_Campana]) REFERENCES dbo.[Dim_Campanas_Marketing] ([Codigo_Campana]);
IF OBJECT_ID(N'dbo.[FK_Pedidos_Cliente]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Pedidos] WITH CHECK ADD CONSTRAINT [FK_Pedidos_Cliente] FOREIGN KEY ([Codigo_Cliente]) REFERENCES dbo.[Dim_Clientes] ([Codigo_Cliente]);
IF OBJECT_ID(N'dbo.[FK_Pedidos_Producto]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Pedidos] WITH CHECK ADD CONSTRAINT [FK_Pedidos_Producto] FOREIGN KEY ([Codigo_Producto]) REFERENCES dbo.[Dim_Productos] ([Codigo_Producto]);
IF OBJECT_ID(N'dbo.[FK_Pedidos_Provincia]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Pedidos] WITH CHECK ADD CONSTRAINT [FK_Pedidos_Provincia] FOREIGN KEY ([Codigo_Provincia]) REFERENCES dbo.[Dim_Geografia_RD] ([Codigo_Provincia]);
IF OBJECT_ID(N'dbo.[FK_Pedidos_Supervisor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Pedidos] WITH CHECK ADD CONSTRAINT [FK_Pedidos_Supervisor] FOREIGN KEY ([Codigo_Supervisor]) REFERENCES dbo.[Dim_Supervisores] ([Codigo_Supervisor]);
IF OBJECT_ID(N'dbo.[FK_Pedidos_Vendedor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Pedidos] WITH CHECK ADD CONSTRAINT [FK_Pedidos_Vendedor] FOREIGN KEY ([Codigo_Vendedor]) REFERENCES dbo.[Dim_Vendedores] ([Codigo_Vendedor]);
IF OBJECT_ID(N'dbo.[FK_Pedidos_Visita]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Pedidos] WITH CHECK ADD CONSTRAINT [FK_Pedidos_Visita] FOREIGN KEY ([ID_Visita]) REFERENCES dbo.[Fact_Visitas_Preventa] ([ID_Visita]);
IF OBJECT_ID(N'dbo.[FK_Produccion_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Produccion] WITH CHECK ADD CONSTRAINT [FK_Produccion_Calendario] FOREIGN KEY ([Fecha_Orden]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Produccion_Producto]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Produccion] WITH CHECK ADD CONSTRAINT [FK_Produccion_Producto] FOREIGN KEY ([Codigo_Producto]) REFERENCES dbo.[Dim_Productos] ([Codigo_Producto]);
IF OBJECT_ID(N'dbo.[FK_Ventas_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Ventas] WITH CHECK ADD CONSTRAINT [FK_Ventas_Calendario] FOREIGN KEY ([Fecha]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Ventas_Campana]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Ventas] WITH CHECK ADD CONSTRAINT [FK_Ventas_Campana] FOREIGN KEY ([Codigo_Campana]) REFERENCES dbo.[Dim_Campanas_Marketing] ([Codigo_Campana]);
IF OBJECT_ID(N'dbo.[FK_Ventas_Cliente]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Ventas] WITH CHECK ADD CONSTRAINT [FK_Ventas_Cliente] FOREIGN KEY ([Codigo_Cliente]) REFERENCES dbo.[Dim_Clientes] ([Codigo_Cliente]);
IF OBJECT_ID(N'dbo.[FK_Ventas_PedidoLinea]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Ventas] WITH CHECK ADD CONSTRAINT [FK_Ventas_PedidoLinea] FOREIGN KEY ([ID_Pedido_Linea]) REFERENCES dbo.[Fact_Pedidos] ([ID_Pedido_Linea]);
IF OBJECT_ID(N'dbo.[FK_Ventas_Producto]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Ventas] WITH CHECK ADD CONSTRAINT [FK_Ventas_Producto] FOREIGN KEY ([Codigo_Producto]) REFERENCES dbo.[Dim_Productos] ([Codigo_Producto]);
IF OBJECT_ID(N'dbo.[FK_Ventas_Provincia]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Ventas] WITH CHECK ADD CONSTRAINT [FK_Ventas_Provincia] FOREIGN KEY ([Codigo_Provincia]) REFERENCES dbo.[Dim_Geografia_RD] ([Codigo_Provincia]);
IF OBJECT_ID(N'dbo.[FK_Ventas_Supervisor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Ventas] WITH CHECK ADD CONSTRAINT [FK_Ventas_Supervisor] FOREIGN KEY ([Codigo_Supervisor]) REFERENCES dbo.[Dim_Supervisores] ([Codigo_Supervisor]);
IF OBJECT_ID(N'dbo.[FK_Ventas_Vendedor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Ventas] WITH CHECK ADD CONSTRAINT [FK_Ventas_Vendedor] FOREIGN KEY ([Codigo_Vendedor]) REFERENCES dbo.[Dim_Vendedores] ([Codigo_Vendedor]);
IF OBJECT_ID(N'dbo.[FK_Visitas_Calendario]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Visitas_Preventa] WITH CHECK ADD CONSTRAINT [FK_Visitas_Calendario] FOREIGN KEY ([Fecha_Visita]) REFERENCES dbo.[Dim_Calendario] ([Fecha]);
IF OBJECT_ID(N'dbo.[FK_Visitas_Cliente]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Visitas_Preventa] WITH CHECK ADD CONSTRAINT [FK_Visitas_Cliente] FOREIGN KEY ([Codigo_Cliente]) REFERENCES dbo.[Dim_Clientes] ([Codigo_Cliente]);
IF OBJECT_ID(N'dbo.[FK_Visitas_Provincia]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Visitas_Preventa] WITH CHECK ADD CONSTRAINT [FK_Visitas_Provincia] FOREIGN KEY ([Codigo_Provincia]) REFERENCES dbo.[Dim_Geografia_RD] ([Codigo_Provincia]);
IF OBJECT_ID(N'dbo.[FK_Visitas_Supervisor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Visitas_Preventa] WITH CHECK ADD CONSTRAINT [FK_Visitas_Supervisor] FOREIGN KEY ([Codigo_Supervisor]) REFERENCES dbo.[Dim_Supervisores] ([Codigo_Supervisor]);
IF OBJECT_ID(N'dbo.[FK_Visitas_Vendedor]', N'F') IS NULL
    ALTER TABLE dbo.[Fact_Visitas_Preventa] WITH CHECK ADD CONSTRAINT [FK_Visitas_Vendedor] FOREIGN KEY ([Codigo_Vendedor]) REFERENCES dbo.[Dim_Vendedores] ([Codigo_Vendedor]);
GO
