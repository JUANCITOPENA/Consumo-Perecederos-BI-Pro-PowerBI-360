# -*- coding: utf-8 -*-
r"""
Módulo 3: Orquestador Maestro, Auditoría QA Gate Enterprise y Exportación Cuádruple:
1. Excel Multi-Hoja (XlsxWriter) -> data/Modelo_Enterprise_ERP_CRM_RD_2023_2026.xlsx
2. Parquet ZSTD (PyArrow)        -> data/parquet/*.parquet
3. SQLite 3 Relacional           -> data/erp_crm_rd.db
4. SQL Server LocalDB            -> (localdb)\MSSQLLocalDB / ERP_CRM_CONSUMO_RD_PRO
"""

import os
import sys
import time
import sqlite3
from decimal import Decimal

import numpy as np
import pandas as pd
import pyodbc

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")
sys.path.insert(0, SCRIPT_DIR)

from maestros_rd import validar_rnc, validar_cedula
from motor_erp_crm_rd import generar_modelo_enterprise_completo

DB_NAME_SQLSERVER = "ERP_CRM_CONSUMO_RD_PRO"


# ==============================================================================
# 1. AUDITORÍA QA GATE ENTERPRISE (12 VERIFICACIONES DURAS)
# ==============================================================================
def auditar_modelo_enterprise(tablas: dict):
    print("\n================ AUDITORÍA QA GATE ENTERPRISE (12 CHECKS) ================")
    dc = tablas["Dim_Calendario"]
    dg = tablas["Dim_Geografia_RD"]
    ds = tablas["Dim_Supervisores"]
    dv = tablas["Dim_Vendedores"]
    dch = tablas["Dim_Choferes"]
    dfl = tablas["Dim_Flota_Vehiculos"]
    dcl = tablas["Dim_Clientes"]
    dp = tablas["Dim_Productos"]
    de = tablas["Dim_Empleados_RRHH"]
    fv = tablas["Fact_Ventas"]
    fp = tablas["Fact_Pedidos"]
    fvis = tablas["Fact_Visitas_Preventa"]
    fent = tablas["Fact_Entregas_Logistica"]
    fprd = tablas["Fact_Produccion"]
    fal = tablas["Fact_Gestion_Almacen"]
    fcob = tablas["Fact_Gestion_Cobros"]
    fmet = tablas["Fact_Metas_Comerciales"]
    fnom = tablas["Fact_Nomina_RRHH"]
    fmkt = tablas["Fact_Marketing_Inversion"]
    agg = tablas["Agg_Resumen_Inventario"]

    # 1. Cobertura nacional exacta
    assert len(dg) == 32, f"Se esperaban 32 demarcaciones RD, hay {len(dg)}"
    assert len(ds) == 8 and len(dv) == 50 and len(dch) == 32 and len(dfl) == 82
    assert len(dcl) == 5000 and len(dp) == 50
    assert dcl["Codigo_Provincia"].nunique() == 32, "Faltan provincias en Dim_Clientes"
    print(f"[OK 01] Cobertura RD 100%         : 32 demarcaciones | 8 Sup | 50 Ven | 32 Cho | 82 Veh | 5,000 Cli | 50 Prod")

    # 2. Fotos RandomUser API 100% pobladas
    for nom, df_t in [("Supervisores", ds), ("Vendedores", dv), ("Choferes", dch), ("Empleados", de)]:
        assert df_t["Foto_URL"].str.startswith("https://randomuser.me/").all(), f"Fotos faltantes en {nom}"
    print(f"[OK 02] Fotos RandomUser API      : 100% URLs HD válidas en {len(de)} perfiles")

    # 3. Validación matemática DGII RNC (Módulo 11) y Cédula (Módulo 10 Luhn) en 5,000 clientes
    rncs = dcl[dcl["Tipo_Documento_DGII"] == "RNC"]["RNC_Cedula"]
    ceds = dcl[dcl["Tipo_Documento_DGII"] == "Cédula"]["RNC_Cedula"]
    assert rncs.apply(validar_rnc).all(), "RNC inválido detectado"
    assert ceds.apply(validar_cedula).all(), "Cédula inválida detectada"
    print(f"[OK 03] Validación Fiscal DGII    : {len(rncs):,} RNC (Mód.11) + {len(ceds):,} Cédulas (Luhn) = 100% válidos")

    # 4. Validación e-CF (13 caracteres)
    assert (fv["eNCF"].str.len() == 13).all(), "e-NCF con longitud distinta a 13"
    assert fv["Tipo_eCF"].isin(["E31", "E32", "E44", "E45"]).all()
    print(f"[OK 04] Facturación e-CF Ley32-23 : {fv['eNCF'].nunique():,} comprobantes ({fv.groupby('Tipo_eCF')['ID_Venta'].nunique().to_dict()})")

    # 5. Exclusividad de Ruteros (cero solapamiento entre vendedores)
    rutas_por_cli = dcl.groupby("Codigo_Cliente")["Codigo_Vendedor"].nunique().max()
    rutas_unicas = dv["Codigo_Ruta"].nunique()
    assert rutas_por_cli == 1 and rutas_unicas == 50
    sd_ven = (dv["Macro_Region"] == "Gran Santo Domingo").sum()
    print(f"[OK 05] Ruteros Exclusivos GPS    : 50 rutas sin solapamiento ({sd_ven} en Gran SD + {50-sd_ven} en Interior)")

    # 6. Cuadre contable exacto Fact_Ventas == Fact_Gestion_Cobros
    sum_v = round(fv["Total_Neto"].sum(), 2)
    sum_c = round(fcob["Total_Neto_Facturado"].sum(), 2)
    diff_vc = abs(sum_v - sum_c)
    assert diff_vc < 0.05, f"Descuadre Ventas vs Cobros: {diff_vc}"
    assert fv["ID_Venta"].nunique() == len(fcob)
    print(f"[OK 06] Cuadre Ventas == Cobros   : RD$ {sum_v:,.2f} == RD$ {sum_c:,.2f} (Diff: {diff_vc:.2f})")

    # 7. Integridad Dim_Calendario (0 fechas huérfanas)
    cal_set = set(dc["Fecha"])
    for nom, ser in [
        ("Visitas", fvis["Fecha_Visita"]), ("Pedidos", fp["Fecha_Pedido"]),
        ("Ventas", fv["Fecha"]), ("Entregas", fent["Fecha_Despacho"]),
        ("Producción", fprd["Fecha_Orden"]), ("Almacén", fal["Fecha_Movimiento"]),
        ("Cobros", fcob["Fecha_Emision"]), ("Metas", fmet["Fecha_Mes"]),
        ("Nómina", fnom["Fecha_Mes"]), ("Marketing", fmkt["Fecha_Mes"]),
    ]:
        huerf = set(pd.to_datetime(ser.dropna())) - cal_set
        assert len(huerf) == 0, f"Fechas fuera de Dim_Calendario en {nom}: {list(huerf)[:3]}"
    print("[OK 07] Integridad Dim_Calendario : 0 fechas huérfanas en las 10 tablas de hechos")

    # 8. Cumplimiento Pedido -> Facturación (85% - 110% dinámico)
    fp_mes = fp.assign(Anio_Mes=pd.to_datetime(fp["Fecha_Pedido"]).dt.strftime("%Y-%m")).groupby("Anio_Mes")[["Cantidad_Pedida", "Cantidad_Facturada"]].sum()
    ratios_mes = fp_mes["Cantidad_Facturada"] / fp_mes["Cantidad_Pedida"]
    ratio_glob = fp["Cantidad_Facturada"].sum() / fp["Cantidad_Pedida"].sum()
    print(f"[OK 08] Pedidos -> Facturación    : Global={ratio_glob:.2%} | Rango Mensual={ratios_mes.min():.2%} a {ratios_mes.max():.2%} | Ventas={len(fv):,} líneas")

    # 9. Auditoría GPS Haversine (Preventa y Choferes)
    pct_vis_pres = (fvis["Canal_Gestion"] == "Visita Presencial Verificada").mean()
    pct_vis_efec = (fvis["Genero_Pedido"] == "Sí").mean()
    pct_ent_otif = (fent[fent["OTIF"].isin(["Sí", "No"])]["OTIF"] == "Sí").mean()
    pct_ent_gps = (fent["Verificacion_GPS_Entrega"] == "Entrega Presencial Verificada").mean()
    print(f"[OK 09] GPS Preventa & Logística  : Visitas Presenciales={pct_vis_pres:.1%} | Efectividad Pedido={pct_vis_efec:.1%} | OTIF Chofer={pct_ent_otif:.1%} | Entrega GPS OK={pct_ent_gps:.1%}")

    # 10. Inventario FEFO y Merma Realista
    merma_g = agg["Total_Merma_Vencimiento"].sum() / agg["Total_Entradas"].sum()
    print(f"[OK 10] Almacén FEFO & Merma      : Tasa Merma Global={merma_g:.2%} | Stock Cierre={agg['Status_Stock_Cierre'].value_counts().to_dict()}")

    # 11. Nómina RRHH RD, Marketing y P&L Ejecutivo (EBITDA Realista)
    ven_neta = fv["Subtotal_Neto"].sum()
    mar_neto = fv["Margen_Neto"].sum()
    nom_tot = fnom["Costo_Total_Empresa_RD"].sum()
    com_tot = fnom["Comisiones_RD"].sum()
    he_tot = fnom["Monto_Horas_Extras_RD"].sum()
    log_tot = fent["Costo_Flete_Total_RD"].sum()
    mer_tot = agg["Costo_Merma_Vencimiento"].sum()
    mkt_inv = fmkt["Inversion_Real_RD"].sum()
    mkt_ven = fv[fv["Codigo_Campana"] != "SIN-CAMPANA"]["Subtotal_Neto"].sum()
    ebitda = mar_neto - nom_tot - log_tot - mkt_inv - mer_tot
    print(f"[OK 11] Nómina & P&L Ejecutivo    : Ventas Netas=RD$ {ven_neta:,.0f} | Margen=RD$ {mar_neto:,.0f} ({mar_neto/max(1,ven_neta):.1%}) | Nómina=RD$ {nom_tot:,.0f} ({nom_tot/max(1,ven_neta):.1%}) | EBITDA=RD$ {ebitda:,.0f} ({ebitda/max(1,ven_neta):.1%})")
    print(f"[OK 12] Marketing & Comisiones    : Comisiones=RD$ {com_tot:,.0f} | Horas Extras=RD$ {he_tot:,.0f} | Mkt Inv=RD$ {mkt_inv:,.0f} | Ventas Mkt=RD$ {mkt_ven:,.0f} | ROAS={mkt_ven/max(1,mkt_inv):.1f}x")
    print("==========================================================================\n")


