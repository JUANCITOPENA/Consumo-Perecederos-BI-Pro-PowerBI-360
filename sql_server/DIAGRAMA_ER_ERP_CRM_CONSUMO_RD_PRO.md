# Diagrama Entidad-Relación (ERD) — `ERP_CRM_CONSUMO_RD_PRO`

> **Servidor SQL Server:** `(localdb)\MSSQLLocalDB`
> **Base de Datos:** `ERP_CRM_CONSUMO_RD_PRO`
> **Estructura Verificada:** **21 Tablas** (`10 Dimensiones` + `10 Hechos` + `1 Agg`) · **49 Foreign Keys activas (`WITH CHECK`)** · **6 Vistas Analíticas** · **95,139 Filas**

---

## 1. Cómo abrir el Diagrama Nativo en SSMS (3 pasos)

1. Abre **SQL Server Management Studio (SSMS)** y conéctate a `(localdb)\MSSQLLocalDB` (Autenticación de Windows).
2. Expande **Databases → `ERP_CRM_CONSUMO_RD_PRO` → Database Diagrams**.
3. Clic derecho en **Database Diagrams → New Database Diagram**, selecciona las **21 tablas** y haz clic en **Add**.
   - Gracias a las **49 Foreign Keys reales ya creadas** por `01_Relaciones_FK_y_Diagrama_SSMS.sql`, SSMS trazará automáticamente todas las relaciones `1:*` con llaves primarias y conectores.
   - *(Si prefieres un diagrama más limpio por módulo, puedes crear 3 diagramas separados en SSMS: **1. Comercial & CRM**, **2. Supply Chain & Logística**, **3. Finanzas, RRHH & Marketing**).*

---

## 2. Diagrama Entidad-Relación Completo (Constelación Kimball — 21 Tablas / 49 FKs)

