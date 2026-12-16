# -*- coding: utf-8 -*-
r"""
Sincronizador Multi-Instancia SQL Server:
Carga las 21 tablas (rango 2023–2026), las 49 Foreign Keys, las 6 Vistas Ejecutivas
y otorga acceso db_owner al login 'JUANCITO' en TODAS las instancias activas:
  1. MSSQLSERVER (localhost / 10.0.0.15:1433 / cualquier IP activa de esta PC en red)
  2. (localdb)\MSSQLLocalDB (desarrollo local)
Además genera el backup oficial comprimido .bak en .backup\ERP_CRM_CONSUMO_RD_PRO.bak
para restaurar la misma copia exacta en cualquier otra PC física (ej. 192.168.2.22).
"""

import os
import re
import sys
import time

import numpy as np
import pandas as pd
import pyodbc

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
PARQUET_DIR = os.path.join(BASE_DIR, "data", "parquet")
SQL_DIR = os.path.join(BASE_DIR, "sql_server")
BACKUP_DIR = os.path.join(BASE_DIR, ".backup")
os.makedirs(BACKUP_DIR, exist_ok=True)

DB_NAME = "ERP_CRM_CONSUMO_RD_PRO"

ORDEN_TABLAS = [
    "Dim_Calendario", "Dim_Geografia_RD", "Dim_Supervisores", "Dim_Vendedores",
    "Dim_Choferes", "Dim_Flota_Vehiculos", "Dim_Clientes", "Dim_Productos",
    "Dim_Empleados_RRHH", "Dim_Campanas_Marketing",
    "Fact_Visitas_Preventa", "Fact_Pedidos", "Fact_Ventas", "Fact_Entregas_Logistica",
    "Fact_Produccion", "Fact_Gestion_Almacen", "Fact_Gestion_Cobros",
    "Fact_Metas_Comerciales", "Fact_Nomina_RRHH", "Fact_Marketing_Inversion",
    "Agg_Resumen_Inventario",
]


def inferir_tipo(col_name: str, series: pd.Series, is_pk: bool = False) -> tuple:
    if pd.api.types.is_datetime64_any_dtype(series):
        return "DATE", "date"
    if pd.api.types.is_integer_dtype(series):
        return "BIGINT", "int"
    if pd.api.types.is_float_dtype(series):
        if col_name.startswith(("Lat", "Lon")):
            return "DECIMAL(12,6)", "dec6"
        if any(k in col_name for k in ("Porcentaje", "Pct", "Tasa", "Ratio", "Comision_Pct")):
            return "DECIMAL(12,4)", "dec4"
        return "DECIMAL(18,2)", "dec2"
    max_len = int(series.dropna().astype(str).str.len().max()) if len(series.dropna()) else 20
    if is_pk or col_name.startswith(("ID_", "Codigo_", "eNCF", "RNC_")):
        n = max(24, min(80, max_len + 12))
        return f"NVARCHAR({n})", "str"
    n = max(40, min(400, max_len + 40))
    return f"NVARCHAR({n})", "str"


def ejecutar_archivo_sql(conn, path: str):
    with open(path, "r", encoding="utf-8") as f:
        sql_text = f.read()
    batches = re.split(r"^\s*GO\s*$", sql_text, flags=re.MULTILINE | re.IGNORECASE)
    cur = conn.cursor()
    for b in batches:
        stmt = b.strip()
        if not stmt:
            continue
        cur.execute(stmt)
        while cur.nextset():
            pass
    conn.commit()