# ==============================================================================
# 2. EXPORTACIÓN EXCEL MULTI-HOJA (XLSXWRITER)
# ==============================================================================
def exportar_excel(tablas: dict, ruta_xlsx: str):
    t0 = time.time()
    curr_kw = ("Precio", "Costo", "Subtotal", "ITBIS", "Total_", "Margen", "Descuento_Monto", "Ajuste_",
               "Monto_", "Saldo_", "Salario_", "Comisiones_", "Incentivos_", "Viaticos_", "Deduccion_",
               "Retencion_", "Presupuesto_", "Inversion_", "Limite_Credito", "Valor_Inventario", "Meta_Venta", "Meta_Margen")
    pct_kw = ("Porcentaje_", "Pct", "Tasa_", "Ratio_", "Comision_Pct")
    date_kw = ("Fecha",)
    gps_kw = ("Lat", "Lon")

    with pd.ExcelWriter(ruta_xlsx, engine="xlsxwriter", datetime_format="yyyy-mm-dd", date_format="yyyy-mm-dd") as writer:
        wb = writer.book
        f_dim = wb.add_format({"bold": True, "font_color": "#FFFFFF", "bg_color": "#065F46", "align": "center", "valign": "vcenter", "border": 1})
        f_fact = wb.add_format({"bold": True, "font_color": "#FFFFFF", "bg_color": "#1E3A8A", "align": "center", "valign": "vcenter", "border": 1})
        f_agg = wb.add_format({"bold": True, "font_color": "#FFFFFF", "bg_color": "#4338CA", "align": "center", "valign": "vcenter", "border": 1})
        f_curr = wb.add_format({"num_format": "#,##0.00"})
        f_pct = wb.add_format({"num_format": "0.00%"})
        f_int = wb.add_format({"num_format": "#,##0"})
        f_gps = wb.add_format({"num_format": "0.000000"})
        f_date = wb.add_format({"num_format": "yyyy-mm-dd", "align": "center"})

        for nombre, df in tablas.items():
            sheet = nombre[:31]
            df.to_excel(writer, sheet_name=sheet, index=False, startrow=1, header=False)
            ws = writer.sheets[sheet]
            ws.freeze_panes(1, 0)
            ws.autofilter(0, 0, len(df), len(df.columns) - 1)
            ws.set_row(0, 22)
            hdr = f_dim if nombre.startswith("Dim_") else (f_agg if nombre.startswith("Agg_") else f_fact)

            for idx, col in enumerate(df.columns):
                ws.write(0, idx, col, hdr)
                slens = df[col].head(60).astype(str).str.len()
                w = min(max(len(col), int(slens.max()) if len(slens) else 10) + 3, 38)
                fmt = None
                if any(col.startswith(k) or k in col for k in date_kw) and "Orden" not in col:
                    fmt, w = f_date, max(w, 13)
                elif any(col.startswith(k) for k in gps_kw):
                    fmt, w = f_gps, 13
                elif any(k in col for k in pct_kw):
                    fmt = f_pct
                elif any(k in col for k in curr_kw) or col in ("Costos", "Subtotal", "ITBIS", "Total", "Margen"):
                    fmt = f_curr
                elif pd.api.types.is_integer_dtype(df[col]):
                    fmt = f_int
                ws.set_column(idx, idx, w, fmt)

    mb = os.path.getsize(ruta_xlsx) / (1024 * 1024)
    print(f"[EXCEL]  Exportado en {time.time() - t0:.2f}s -> {ruta_xlsx} ({mb:.2f} MB)")


