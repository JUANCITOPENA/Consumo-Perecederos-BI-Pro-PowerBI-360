# -*- coding: utf-8 -*-
r"""
Módulo PBIP-1: Generador del Semantic Model (TMDL) conectado a SQL Server
Servidor: localhost | Base de Datos: ERP_CRM_CONSUMO_RD_PRO
Genera:
  - .platform, definition.pbism, database.tmdl, model.tmdl, expressions.tmdl
  - cultures/es-ES.tmdl (gramática canónica cultureInfo + contentType: json)
  - 21 archivos tables/*.tmdl leyendo el esquema exacto en vivo de SQL Server
  - relationships.tmdl (Estrella Pura 1:* sin rutas ambiguas)
"""

import os
import json
import uuid
import pyodbc

SQL_SERVER_HOST = "localhost"
SQL_SERVER_DB = "ERP_CRM_CONSUMO_RD_PRO"


def new_guid() -> str:
    return str(uuid.uuid4())


def sql_to_tmdl_type(sql_type: str, col_name: str) -> tuple:
    """Mapea tipo SQL Server -> (dataType TMDL, formatString, summarizeBy, dataCategory)."""
    t = sql_type.lower()
    cat = None
    if col_name == "Foto_URL":
        cat = "ImageUrl"
    elif col_name.startswith("Lat"):
        cat = "Latitude"
    elif col_name.startswith("Lon"):
        cat = "Longitude"
    elif col_name == "Provincia":
        cat = "StateOrProvince"

    if t in ("date", "datetime", "datetime2"):
        return "dateTime", "Short Date", "none", None
    if t in ("int", "bigint", "smallint", "tinyint"):
        summ = "none" if (col_name.endswith("_Orden") or col_name.endswith("_Num") or col_name in ("Anio", "Semana_Anio", "Dia_Mes", "Anio_Fabricacion", "Vida_Util_Dias", "Plazo_Credito_Dias")) else "sum"
        return "int64", "#,0", summ, cat
    if t in ("decimal", "numeric", "float", "real", "money"):
        if col_name.startswith(("Lat", "Lon")):
            return "double", "0.000000", "none", cat
        if any(k in col_name for k in ("Porcentaje", "Pct", "Tasa", "Ratio", "Comision_Pct")):
            return "double", "0.00%", "none", cat
        return "double", "#,0.00", "sum", cat
    return "string", None, "none", cat


