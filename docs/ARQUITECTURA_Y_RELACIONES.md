# 🕸️ Arquitectura del Modelo Semántico y Relaciones (Esquema en Estrella)

> **Tablas totales:** `22` (10 Dimensiones, 10 Hechos, 1 Agregadas, 1 Medidas/Soporte)
> **Relaciones totales:** `40` (40 Activas, 0 Inactivas)

---

## 🖼️ Vista del Modelo en Power BI Desktop

![Diagrama del Modelo Semántico en Power BI](screenshots/modelo_estrella_relaciones.jpg)

---

## 🗺️ Diagrama de Relaciones (Mermaid ER)

```mermaid
erDiagram
    Fact_Ventas }o--|| Dim_Calendario : "Fecha (ACTIVA)"
    Fact_Pedidos }o--|| Dim_Calendario : "Fecha_Pedido (ACTIVA)"
    Fact_Visitas_Preventa }o--|| Dim_Calendario : "Fecha_Visita (ACTIVA)"
    Fact_Entregas_Logistica }o--|| Dim_Calendario : "Fecha_Despacho (ACTIVA)"
    Fact_Produccion }o--|| Dim_Calendario : "Fecha_Orden (ACTIVA)"
    Fact_Gestion_Almacen }o--|| Dim_Calendario : "Fecha_Movimiento (ACTIVA)"
    Fact_Gestion_Cobros }o--|| Dim_Calendario : "Fecha_Emision (ACTIVA)"
    Fact_Metas_Comerciales }o--|| Dim_Calendario : "Fecha_Mes (ACTIVA)"
    Fact_Nomina_RRHH }o--|| Dim_Calendario : "Fecha_Mes (ACTIVA)"
    Fact_Marketing_Inversion }o--|| Dim_Calendario : "Fecha_Mes (ACTIVA)"
    Fact_Ventas }o--|| Dim_Productos : "Codigo_Producto (ACTIVA)"
    Fact_Pedidos }o--|| Dim_Productos : "Codigo_Producto (ACTIVA)"
    Fact_Produccion }o--|| Dim_Productos : "Codigo_Producto (ACTIVA)"
    Fact_Gestion_Almacen }o--|| Dim_Productos : "Codigo_Producto (ACTIVA)"
    Agg_Resumen_Inventario }o--|| Dim_Productos : "Codigo_Producto (ACTIVA)"
    Fact_Ventas }o--|| Dim_Clientes : "Codigo_Cliente (ACTIVA)"
    Fact_Pedidos }o--|| Dim_Clientes : "Codigo_Cliente (ACTIVA)"
    Fact_Visitas_Preventa }o--|| Dim_Clientes : "Codigo_Cliente (ACTIVA)"
    Fact_Entregas_Logistica }o--|| Dim_Clientes : "Codigo_Cliente (ACTIVA)"
    Fact_Gestion_Cobros }o--|| Dim_Clientes : "Codigo_Cliente (ACTIVA)"
    Fact_Ventas }o--|| Dim_Vendedores : "Codigo_Vendedor (ACTIVA)"
    Fact_Pedidos }o--|| Dim_Vendedores : "Codigo_Vendedor (ACTIVA)"
    Fact_Visitas_Preventa }o--|| Dim_Vendedores : "Codigo_Vendedor (ACTIVA)"
    Fact_Gestion_Cobros }o--|| Dim_Vendedores : "Codigo_Vendedor (ACTIVA)"
    Fact_Metas_Comerciales }o--|| Dim_Vendedores : "Codigo_Vendedor (ACTIVA)"
    Fact_Ventas }o--|| Dim_Supervisores : "Codigo_Supervisor (ACTIVA)"
    Fact_Pedidos }o--|| Dim_Supervisores : "Codigo_Supervisor (ACTIVA)"
    Fact_Visitas_Preventa }o--|| Dim_Supervisores : "Codigo_Supervisor (ACTIVA)"
    Fact_Metas_Comerciales }o--|| Dim_Supervisores : "Codigo_Supervisor (ACTIVA)"
    Fact_Ventas }o--|| Dim_Geografia_RD : "Codigo_Provincia (ACTIVA)"
    Fact_Pedidos }o--|| Dim_Geografia_RD : "Codigo_Provincia (ACTIVA)"
    Fact_Visitas_Preventa }o--|| Dim_Geografia_RD : "Codigo_Provincia (ACTIVA)"
    Fact_Entregas_Logistica }o--|| Dim_Geografia_RD : "Codigo_Provincia (ACTIVA)"
    Fact_Gestion_Cobros }o--|| Dim_Geografia_RD : "Codigo_Provincia (ACTIVA)"
    Fact_Ventas }o--|| Dim_Campanas_Marketing : "Codigo_Campana (ACTIVA)"
    Fact_Pedidos }o--|| Dim_Campanas_Marketing : "Codigo_Campana (ACTIVA)"
    Fact_Marketing_Inversion }o--|| Dim_Campanas_Marketing : "Codigo_Campana (ACTIVA)"
    Fact_Entregas_Logistica }o--|| Dim_Choferes : "Codigo_Chofer (ACTIVA)"
    Fact_Entregas_Logistica }o--|| Dim_Flota_Vehiculos : "Codigo_Vehiculo (ACTIVA)"
    Fact_Nomina_RRHH }o--|| Dim_Empleados_RRHH : "Codigo_Empleado (ACTIVA)"
```