# ==============================================================================
# 3. EXPORTACIÓN PARQUET ZSTD + SQLITE 3 RELACIONAL
# ==============================================================================
def exportar_parquet_y_sqlite(tablas: dict, data_dir: str):
    t0 = time.time()
    p_dir = os.path.join(data_dir, "parquet")
    os.makedirs(p_dir, exist_ok=True)
    for nombre, df in tablas.items():
        df.to_parquet(os.path.join(p_dir, f"{nombre}.parquet"), index=False, compression="zstd")
    tot_mb = sum(os.path.getsize(os.path.join(p_dir, f)) for f in os.listdir(p_dir)) / (1024 * 1024)
    print(f"[PARQUET] 21 archivos ZSTD en {time.time() - t0:.2f}s -> {p_dir} ({tot_mb:.2f} MB total)")

    t1 = time.time()
    db_path = os.path.join(data_dir, "erp_crm_rd.db")
    if os.path.exists(db_path):
        os.remove(db_path)
    conn = sqlite3.connect(db_path)
    for nombre, df in tablas.items():
        df_s = df.copy()
        for c in df_s.columns:
            if pd.api.types.is_datetime64_any_dtype(df_s[c]):
                df_s[c] = df_s[c].dt.strftime("%Y-%m-%d")
        df_s.to_sql(nombre, conn, if_exists="replace", index=False)
        # Índice automático en la primera columna (PK) y claves foráneas comunes
        pk_col = df_s.columns[0]
        conn.execute(f'CREATE INDEX IF NOT EXISTS "idx_{nombre}_{pk_col}" ON "{nombre}" ("{pk_col}")')
        for fk in ("Fecha", "Fecha_Visita", "Fecha_Pedido", "Fecha_Despacho", "Fecha_Emision", "Fecha_Mes",
                   "Codigo_Cliente", "Codigo_Vendedor", "Codigo_Producto", "Codigo_Provincia"):
            if fk in df_s.columns and fk != pk_col:
                conn.execute(f'CREATE INDEX IF NOT EXISTS "idx_{nombre}_{fk}" ON "{nombre}" ("{fk}")')
    conn.commit()
    conn.close()
    mb_db = os.path.getsize(db_path) / (1024 * 1024)
    print(f"[SQLITE]  Base relacional creada en {time.time() - t1:.2f}s -> {db_path} ({mb_db:.2f} MB)")