```mermaid
erDiagram
    Dim_Calendario {
        DATE Fecha PK
        INT Anio
        NVARCHAR Anio_Mes
        NVARCHAR Es_Quincena
        NVARCHAR Temporada
    }
    Dim_Geografia_RD {
        NVARCHAR Codigo_Provincia PK
        NVARCHAR Provincia
        NVARCHAR Macro_Region
        DECIMAL Latitud_Centro
        DECIMAL Longitud_Centro
        DECIMAL Distancia_CEDIS_Km
    }
    Dim_Supervisores {
        NVARCHAR Codigo_Supervisor PK
        NVARCHAR Supervisor
        NVARCHAR Foto_URL
        NVARCHAR Zona_Supervision
    }
    Dim_Flota_Vehiculos {
        NVARCHAR Codigo_Vehiculo PK
        NVARCHAR Placa_RD
        NVARCHAR Marca
        NVARCHAR Modelo
        NVARCHAR Tipo_Vehiculo
        NVARCHAR Refrigerado
    }
    Dim_Vendedores {
        NVARCHAR Codigo_Vendedor PK
        NVARCHAR Vendedor
        NVARCHAR Foto_URL
        NVARCHAR Codigo_Supervisor FK
        NVARCHAR Codigo_Provincia_Base FK
        NVARCHAR Codigo_Vehiculo FK
        NVARCHAR Codigo_Ruta
    }
    Dim_Choferes {
        NVARCHAR Codigo_Chofer PK
        NVARCHAR Chofer
        NVARCHAR Foto_URL
        NVARCHAR Codigo_Vehiculo FK
        NVARCHAR Tipo_Ruta_Logistica
    }
    Dim_Clientes {
        NVARCHAR Codigo_Cliente PK
        NVARCHAR Cliente
        NVARCHAR Tipo_Negocio
        NVARCHAR RNC_Cedula
        NVARCHAR Tipo_Comprobante_Default
        DECIMAL Latitud
        DECIMAL Longitud
        NVARCHAR Codigo_Provincia FK
        NVARCHAR Codigo_Vendedor FK
    }
    Dim_Productos {
        NVARCHAR Codigo_Producto PK
        NVARCHAR Producto
        NVARCHAR Categoria
        NVARCHAR Rotacion_ABC
        DECIMAL Tasa_ITBIS
        NVARCHAR Categoria_Fiscal_DGII
    }
    Dim_Empleados_RRHH {
        NVARCHAR Codigo_Empleado PK
        NVARCHAR Codigo_Rol_Ref
        NVARCHAR Nombre_Completo
        NVARCHAR Foto_URL
        NVARCHAR Departamento
        DECIMAL Salario_Base_RD
    }
    Dim_Campanas_Marketing {
        NVARCHAR Codigo_Campana PK
        NVARCHAR Nombre_Campana
        NVARCHAR Canal_Marketing
        DECIMAL Presupuesto_RD
    }

    Fact_Visitas_Preventa {
        NVARCHAR ID_Visita PK
        DATE Fecha_Visita FK
        NVARCHAR Codigo_Vendedor FK
        NVARCHAR Codigo_Supervisor FK
        NVARCHAR Codigo_Cliente FK
        NVARCHAR Codigo_Provincia FK
        DECIMAL Distancia_GPS_Metros
        NVARCHAR Canal_Gestion
        NVARCHAR Genero_Pedido
    }
    Fact_Pedidos {
        NVARCHAR ID_Pedido_Linea PK
        NVARCHAR ID_Visita FK
        DATE Fecha_Pedido FK
        NVARCHAR Codigo_Cliente FK
        NVARCHAR Codigo_Vendedor FK
        NVARCHAR Codigo_Producto FK
        NVARCHAR Codigo_Campana FK
        BIGINT Cantidad_Pedida
        BIGINT Cantidad_Facturada
        DECIMAL Ratio_Cumplimiento_Pedido
    }
    Fact_Ventas {
        NVARCHAR ID_Linea PK
        NVARCHAR ID_Venta
        NVARCHAR ID_Pedido_Linea FK
        NVARCHAR eNCF
        DATE Fecha FK
        NVARCHAR Codigo_Cliente FK
        NVARCHAR Codigo_Vendedor FK
        NVARCHAR Codigo_Producto FK
        NVARCHAR Codigo_Campana FK
        DECIMAL Subtotal_Neto
        DECIMAL ITBIS_Neto
        DECIMAL Total_Neto
        DECIMAL Margen_Neto
    }
    Fact_Entregas_Logistica {
        NVARCHAR ID_Entrega PK
        NVARCHAR ID_Venta FK
        DATE Fecha_Despacho FK
        NVARCHAR Codigo_Chofer FK
        NVARCHAR Codigo_Vehiculo FK
        NVARCHAR Codigo_Cliente FK
        NVARCHAR Codigo_Provincia FK
        DECIMAL Desviacion_GPS_Metros
        NVARCHAR OTIF
        DECIMAL Costo_Flete_Total_RD
    }
    Fact_Gestion_Cobros {
        NVARCHAR ID_Cobro PK
        NVARCHAR ID_Venta UK
        DATE Fecha_Emision FK
        NVARCHAR Codigo_Cliente FK
        NVARCHAR Codigo_Vendedor FK
        NVARCHAR Codigo_Provincia FK
        DECIMAL Total_Neto_Facturado
        DECIMAL Monto_Cobrado
        DECIMAL Saldo_Pendiente
    }
    Fact_Produccion {
        NVARCHAR ID_Orden_Prod PK
        DATE Fecha_Orden FK
        NVARCHAR Codigo_Producto FK
        BIGINT Cantidad_Planificada
        BIGINT Cantidad_Producida
        DECIMAL Cumplimiento_Plan_Pct
    }
    Fact_Gestion_Almacen {
        NVARCHAR ID_Movimiento PK
        DATE Fecha_Movimiento FK
        NVARCHAR Codigo_Producto FK
        NVARCHAR Tipo_Movimiento
        NVARCHAR Lote
        BIGINT Cantidad_Entrada
        BIGINT Cantidad_Salida
    }
    Fact_Metas_Comerciales {
        NVARCHAR ID_Meta PK
        DATE Fecha_Mes FK
        NVARCHAR Codigo_Vendedor FK
        NVARCHAR Codigo_Supervisor FK
        DECIMAL Meta_Venta_Neta
    }
    Fact_Nomina_RRHH {
        NVARCHAR ID_Nomina PK
        DATE Fecha_Mes FK
        NVARCHAR Codigo_Empleado FK
        DECIMAL Salario_Base_RD
        DECIMAL Monto_Horas_Extras_RD
        DECIMAL Comisiones_RD
        DECIMAL Costo_Total_Empresa_RD
    }
    Fact_Marketing_Inversion {
        NVARCHAR ID_Inversion_Mkt PK
        DATE Fecha_Mes FK
        NVARCHAR Codigo_Campana FK
        DECIMAL Inversion_Real_RD
        BIGINT Leads_Generados
    }
    Agg_Resumen_Inventario {
        NVARCHAR Codigo_Producto PK
        BIGINT Inventario_Final
        DECIMAL Dias_Inventario_DOH
        DECIMAL Tasa_Merma_Pct
        NVARCHAR Status_Stock_Cierre
    }

    %% Jerarquías de Dimensiones
    Dim_Supervisores ||--o{ Dim_Vendedores : "supervisa"
    Dim_Geografia_RD ||--o{ Dim_Vendedores : "zona_base"
    Dim_Flota_Vehiculos ||--o{ Dim_Vendedores : "asigna_vehiculo"
    Dim_Flota_Vehiculos ||--o{ Dim_Choferes : "asigna_camion"
    Dim_Geografia_RD ||--o{ Dim_Clientes : "ubica_provincia"
    Dim_Vendedores ||--o{ Dim_Clientes : "rutero_exclusivo"

    %% Flujo Operativo Preventa -> Pedido -> Venta -> Entrega -> Cobro
    Fact_Visitas_Preventa ||--o{ Fact_Pedidos : "origina_pedido"
    Fact_Pedidos ||--o{ Fact_Ventas : "factura_eCF"
    Fact_Gestion_Cobros ||--o| Fact_Entregas_Logistica : "despacho_factura"

    %% Relaciones Dimensiones -> Hechos
    Dim_Calendario ||--o{ Fact_Visitas_Preventa : "fecha_visita"
    Dim_Calendario ||--o{ Fact_Pedidos : "fecha_pedido"
    Dim_Calendario ||--o{ Fact_Ventas : "fecha_factura"
    Dim_Calendario ||--o{ Fact_Entregas_Logistica : "fecha_despacho"
    Dim_Calendario ||--o{ Fact_Gestion_Cobros : "fecha_emision"
    Dim_Calendario ||--o{ Fact_Produccion : "fecha_orden"
    Dim_Calendario ||--o{ Fact_Gestion_Almacen : "fecha_movimiento"
    Dim_Calendario ||--o{ Fact_Metas_Comerciales : "fecha_mes"
    Dim_Calendario ||--o{ Fact_Nomina_RRHH : "fecha_mes"
    Dim_Calendario ||--o{ Fact_Marketing_Inversion : "fecha_mes"

    Dim_Clientes ||--o{ Fact_Visitas_Preventa : "cliente_visitado"
    Dim_Clientes ||--o{ Fact_Pedidos : "cliente_pedido"
    Dim_Clientes ||--o{ Fact_Ventas : "cliente_facturado"
    Dim_Clientes ||--o{ Fact_Entregas_Logistica : "cliente_entrega"
    Dim_Clientes ||--o{ Fact_Gestion_Cobros : "cliente_cartera"

    Dim_Vendedores ||--o{ Fact_Visitas_Preventa : "vendedor_visita"
    Dim_Vendedores ||--o{ Fact_Pedidos : "vendedor_pedido"
    Dim_Vendedores ||--o{ Fact_Ventas : "vendedor_venta"
    Dim_Vendedores ||--o{ Fact_Gestion_Cobros : "vendedor_cobro"
    Dim_Vendedores ||--o{ Fact_Metas_Comerciales : "vendedor_meta"

    Dim_Supervisores ||--o{ Fact_Visitas_Preventa : "sup_visita"
    Dim_Supervisores ||--o{ Fact_Pedidos : "sup_pedido"
    Dim_Supervisores ||--o{ Fact_Ventas : "sup_venta"
    Dim_Supervisores ||--o{ Fact_Metas_Comerciales : "sup_meta"

    Dim_Productos ||--o{ Fact_Pedidos : "sku_pedido"
    Dim_Productos ||--o{ Fact_Ventas : "sku_vendido"
    Dim_Productos ||--o{ Fact_Produccion : "sku_producido"
    Dim_Productos ||--o{ Fact_Gestion_Almacen : "sku_kardex"
    Dim_Productos ||--|| Agg_Resumen_Inventario : "snapshot_cierre"

    Dim_Choferes ||--o{ Fact_Entregas_Logistica : "chofer_despacho"
    Dim_Flota_Vehiculos ||--o{ Fact_Entregas_Logistica : "unidad_despacho"
    Dim_Empleados_RRHH ||--o{ Fact_Nomina_RRHH : "nomina_mensual"
    Dim_Campanas_Marketing ||--o{ Fact_Marketing_Inversion : "inversion_campana"
    Dim_Campanas_Marketing ||--o{ Fact_Pedidos : "atribucion_pedido"
    Dim_Campanas_Marketing ||--o{ Fact_Ventas : "atribucion_venta"
```