---

## 📋 Matriz Completa de Relaciones TMDL

| # | Tabla Origen (Hecho) | Columna Origen | Tabla Destino (Dimensión) | Columna Destino | Estado | Dirección |
|---|---|---|---|---|---|---|
| 1 | `Fact_Ventas` | `Fecha` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 2 | `Fact_Pedidos` | `Fecha_Pedido` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 3 | `Fact_Visitas_Preventa` | `Fecha_Visita` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 4 | `Fact_Entregas_Logistica` | `Fecha_Despacho` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 5 | `Fact_Produccion` | `Fecha_Orden` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 6 | `Fact_Gestion_Almacen` | `Fecha_Movimiento` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 7 | `Fact_Gestion_Cobros` | `Fecha_Emision` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 8 | `Fact_Metas_Comerciales` | `Fecha_Mes` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 9 | `Fact_Nomina_RRHH` | `Fecha_Mes` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 10 | `Fact_Marketing_Inversion` | `Fecha_Mes` | `Dim_Calendario` | `Fecha` | ✅ Activa | `oneDirection` |
| 11 | `Fact_Ventas` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 12 | `Fact_Pedidos` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 13 | `Fact_Produccion` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 14 | `Fact_Gestion_Almacen` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 15 | `Agg_Resumen_Inventario` | `Codigo_Producto` | `Dim_Productos` | `Codigo_Producto` | ✅ Activa | `oneDirection` |
| 16 | `Fact_Ventas` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 17 | `Fact_Pedidos` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 18 | `Fact_Visitas_Preventa` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 19 | `Fact_Entregas_Logistica` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 20 | `Fact_Gestion_Cobros` | `Codigo_Cliente` | `Dim_Clientes` | `Codigo_Cliente` | ✅ Activa | `oneDirection` |
| 21 | `Fact_Ventas` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 22 | `Fact_Pedidos` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 23 | `Fact_Visitas_Preventa` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 24 | `Fact_Gestion_Cobros` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 25 | `Fact_Metas_Comerciales` | `Codigo_Vendedor` | `Dim_Vendedores` | `Codigo_Vendedor` | ✅ Activa | `oneDirection` |
| 26 | `Fact_Ventas` | `Codigo_Supervisor` | `Dim_Supervisores` | `Codigo_Supervisor` | ✅ Activa | `oneDirection` |
| 27 | `Fact_Pedidos` | `Codigo_Supervisor` | `Dim_Supervisores` | `Codigo_Supervisor` | ✅ Activa | `oneDirection` |
| 28 | `Fact_Visitas_Preventa` | `Codigo_Supervisor` | `Dim_Supervisores` | `Codigo_Supervisor` | ✅ Activa | `oneDirection` |
| 29 | `Fact_Metas_Comerciales` | `Codigo_Supervisor` | `Dim_Supervisores` | `Codigo_Supervisor` | ✅ Activa | `oneDirection` |
| 30 | `Fact_Ventas` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 31 | `Fact_Pedidos` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 32 | `Fact_Visitas_Preventa` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 33 | `Fact_Entregas_Logistica` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 34 | `Fact_Gestion_Cobros` | `Codigo_Provincia` | `Dim_Geografia_RD` | `Codigo_Provincia` | ✅ Activa | `oneDirection` |
| 35 | `Fact_Ventas` | `Codigo_Campana` | `Dim_Campanas_Marketing` | `Codigo_Campana` | ✅ Activa | `oneDirection` |
| 36 | `Fact_Pedidos` | `Codigo_Campana` | `Dim_Campanas_Marketing` | `Codigo_Campana` | ✅ Activa | `oneDirection` |
| 37 | `Fact_Marketing_Inversion` | `Codigo_Campana` | `Dim_Campanas_Marketing` | `Codigo_Campana` | ✅ Activa | `oneDirection` |
| 38 | `Fact_Entregas_Logistica` | `Codigo_Chofer` | `Dim_Choferes` | `Codigo_Chofer` | ✅ Activa | `oneDirection` |
| 39 | `Fact_Entregas_Logistica` | `Codigo_Vehiculo` | `Dim_Flota_Vehiculos` | `Codigo_Vehiculo` | ✅ Activa | `oneDirection` |
| 40 | `Fact_Nomina_RRHH` | `Codigo_Empleado` | `Dim_Empleados_RRHH` | `Codigo_Empleado` | ✅ Activa | `oneDirection` |