def cargar_instancia(server_name: str, db_name: str = DB_NAME, generar_bak: bool = False):
    t0 = time.time()
    drivers = [d for d in pyodbc.drivers() if "SQL" in d.upper()]
    drv = "ODBC Driver 17 for SQL Server" if "ODBC Driver 17 for SQL Server" in drivers else drivers[-1]
    print(f"\n>>> Desplegando en [{server_name}] / {db_name} ({drv})...")

    conn_m = pyodbc.connect(
        f"DRIVER={{{drv}}};SERVER={server_name};DATABASE=master;Trusted_Connection=yes;TrustServerCertificate=yes;",
        autocommit=True,
    )
    conn_m.cursor().execute(f"IF DB_ID(N'{db_name}') IS NULL CREATE DATABASE [{db_name}];")
    conn_m.close()

    conn = pyodbc.connect(
        f"DRIVER={{{drv}}};SERVER={server_name};DATABASE={db_name};Trusted_Connection=yes;TrustServerCertificate=yes;",
        autocommit=False,
    )
    cur = conn.cursor()
    cur.fast_executemany = True

    # 1. Eliminar FKs previas si existían para recrear tablas limpiamente
    cur.execute("""
        DECLARE @sql NVARCHAR(MAX) = N'';
        SELECT @sql += N'ALTER TABLE ' + QUOTENAME(OBJECT_SCHEMA_NAME(parent_object_id)) + N'.' + QUOTENAME(OBJECT_NAME(parent_object_id))
                     + N' DROP CONSTRAINT ' + QUOTENAME(name) + N';' + CHAR(10)
        FROM sys.foreign_keys;
        IF LEN(@sql) > 0 EXEC sp_executesql @sql;
    """)
    for nombre in reversed(ORDEN_TABLAS):
        cur.execute(f"IF OBJECT_ID(N'dbo.[{nombre}]', N'U') IS NOT NULL DROP TABLE dbo.[{nombre}];")
    conn.commit()

    # 2. Crear y poblar las 21 tablas desde Parquet
    total_rows = 0
    for nombre in ORDEN_TABLAS:
        df = pd.read_parquet(os.path.join(PARQUET_DIR, f"{nombre}.parquet"))
        cols_ddl = []
        kinds = {}
        pk_col = df.columns[0]

        for idx, col in enumerate(df.columns):
            sql_t, kind = inferir_tipo(col, df[col], is_pk=(idx == 0))
            kinds[col] = kind
            cols_ddl.append(f"[{col}] {sql_t} {'NOT NULL' if idx == 0 else 'NULL'}")

        cols_ddl.append(f"CONSTRAINT [PK_{nombre}] PRIMARY KEY CLUSTERED ([{pk_col}])")
        cur.execute(f"CREATE TABLE dbo.[{nombre}] (\n    " + ",\n    ".join(cols_ddl) + "\n);")

        cols_list = list(df.columns)
        data_cols = []
        input_sizes = []
        for c in cols_list:
            k = kinds[c]
            if k == "date":
                data_cols.append([x.date() if pd.notna(x) else None for x in df[c]])
                input_sizes.append((pyodbc.SQL_TYPE_DATE, 0, 0))
            elif k == "int":
                data_cols.append([int(x) if pd.notna(x) else None for x in df[c]])
                input_sizes.append((pyodbc.SQL_BIGINT, 0, 0))
            elif k in ("dec2", "dec4", "dec6"):
                p = 2 if k == "dec2" else (4 if k == "dec4" else 6)
                fmt_s = f"{{:.{p}f}}"
                data_cols.append([fmt_s.format(float(x)) if pd.notna(x) and np.isfinite(x) else None for x in df[c]])
                input_sizes.append((pyodbc.SQL_WVARCHAR, 40, 0))
            else:
                data_cols.append([str(x) if pd.notna(x) and str(x) != "" else None for x in df[c]])
                input_sizes.append((pyodbc.SQL_WVARCHAR, 400, 0))

        records = list(zip(*data_cols))
        placeholders = ", ".join(["?"] * len(cols_list))
        cols_sql = ", ".join([f"[{c}]" for c in cols_list])
        insert_sql = f"INSERT INTO dbo.[{nombre}] ({cols_sql}) VALUES ({placeholders})"

        cur.setinputsizes(input_sizes)
        chunk = 4000
        for i in range(0, len(records), chunk):
            cur.executemany(insert_sql, records[i : i + chunk])

        for fk in ("Fecha", "Fecha_Visita", "Fecha_Pedido", "Fecha_Despacho", "Fecha_Emision", "Fecha_Mes",
                   "Codigo_Cliente", "Codigo_Vendedor", "Codigo_Producto", "Codigo_Provincia", "ID_Venta"):
            if fk in cols_list and fk != pk_col:
                cur.execute(f"CREATE NONCLUSTERED INDEX [IX_{nombre}_{fk}] ON dbo.[{nombre}] ([{fk}]);")

        conn.commit()
        total_rows += len(records)

    # 3. Aplicar 49 Foreign Keys y 6 Vistas Analíticas
    fk_sql = os.path.join(SQL_DIR, "01_Relaciones_FK_y_Diagrama_SSMS.sql")
    vw_sql = os.path.join(SQL_DIR, "02_Vistas_Analiticas_ERP_CRM_RD.sql")
    if os.path.exists(fk_sql):
        ejecutar_archivo_sql(conn, fk_sql)
    if os.path.exists(vw_sql):
        ejecutar_archivo_sql(conn, vw_sql)

    # 4. Otorgar rol db_owner al login SQL 'JUANCITO' si existe en el servidor
    cur.execute("""
        IF EXISTS (SELECT 1 FROM sys.server_principals WHERE name = N'JUANCITO')
        BEGIN
            IF NOT EXISTS (SELECT 1 FROM sys.database_principals WHERE name = N'JUANCITO')
                CREATE USER [JUANCITO] FOR LOGIN [JUANCITO];
            ALTER ROLE [db_owner] ADD MEMBER [JUANCITO];
        END
    """)
    conn.commit()

    # 5. Validar conteos
    cur.execute("SELECT COUNT(*) FROM sys.tables WHERE name NOT LIKE 'sysdiagrams%'")
    n_tab = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM sys.foreign_keys WHERE is_disabled = 0")
    n_fk = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM sys.views")
    n_vw = cur.fetchone()[0]
    conn.close()

    print(f"[OK] {server_name} -> {n_tab} tablas ({total_rows:,} filas) | {n_fk} FKs | {n_vw} Vistas | Login JUANCITO=db_owner ({time.time() - t0:.2f}s)")

    # 6. Backup oficial .bak (opcional desde instancia principal)
    if generar_bak:
        bak_path = os.path.join(BACKUP_DIR, f"{db_name}.bak")
        try:
            conn_b = pyodbc.connect(
                f"DRIVER={{{drv}}};SERVER={server_name};DATABASE=master;Trusted_Connection=yes;TrustServerCertificate=yes;",
                autocommit=True,
            )
            # Usar carpeta pública o .backup si el servicio MSSQLSERVER tiene permisos
            try:
                conn_b.cursor().execute(
                    f"BACKUP DATABASE [{db_name}] TO DISK = N'{bak_path}' WITH INIT, FORMAT, COMPRESSION, STATS = 25;"
                )
                mb = os.path.getsize(bak_path) / (1024 * 1024)
                print(f"[BACKUP OK] {bak_path} ({mb:.2f} MB comprimido)")
            except Exception as eb:
                # Fallback: respaldar en carpeta default Backup de SQL Server y copiar a .backup
                cur_b = conn_b.cursor()
                cur_b.execute("DECLARE @d NVARCHAR(4000); EXEC master.dbo.xp_instance_regread N'HKEY_LOCAL_MACHINE', N'Software\\Microsoft\\MSSQLServer\\MSSQLServer', N'BackupDirectory', @d OUTPUT; SELECT @d;")
                def_dir = cur_b.fetchone()[0]
                tmp_bak = os.path.join(def_dir, f"{db_name}.bak")
                cur_b.execute(
                    f"BACKUP DATABASE [{db_name}] TO DISK = N'{tmp_bak}' WITH INIT, FORMAT, COMPRESSION;"
                )
                import shutil
                shutil.copy2(tmp_bak, bak_path)
                mb = os.path.getsize(bak_path) / (1024 * 1024)
                print(f"[BACKUP OK] {bak_path} ({mb:.2f} MB comprimido, copiado desde {tmp_bak})")
            conn_b.close()
        except Exception as e:
            print(f"[BACKUP WARN] No se pudo generar .bak automático: {e}")


def cargar_todo_a_sqlserver():
    """Sincroniza ambas instancias activas: MSSQLSERVER (Red TCP 1433) + LocalDB."""
    cargar_instancia("localhost", DB_NAME, generar_bak=True)
    cargar_instancia(r"(localdb)\MSSQLLocalDB", DB_NAME, generar_bak=False)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Permite pasar una IP/Servidor específico: python cargar_sqlserver.py 192.168.2.22
        cargar_instancia(sys.argv[1], DB_NAME, generar_bak=False)
    else:
        cargar_todo_a_sqlserver()