---

## 3. Índice de Scripts en `sql_server/`

| Orden | Archivo | Propósito |
| :---: | :--- | :--- |
| 0 | `00_DDL_Completo_ERP_CRM_CONSUMO_RD_PRO.sql` | Script autocontenido con las 21 tablas, tipos nativos SQL Server, PKs, `UNIQUE` y las 49 Foreign Keys para desplegar en cualquier servidor. |
| 1 | `01_Relaciones_FK_y_Diagrama_SSMS.sql` | Aplica las 49 Foreign Keys (`WITH CHECK`) + miembro orgánico `'SIN-CAMPANA'` para habilitar el *Database Diagram* nativo en SSMS. *(Ya ejecutado en LocalDB).* |
| 2 | `02_Vistas_Analiticas_ERP_CRM_RD.sql` | Crea las 6 vistas ejecutivas (`vw_Resumen_PnL_Mensual`, `vw_Efectividad_Vendedores_GPS`, `vw_Desempeno_Choferes_OTIF_GPS`, `vw_Cumplimiento_Pedidos_Mensual`, `vw_Aging_Cartera_CxC`, `vw_Alertas_Inventario_FEFO`). *(Ya ejecutado en LocalDB).* |
| 3 | `03_Consultas_Auditoria_QA.sql` | Consultas listas para abrir y correr en SSMS para validar el cuadre `0.00`, KPIs, GPS y alertas. |
| 4 | `DIAGRAMA_ER_INTERACTIVO_ERP_CRM_RD.html` | Visor visual interactivo en navegador con filtros por módulo, zoom/pan y las 49 relaciones FK reales. |