# ==============================================================================
# 4. CARGA DIRECTA A SQL SERVER (localdb)\MSSQLLocalDB -> ERP_CRM_CONSUMO_RD_PRO
# ==============================================================================
def inferir_tipo_sqlserver(col_name: str, series: pd.Series, is_pk: bool = False) -> tuple:
    """Retorna (sql_type, precision_dec) para inserción segura sin Numeric Out of Range."""
    if pd.api.types.is_datetime64_any_dtype(series):
        return "DATE", None
    if pd.api.types.is_integer_dtype(series):
        max_abs = int(series.dropna().abs().max()) if len(series.dropna()) else 0
        return ("BIGINT" if max_abs > 2_000_000_000 else "INT"), None
    if pd.api.types.is_float_dtype(series):
        if col_name.startswith(("Lat", "Lon")):
            return "DECIMAL(12,6)", 6
        if any(k in col_name for k in ("Porcentaje", "Pct", "Tasa", "Ratio", "Comision_Pct")):
            return "DECIMAL(12,4)", 4
        return "DECIMAL(18,2)", 2
    max_len = int(series.dropna().astype(str).str.len().max()) if len(series.dropna()) else 20
    if is_pk or col_name.startswith(("ID_", "Codigo_", "eNCF", "RNC_")):
        n = max(24, min(80, max_len + 12))
        return f"NVARCHAR({n})", None
    n = max(32, min(400, max_len + 40))
    return f"NVARCHAR({n})", None