def generar_semantic_model(pbip_root: str, proj_name: str, medidas_tmdl_content: str) -> dict:
    """Construye la carpeta <proj_name>.SemanticModel completa y retorna el esquema de columnas."""
    sm_dir = os.path.join(pbip_root, f"{proj_name}.SemanticModel")
    def_dir = os.path.join(sm_dir, "definition")
    tbl_dir = os.path.join(def_dir, "tables")
    cul_dir = os.path.join(def_dir, "cultures")
    os.makedirs(tbl_dir, exist_ok=True)
    os.makedirs(cul_dir, exist_ok=True)

    # 1. .platform
    platform_json = {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
        "metadata": {"type": "SemanticModel", "displayName": proj_name},
        "config": {"version": "2.0", "logicalId": new_guid()},
    }
    with open(os.path.join(sm_dir, ".platform"), "w", encoding="utf-8") as f:
        json.dump(platform_json, f, indent=2)

    # 2. definition.pbism
    pbism_json = {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
        "version": "4.2",
        "settings": {},
    }
    with open(os.path.join(sm_dir, "definition.pbism"), "w", encoding="utf-8") as f:
        json.dump(pbism_json, f, indent=2)

    # 3. database.tmdl
    with open(os.path.join(def_dir, "database.tmdl"), "w", encoding="utf-8") as f:
        f.write("database\n\tcompatibilityLevel: 1606\n")

    # 4. cultures/es-ES.tmdl (Regla canónica: cultureInfo + contentType: json, SIN lineageTag)
    culture_tmdl = (
        "cultureInfo es-ES\n\n"
        "\tlinguisticMetadata =\n"
        "\t\t\t{\n"
        '\t\t\t  "Version": "1.0.0",\n'
        '\t\t\t  "Language": "es-ES"\n'
        "\t\t\t}\n"
        "\t\tcontentType: json\n"
    )
    with open(os.path.join(cul_dir, "es-ES.tmdl"), "w", encoding="utf-8") as f:
        f.write(culture_tmdl)

    # 5. expressions.tmdl (Conexión centralizada SQL Server con Query Folding)
    expr_tmdl = (
        "expression OrigenSQL =\n"
        "\t\tlet\n"
        f'\t\t    Source = Sql.Database("{SQL_SERVER_HOST}", "{SQL_SERVER_DB}")\n'
        "\t\tin\n"
        "\t\t    Source\n"
        f"\tlineageTag: {new_guid()}\n\n"
        "\tannotation PBI_NavigationStepName = Navegación\n\n"
        "\tannotation PBI_ResultType = Table\n"
    )
    with open(os.path.join(def_dir, "expressions.tmdl"), "w", encoding="utf-8") as f:
        f.write(expr_tmdl)

    # 6. Leer esquema exacto en vivo de las 21 tablas en SQL Server
    conn = pyodbc.connect(
        f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={SQL_SERVER_HOST};DATABASE={SQL_SERVER_DB};Trusted_Connection=yes;",
        autocommit=True,
    )
    cur = conn.cursor()
    cur.execute("""
        SELECT name FROM sys.tables
        WHERE name NOT LIKE 'sysdiagrams%'
        ORDER BY CASE WHEN name LIKE 'Dim_%' THEN 1 WHEN name LIKE 'Fact_%' THEN 2 ELSE 3 END, name
    """)
    table_names = [r[0] for r in cur.fetchall()]

    sort_by_rules = {
        ("Dim_Calendario", "Mes_Nombre"): "Mes_Num",
        ("Dim_Calendario", "Mes_Corto"): "Mes_Num",
        ("Dim_Calendario", "Anio_Mes"): "Anio_Mes_Orden",
        ("Dim_Calendario", "Dia_Semana"): "Dia_Semana_Num",
    }

    schema_map = {}

    for tbl in table_names:
        cur.execute("""
            SELECT c.name, t.name AS sql_type
            FROM sys.columns c
            INNER JOIN sys.types t ON c.user_type_id = t.user_type_id
            WHERE c.object_id = OBJECT_ID(?)
            ORDER BY c.column_id
        """, f"dbo.[{tbl}]")
        cols = cur.fetchall()
        schema_map[tbl] = [c[0] for c in cols]

        lines = [
            f"table {tbl}",
            f"\tlineageTag: {new_guid()}",
        ]
        if tbl == "Dim_Calendario":
            lines.append("\tdataCategory: Time")
        lines.append("")

        for idx, (cname, stype) in enumerate(cols):
            dtype, fmt, summ, dcat = sql_to_tmdl_type(stype, cname)
            lines.append(f"\tcolumn {cname}")
            lines.append(f"\t\tdataType: {dtype}")
            if tbl == "Dim_Calendario" and cname == "Fecha":
                lines.append("\t\tisKey")
            if fmt:
                lines.append(f"\t\tformatString: {fmt}")
            lines.append(f"\t\tlineageTag: {new_guid()}")
            if dcat:
                lines.append(f"\t\tdataCategory: {dcat}")
            if (tbl, cname) in sort_by_rules:
                lines.append(f"\t\tsortByColumn: {sort_by_rules[(tbl, cname)]}")
            lines.append(f"\t\tsummarizeBy: {summ}")
            lines.append(f"\t\tsourceColumn: {cname}")
            lines.append("")

        # Partición M (Nivel 1 = 1 tab, Nivel 2 = 2 tabs, Nivel 3 = 3 tabs — Gramática TMDL estricta)
        lines.extend([
            f"\tpartition {tbl} = m",
            "\t\tmode: import",
            "\t\tsource =",
            "\t\t\tlet",
            f'\t\t\t    Origen = OrigenSQL{{[Schema="dbo",Item="{tbl}"]}}[Data]',
            "\t\t\tin",
            "\t\t\t    Origen",
            "",
            "\tannotation PBI_ResultType = Table",
            "",
        ])

        with open(os.path.join(tbl_dir, f"{tbl}.tmdl"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    conn.close()

    # 7. Tabla Maestra _Medidas.tmdl
    with open(os.path.join(tbl_dir, "_Medidas.tmdl"), "w", encoding="utf-8") as f:
        f.write(medidas_tmdl_content)

    # 8. relationships.tmdl — Estrella Pura 1:* Unidireccional (CERO rutas ambiguas, CERO ciclos)
    relaciones = [
        # Dim_Calendario -> 10 tablas de hechos
        ("Fact_Ventas", "Fecha", "Dim_Calendario", "Fecha"),
        ("Fact_Pedidos", "Fecha_Pedido", "Dim_Calendario", "Fecha"),
        ("Fact_Visitas_Preventa", "Fecha_Visita", "Dim_Calendario", "Fecha"),
        ("Fact_Entregas_Logistica", "Fecha_Despacho", "Dim_Calendario", "Fecha"),
        ("Fact_Produccion", "Fecha_Orden", "Dim_Calendario", "Fecha"),
        ("Fact_Gestion_Almacen", "Fecha_Movimiento", "Dim_Calendario", "Fecha"),
        ("Fact_Gestion_Cobros", "Fecha_Emision", "Dim_Calendario", "Fecha"),
        ("Fact_Metas_Comerciales", "Fecha_Mes", "Dim_Calendario", "Fecha"),
        ("Fact_Nomina_RRHH", "Fecha_Mes", "Dim_Calendario", "Fecha"),
        ("Fact_Marketing_Inversion", "Fecha_Mes", "Dim_Calendario", "Fecha"),
        # Dim_Productos -> Hechos + Agg
        ("Fact_Ventas", "Codigo_Producto", "Dim_Productos", "Codigo_Producto"),
        ("Fact_Pedidos", "Codigo_Producto", "Dim_Productos", "Codigo_Producto"),
        ("Fact_Produccion", "Codigo_Producto", "Dim_Productos", "Codigo_Producto"),
        ("Fact_Gestion_Almacen", "Codigo_Producto", "Dim_Productos", "Codigo_Producto"),
        ("Agg_Resumen_Inventario", "Codigo_Producto", "Dim_Productos", "Codigo_Producto"),
        # Dim_Clientes -> Hechos
        ("Fact_Ventas", "Codigo_Cliente", "Dim_Clientes", "Codigo_Cliente"),
        ("Fact_Pedidos", "Codigo_Cliente", "Dim_Clientes", "Codigo_Cliente"),
        ("Fact_Visitas_Preventa", "Codigo_Cliente", "Dim_Clientes", "Codigo_Cliente"),
        ("Fact_Entregas_Logistica", "Codigo_Cliente", "Dim_Clientes", "Codigo_Cliente"),
        ("Fact_Gestion_Cobros", "Codigo_Cliente", "Dim_Clientes", "Codigo_Cliente"),
        # Dim_Vendedores -> Hechos
        ("Fact_Ventas", "Codigo_Vendedor", "Dim_Vendedores", "Codigo_Vendedor"),
        ("Fact_Pedidos", "Codigo_Vendedor", "Dim_Vendedores", "Codigo_Vendedor"),
        ("Fact_Visitas_Preventa", "Codigo_Vendedor", "Dim_Vendedores", "Codigo_Vendedor"),
        ("Fact_Gestion_Cobros", "Codigo_Vendedor", "Dim_Vendedores", "Codigo_Vendedor"),
        ("Fact_Metas_Comerciales", "Codigo_Vendedor", "Dim_Vendedores", "Codigo_Vendedor"),
        # Dim_Supervisores -> Hechos
        ("Fact_Ventas", "Codigo_Supervisor", "Dim_Supervisores", "Codigo_Supervisor"),
        ("Fact_Pedidos", "Codigo_Supervisor", "Dim_Supervisores", "Codigo_Supervisor"),
        ("Fact_Visitas_Preventa", "Codigo_Supervisor", "Dim_Supervisores", "Codigo_Supervisor"),
        ("Fact_Metas_Comerciales", "Codigo_Supervisor", "Dim_Supervisores", "Codigo_Supervisor"),
        # Dim_Geografia_RD -> Hechos
        ("Fact_Ventas", "Codigo_Provincia", "Dim_Geografia_RD", "Codigo_Provincia"),
        ("Fact_Pedidos", "Codigo_Provincia", "Dim_Geografia_RD", "Codigo_Provincia"),
        ("Fact_Visitas_Preventa", "Codigo_Provincia", "Dim_Geografia_RD", "Codigo_Provincia"),
        ("Fact_Entregas_Logistica", "Codigo_Provincia", "Dim_Geografia_RD", "Codigo_Provincia"),
        ("Fact_Gestion_Cobros", "Codigo_Provincia", "Dim_Geografia_RD", "Codigo_Provincia"),
        # Dim_Campanas_Marketing -> Hechos
        ("Fact_Ventas", "Codigo_Campana", "Dim_Campanas_Marketing", "Codigo_Campana"),
        ("Fact_Pedidos", "Codigo_Campana", "Dim_Campanas_Marketing", "Codigo_Campana"),
        ("Fact_Marketing_Inversion", "Codigo_Campana", "Dim_Campanas_Marketing", "Codigo_Campana"),
        # Dim_Choferes / Dim_Flota_Vehiculos -> Logística
        ("Fact_Entregas_Logistica", "Codigo_Chofer", "Dim_Choferes", "Codigo_Chofer"),
        ("Fact_Entregas_Logistica", "Codigo_Vehiculo", "Dim_Flota_Vehiculos", "Codigo_Vehiculo"),
        # Dim_Empleados_RRHH -> Nómina
        ("Fact_Nomina_RRHH", "Codigo_Empleado", "Dim_Empleados_RRHH", "Codigo_Empleado"),
    ]

    rel_lines = []
    for ft, fc, dt, dc in relaciones:
        rel_lines.append(f"relationship {new_guid()}")
        rel_lines.append(f"\tfromColumn: {ft}.{fc}")
        rel_lines.append(f"\ttoColumn: {dt}.{dc}")
        rel_lines.append("")

    with open(os.path.join(def_dir, "relationships.tmdl"), "w", encoding="utf-8") as f:
        f.write("\n".join(rel_lines))

    # 9. model.tmdl
    all_tables = table_names + ["_Medidas"]
    q_order = json.dumps(["OrigenSQL"] + all_tables, ensure_ascii=False)
    model_lines = [
        "model Model",
        "\tculture: es-ES",
        "\tdefaultPowerBIDataSourceVersion: powerBI_V3",
        "\tsourceQueryCulture: es-DO",
        "\tdataAccessOptions",
        "\t\tlegacyRedirects",
        "\t\treturnErrorValuesAsNull",
        "",
        f"annotation PBI_QueryOrder = {q_order}",
        "",
        "annotation __PBI_TimeIntelligenceEnabled = 0",
        "",
        'annotation PBI_ProTooling = ["DevMode"]',
        "",
    ]
    for t in all_tables:
        model_lines.append(f"ref table {t}")
    model_lines.extend(["", "ref cultureInfo es-ES", ""])

    with open(os.path.join(def_dir, "model.tmdl"), "w", encoding="utf-8") as f:
        f.write("\n".join(model_lines))

    return schema_map