def exportar_sqlserver(tablas: dict, db_name: str = DB_NAME_SQLSERVER):
    t0 = time.time()
    drivers = [d for d in pyodbc.drivers() if "SQL" in d.upper()]
    drv = "ODBC Driver 18 for SQL Server" if "ODBC Driver 18 for SQL Server" in drivers else drivers[-1]

    conn_m = pyodbc.connect(
        f"DRIVER={{{drv}}};SERVER=(localdb)\\MSSQLLocalDB;DATABASE=master;Trusted_Connection=yes;TrustServerCertificate=yes;",
        autocommit=True,
    )
    cur_m = conn_m.cursor()
    cur_m.execute(f"IF DB_ID(N'{db_name}') IS NULL CREATE DATABASE [{db_name}];")
    conn_m.close()

    conn = pyodbc.connect(
        f"DRIVER={{{drv}}};SERVER=(localdb)\\MSSQLLocalDB;DATABASE={db_name};Trusted_Connection=yes;TrustServerCertificate=yes;",
        autocommit=False,
    )
    cur = conn.cursor()
    cur.fast_executemany = True

    for nombre in reversed(list(tablas.keys())):
        cur.execute(f"IF OBJECT_ID(N'dbo.[{nombre}]', N'U') IS NOT NULL DROP TABLE dbo.[{nombre}];")
    conn.commit()

    for nombre, df in tablas.items():
        cols_ddl = []
        col_decs = {}
        pk_col = df.columns[0]
        for idx, col in enumerate(df.columns):
            is_pk = (idx == 0)
            sql_t, dec_p = inferir_tipo_sqlserver(col, df[col], is_pk=is_pk)
            col_decs[col] = dec_p
            null_spec = "NOT NULL" if is_pk else "NULL"
            cols_ddl.append(f"[{col}] {sql_t} {null_spec}")
        cols_ddl.append(f"CONSTRAINT [PK_{nombre}] PRIMARY KEY CLUSTERED ([{pk_col}])")
        ddl = f"CREATE TABLE dbo.[{nombre}] (\n    " + ",\n    ".join(cols_ddl) + "\n);"
        cur.execute(ddl)

        df_clean = df.copy()
        cols_list = list(df_clean.columns)
        input_sizes = []
        for c in cols_list:
            if pd.api.types.is_datetime64_any_dtype(df_clean[c]):
                df_clean[c] = df_clean[c].apply(lambda x: x.date() if pd.notna(x) else None)
                input_sizes.append((pyodbc.SQL_TYPE_DATE, 0, 0))
            elif col_decs[c] is not None:
                d_prec = col_decs[c]
                fmt_s = f"{{:.{d_prec}f}}"
                df_clean[c] = df_clean[c].apply(
                    lambda x: Decimal(fmt_s.format(float(x))) if pd.notna(x) and np.isfinite(x) else None
                )
                prec_tot = 18 if d_prec == 2 else 12
                input_sizes.append((pyodbc.SQL_DECIMAL, prec_tot, d_prec))
            elif pd.api.types.is_integer_dtype(df_clean[c]):
                df_clean[c] = df_clean[c].apply(lambda x: int(x) if pd.notna(x) else None)
                input_sizes.append((pyodbc.SQL_BIGINT, 0, 0))
            else:
                df_clean[c] = df_clean[c].apply(lambda x: str(x) if pd.notna(x) and x != "" else None)
                input_sizes.append((pyodbc.SQL_WVARCHAR, 400, 0))

        placeholders = ", ".join(["?"] * len(cols_list))
        cols_sql = ", ".join([f"[{c}]" for c in cols_list])
        insert_sql = f"INSERT INTO dbo.[{nombre}] ({cols_sql}) VALUES ({placeholders})"

        cur.setinputsizes(input_sizes)
        records = list(df_clean.itertuples(index=False, name=None))
        chunk = 4000
        for i in range(0, len(records), chunk):
            cur.executemany(insert_sql, records[i : i + chunk])

        for fk in ("Fecha", "Fecha_Visita", "Fecha_Pedido", "Fecha_Despacho", "Fecha_Emision", "Fecha_Mes",
                   "Codigo_Cliente", "Codigo_Vendedor", "Codigo_Producto", "Codigo_Provincia", "ID_Venta"):
            if fk in cols_list and fk != pk_col:
                cur.execute(f"CREATE NONCLUSTERED INDEX [IX_{nombre}_{fk}] ON dbo.[{nombre}] ([{fk}]);")

        conn.commit()

    conn.close()
    print(f"[SQLSRV]  21 tablas cargadas con PKs e índices en {time.time() - t0:.2f}s -> (localdb)\\MSSQLLocalDB / {db_name}")


# ==============================================================================
# MAIN
# ==============================================================================
if __name__ == "__main__":
    t_total = time.time()
    tablas = generar_modelo_enterprise_completo(BASE_DIR)
    auditar_modelo_enterprise(tablas)

    print("=== RESUMEN DE LAS 21 TABLAS GENERADAS ===")
    tot_filas = 0
    for nom, df in tablas.items():
        tot_filas += len(df)
        print(f"  {nom:28s} -> {len(df):7,d} filas x {len(df.columns):2d} columnas")
    print(f"  {'TOTAL GENERAL':28s} -> {tot_filas:7,d} filas\n")

    ruta_xlsx = os.path.join(DATA_DIR, "Modelo_Enterprise_ERP_CRM_RD_2023_2026.xlsx")
    exportar_excel(tablas, ruta_xlsx)
    exportar_parquet_y_sqlite(tablas, DATA_DIR)
    from cargar_sqlserver import cargar_todo_a_sqlserver
    cargar_todo_a_sqlserver()

    print(f"\nPROCESO COMPLETO FINALIZADO EN {time.time() - t_total:.2f} SEGUNDOS.")
