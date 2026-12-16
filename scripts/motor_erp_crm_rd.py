# -*- coding: utf-8 -*-
"""
Módulo 2: Motor Transaccional Enterprise ERP + CRM + Supply Chain + Logística GPS +
Producción + Nómina RRHH RD + Marketing (2023-01-01 a 2026-06-30).
"""

import os
import math
import time
import random
from datetime import datetime, timedelta
from collections import deque, defaultdict

import numpy as np
import pandas as pd

from maestros_rd import (
    CEDIS_LAT,
    CEDIS_LON,
    PROVINCIAS_RD,
    PROV_MAP,
    CATALOGO_50_PRODUCTOS,
    distancia_haversine_km,
    cargar_perfiles_randomuser,
    construir_dim_geografia,
    construir_flota_82,
    construir_personal_y_rrhh,
    construir_clientes_5000,
    construir_campanas_marketing,
)

SEED = 2026
FECHA_INICIO = datetime(2023, 1, 1)
FECHA_FIN = datetime(2026, 6, 30)
FECHA_CORTE = datetime(2026, 6, 30)
TARGET_LINEAS_PEDIDO = 30250  # Escala 42 meses con 100% cobertura clientes y cumplimiento 85%-110%

FERIADOS_RD = {
    (1, 1), (1, 6), (1, 21), (1, 26), (2, 27), (5, 1),
    (8, 16), (9, 24), (11, 6), (12, 25),
}


def clasificar_perecedero(vida_util: int) -> str:
    if vida_util <= 15:
        return "Ultra-Perecedero (<=15d)"
    elif vida_util <= 60:
        return "Perecedero (16-60d)"
    return "Larga Vida (>60d)"


def clasificar_fiscal_dgii(tasa: float) -> str:
    if tasa == 0.0:
        return "Exento (0% - Canasta Básica)"
    elif abs(tasa - 0.16) < 1e-6:
        return "Tasa Reducida (16%)"
    return "Tasa General (18%)"


def clasificar_stock(unidades: int, stock_min: int, stock_max: int) -> str:
    if unidades <= 0:
        return "Agotado"
    elif unidades <= stock_min:
        return "Stock Crítico / Reorden"
    elif unidades <= int(stock_min * 1.45):
        return "Stock Bajo"
    elif unidades > int(stock_max * 1.15):
        return "Sobre-Stock"
    return "Stock Óptimo"


def factor_estacional_fecha(dt: datetime) -> float:
    f_anio = {2023: 0.88, 2024: 1.00, 2025: 1.15, 2026: 1.28}.get(dt.year, 1.28)
    estacional_mes = {
        1: 0.96, 2: 0.87, 3: 1.05, 4: 1.08, 5: 1.03, 6: 1.00,
        7: 1.08, 8: 1.04, 9: 0.91, 10: 0.98, 11: 1.22, 12: 1.40,
    }[dt.month]
    f_quincena = 1.25 if (dt.day in (1, 14, 15, 16, 17, 28, 29, 30, 31)) else 0.94
    f_dia = {0: 0.96, 1: 1.00, 2: 1.02, 3: 1.06, 4: 1.16, 5: 1.15, 6: 0.58}[dt.weekday()]
    return f_anio * estacional_mes * f_quincena * f_dia


def factor_inflacion_precio(dt: datetime, categoria: str) -> float:
    meses = (dt.year - 2024) * 12 + (dt.month - 1)
    base = 1.0 + meses * 0.0032
    if categoria in ("Frutas y Vegetales", "Carnes y Embutidos"):
        return base * (1.0 + 0.04 * math.sin((dt.month - 1) * math.pi / 6.0))
    return base


def desplazar_gps(lat: float, lon: float, dist_metros: float, rng: random.Random) -> tuple:
    """Desplaza una coordenada GPS exactamente dist_metros en ángulo aleatorio."""
    ang = rng.uniform(0, 2 * math.pi)
    dlat = (dist_metros * math.cos(ang)) / 111320.0
    dlon = (dist_metros * math.sin(ang)) / (111320.0 * max(0.2, math.cos(math.radians(lat))))
    return round(lat + dlat, 6), round(lon + dlon, 6)


def calcular_isr_mensual_rd(base_imponible: float) -> float:
    """Escala anual oficial DGII República Dominicana convertida a mensual (exento <= RD$ 34,685/mes)."""
    anual = base_imponible * 12.0
    if anual <= 416220.0:
        return 0.0
    elif anual <= 624329.0:
        isr_a = (anual - 416220.0) * 0.15
    elif anual <= 867123.0:
        isr_a = 31216.0 + (anual - 624329.0) * 0.20
    else:
        isr_a = 79776.0 + (anual - 867123.0) * 0.25
    return round(isr_a / 12.0, 2)


def construir_dim_calendario(f_ini: datetime, f_fin: datetime) -> pd.DataFrame:
    fechas = pd.date_range(start=f_ini, end=f_fin, freq="D")
    meses_es = {
        1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril", 5: "Mayo", 6: "Junio",
        7: "Julio", 8: "Agosto", 9: "Septiembre", 10: "Octubre", 11: "Noviembre", 12: "Diciembre",
    }
    meses_c = {
        1: "Ene", 2: "Feb", 3: "Mar", 4: "Abr", 5: "May", 6: "Jun",
        7: "Jul", 8: "Ago", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic",
    }
    dias_es = {
        0: "Lunes", 1: "Martes", 2: "Miércoles", 3: "Jueves",
        4: "Viernes", 5: "Sábado", 6: "Domingo",
    }

    def temporada(m: int) -> str:
        if m in (11, 12):
            return "Alta (Navidad / Black Friday)"
        elif m in (3, 4, 7):
            return "Media-Alta (Semana Santa / Verano)"
        elif m in (2, 9):
            return "Baja (Valle Estacional)"
        return "Regular"

    df = pd.DataFrame({"Fecha": fechas})
    df["Anio"] = df["Fecha"].dt.year
    df["Semestre"] = np.where(df["Fecha"].dt.month <= 6, "S1", "S2")
    df["Trimestre"] = "Q" + df["Fecha"].dt.quarter.astype(str)
    df["Anio_Trimestre"] = df["Anio"].astype(str) + "-" + df["Trimestre"]
    df["Mes_Num"] = df["Fecha"].dt.month
    df["Mes_Nombre"] = df["Mes_Num"].map(meses_es)
    df["Mes_Corto"] = df["Mes_Num"].map(meses_c)
    df["Anio_Mes"] = df["Fecha"].dt.strftime("%Y-%m")
    df["Anio_Mes_Orden"] = df["Anio"] * 100 + df["Mes_Num"]
    df["Fecha_Mes"] = df["Fecha"].values.astype("datetime64[M]")
    df["Semana_Anio"] = df["Fecha"].dt.isocalendar().week.astype(int)
    df["Dia_Mes"] = df["Fecha"].dt.day
    df["Dia_Semana_Num"] = df["Fecha"].dt.day_of_week + 1
    df["Dia_Semana"] = df["Fecha"].dt.day_of_week.map(dias_es)
    df["Es_Fin_Semana"] = np.where(df["Dia_Semana_Num"].isin([6, 7]), "Sí", "No")
    df["Es_Quincena"] = np.where(df["Dia_Mes"].isin([1, 14, 15, 16, 17, 28, 29, 30, 31]), "Sí", "No")
    df["Es_Feriado_RD"] = [
        "Sí" if (m, d) in FERIADOS_RD else "No"
        for m, d in zip(df["Mes_Num"], df["Dia_Mes"])
    ]
    df["Temporada"] = df["Mes_Num"].map(temporada)
    return df


def generar_modelo_enterprise_completo(base_dir: str) -> dict:
    t0 = time.time()
    rng = random.Random(SEED)
    np.random.seed(SEED)

    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    ru_cache = os.path.join(data_dir, "randomuser_cache.json")

    print("1/6 Cargando perfiles RandomUser API y construyendo Dimensiones Maestras RD...")
    perfiles_ru = cargar_perfiles_randomuser(ru_cache, total=120)

    df_dim_cal = construir_dim_calendario(FECHA_INICIO, FECHA_FIN)
    df_dim_geo = construir_dim_geografia()
    df_dim_flota = construir_flota_82(rng)
    df_dim_sup, df_dim_ven_full, df_dim_cho_full, df_dim_emp = construir_personal_y_rrhh(perfiles_ru, rng)
    df_dim_cli_full = construir_clientes_5000(df_dim_ven_full, rng)
    df_dim_camp = construir_campanas_marketing()

    # Mapas rápidos en RAM
    ven_dict = df_dim_ven_full.set_index("Codigo_Vendedor").to_dict("index")
    cli_records = df_dim_cli_full.to_dict("records")
    cli_by_ven = defaultdict(list)
    for c in cli_records:
        cli_by_ven[c["Codigo_Vendedor"]].append(c)

    cho_by_region = defaultdict(list)
    for _, ch in df_dim_cho_full.iterrows():
        cho_by_region[ch["Macro_Region_Asignada"]].append(ch.to_dict())

    flota_map = df_dim_flota.set_index("Codigo_Vehiculo").to_dict("index")
    geo_map = df_dim_geo.set_index("Codigo_Provincia").to_dict("index")

    # --------------------------------------------------------------------------
    # PLANIFICACIÓN DE DEMANDA Y STOCK POR PRODUCTO (50 SKUs)
    # --------------------------------------------------------------------------
    n_dias = (FECHA_FIN - FECHA_INICIO).days + 1
    todos_dias = [FECHA_INICIO + timedelta(days=i) for i in range(n_dias)]
    pesos_dias = np.array([factor_estacional_fecha(d) for d in todos_dias], dtype=float)
    pesos_dias /= pesos_dias.sum()

    pesos_prod = np.array([p[9] for p in CATALOGO_50_PRODUCTOS], dtype=float)
    prob_prod = pesos_prod / pesos_prod.sum()

    demanda_diaria_prod = {}
    stock_min_map = {}
    stock_max_map = {}
    cobertura_dias = {}

    lineas_dia_prom = TARGET_LINEAS_PEDIDO / n_dias
    uds_prom_linea = 620.0  # Escala real distribuidora nacional (~RD$ 55M/mes para 115 empleados y 82 vehículos)

    for idx_p, p in enumerate(CATALOGO_50_PRODUCTOS):
        cod, _, _, vida_u, _, _, _, _, rot_abc, _, _, _ = p
        dem_d = max(1.8, lineas_dia_prom * prob_prod[idx_p] * uds_prom_linea)
        demanda_diaria_prod[cod] = dem_d

        if vida_u <= 15:
            d_min, d_cob, d_max = max(2.0, vida_u * 0.22), max(3.5, vida_u * 0.62), max(5.5, vida_u * 0.85)
        elif vida_u <= 60:
            d_min, d_cob, d_max = min(6.5, vida_u * 0.22), min(18.0, vida_u * 0.52), min(26.0, vida_u * 0.78)
        else:
            # Productos de rotación C (lenta) tienen cobertura mayor y rotan lento
            if rot_abc == "C - Lenta":
                d_min, d_cob, d_max = 14.0, 42.0, 65.0
            else:
                d_min, d_cob, d_max = 10.0, 28.0, 45.0

        stock_min_map[cod] = max(15, int(round(dem_d * d_min / 5.0) * 5))
        stock_max_map[cod] = max(stock_min_map[cod] * 2, int(round(dem_d * d_max / 5.0) * 5))
        cobertura_dias[cod] = d_cob

    df_dim_prod = pd.DataFrame([
        {
            "Codigo_Producto": p[0],
            "Producto": p[1],
            "Categoria": p[2],
            "Clasificacion_Perecedero": clasificar_perecedero(p[3]),
            "Vida_Util_Dias": p[3],
            "Rotacion_ABC": p[8],
            "Peso_Unitario_Kg": p[7],
            "Precio_Compra_Base": p[4],
            "Precio_Venta_Base": p[5],
            "Margen_Unitario_Base": round(p[5] - p[4], 2),
            "Porcentaje_Margen_Base": round((p[5] - p[4]) / p[5], 4),
            "Tasa_ITBIS": p[6],
            "Categoria_Fiscal_DGII": clasificar_fiscal_dgii(p[6]),
            "Stock_Minimo": stock_min_map[p[0]],
            "Stock_Maximo": stock_max_map[p[0]],
            "Tipo_Abastecimiento": p[10],
            "Proveedor_Planta": p[11],
        }
        for p in CATALOGO_50_PRODUCTOS
    ])

    # --------------------------------------------------------------------------
    # 2/6 MOTOR DE PRODUCCIÓN Y ABASTECIMIENTO (FACT_PRODUCCION)
    # --------------------------------------------------------------------------
    print("2/6 Generando Fact_Produccion (Órdenes de planta y cuellos de botella)...")
    meses_rango = pd.date_range(start=FECHA_INICIO, end=FECHA_FIN, freq="MS")
    prod_rows = []
    deficit_mes_sku = {}  # (Anio_Mes, Codigo_Producto) -> factor cumplimiento producción
    ord_p_counter = 1

    motivos_parada = [
        "Operación Normal", "Mantenimiento Preventivo", "Falla Mecánica de Línea",
        "Falta de Materia Prima / Empaque", "Sobredemanda Estacional", "Interrupción Eléctrica",
    ]

    for m_dt in meses_rango:
        ym = m_dt.strftime("%Y-%m")
        for p in CATALOGO_50_PRODUCTOS:
            cod, _, cat, _, p_comp, _, _, _, _, _, tipo_ab, planta = p
            # Generamos 1 orden mensual por producto (42 meses x 50 SKUs = 2,100 órdenes)
            f_ord = min(FECHA_CORTE, m_dt.to_pydatetime() + timedelta(days=rng.randint(1, 20)))
            dem_mes = int(round(demanda_diaria_prod[cod] * 30.4 * factor_estacional_fecha(f_ord) ** 0.3))
            cant_plan = max(60, int(round(dem_mes * rng.uniform(0.95, 1.12))))

            # En ~18% de órdenes hay cuello de botella real (cumplimiento 72%-92%)
            if rng.random() < 0.18:
                cumpl = rng.uniform(0.74, 0.92)
                hrs_parada = round(rng.uniform(2.5, 14.0), 1)
                motivo = rng.choice(motivos_parada[2:])
            else:
                cumpl = rng.uniform(0.96, 1.05)
                hrs_parada = round(rng.uniform(0.0, 1.5), 1)
                motivo = rng.choice(motivos_parada[:2])

            cant_prod = int(round(cant_plan * cumpl))
            merma_planta = int(round(cant_prod * rng.uniform(0.005, 0.025))) if tipo_ab == "Producción Propia" else 0
            costo_u = round(p_comp * factor_inflacion_precio(f_ord, cat), 2)

            deficit_mes_sku[(ym, cod)] = cumpl
            prod_rows.append({
                "ID_Orden_Prod": f"PRD-{ord_p_counter:06d}",
                "Fecha_Orden": f_ord,
                "Fecha_Mes": m_dt.to_pydatetime(),
                "Codigo_Producto": cod,
                "Tipo_Abastecimiento": tipo_ab,
                "Planta_Proveedor": planta,
                "Cantidad_Planificada": cant_plan,
                "Cantidad_Producida": cant_prod,
                "Merma_Planta_Unidades": merma_planta,
                "Cumplimiento_Plan_Pct": round(cant_prod / max(1, cant_plan), 4),
                "Horas_Parada_Maquina": hrs_parada,
                "Costo_Produccion_RD": round(cant_prod * costo_u, 2),
                "Motivo_Incumplimiento": motivo,
            })
            ord_p_counter += 1

    df_fact_produccion = pd.DataFrame(prod_rows)

    # --------------------------------------------------------------------------
    # 3/6 INVENTARIO INICIAL FEFO (50 SKUs)
    # --------------------------------------------------------------------------
    print("3/6 Simulando Visitas Preventa GPS, Pedidos (85%-110%), Facturación e-CF, Almacén FEFO y Entregas GPS...")
    inventario_lotes = {}
    stock_total_prod = {}
    lote_counter = 1
    mov_counter = 1
    registros_almacen = []

    for p in CATALOGO_50_PRODUCTOS:
        cod, _, _, vida_u, p_comp, _, _, _, _, _, _, _ = p
        d_antes = rng.randint(1, max(2, min(6, vida_u // 3)))
        f_ent = FECHA_INICIO
        f_ven = f_ent + timedelta(days=max(2, vida_u - d_antes))
        st_ini = max(stock_min_map[cod], int(round(demanda_diaria_prod[cod] * cobertura_dias[cod] * rng.uniform(0.85, 1.05))))
        l_id = f"LOT-{lote_counter:06d}"
        lote_counter += 1
        inventario_lotes[cod] = deque([[l_id, f_ent, f_ven, st_ini, p_comp]])
        stock_total_prod[cod] = st_ini

        registros_almacen.append({
            "ID_Movimiento": f"MOV-{mov_counter:06d}",
            "Fecha_Movimiento": f_ent,
            "Tipo_Movimiento": "Entrada Inicial",
            "Referencia_Doc": "INV-INICIAL-2023",
            "Codigo_Producto": cod,
            "Lote": l_id,
            "Fecha_Entrada": f_ent,
            "Fecha_Salida": pd.NaT,
            "Fecha_Vencimiento": f_ven,
            "Dias_En_Almacen": 0,
            "Dias_Para_Vencer": (f_ven - f_ent).days,
            "Estatus_Producto": "Buen Estado",
            "Cantidad_Entrada": st_ini,
            "Cantidad_Salida": 0,
            "Saldo_Stock_Lote": st_ini,
            "Inventario_Total_SKU": st_ini,
            "Status_Stock_SKU": clasificar_stock(st_ini, stock_min_map[cod], stock_max_map[cod]),
            "Costo_Unitario": round(p_comp, 2),
            "Costo_Movimiento": round(st_ini * p_comp, 2),
            "Costo_Inventario_SKU": round(st_ini * p_comp, 2),
            "Observacion": "Carga inicial CEDIS",
        })
        mov_counter += 1

    skus_critico_cierre = {"PROD-001", "PROD-008", "PROD-014", "PROD-023", "PROD-037"}
    skus_bajo_cierre = {"PROD-004", "PROD-010", "PROD-018", "PROD-026", "PROD-033", "PROD-046"}
    skus_agotado_cierre = {"PROD-019", "PROD-022"}

    def depurar_vencidos_sku(cod_p: str, fecha_act: datetime):
        nonlocal mov_counter
        cola = inventario_lotes[cod_p]
        while cola and cola[0][2] < fecha_act:
            l_id, f_ent, f_ven, cant_r, c_u = cola.popleft()
            if cant_r > 0:
                stock_total_prod[cod_p] -= cant_r
                f_baja = min(FECHA_CORTE, f_ven + timedelta(days=1))
                registros_almacen.append({
                    "ID_Movimiento": f"MOV-{mov_counter:06d}",
                    "Fecha_Movimiento": f_baja,
                    "Tipo_Movimiento": "Baja por Vencimiento",
                    "Referencia_Doc": f"MERMA-{l_id}",
                    "Codigo_Producto": cod_p,
                    "Lote": l_id,
                    "Fecha_Entrada": f_ent,
                    "Fecha_Salida": f_baja,
                    "Fecha_Vencimiento": f_ven,
                    "Dias_En_Almacen": max(0, (f_baja - f_ent).days),
                    "Dias_Para_Vencer": (f_ven - f_baja).days,
                    "Estatus_Producto": "Vencido",
                    "Cantidad_Entrada": 0,
                    "Cantidad_Salida": cant_r,
                    "Saldo_Stock_Lote": 0,
                    "Inventario_Total_SKU": stock_total_prod[cod_p],
                    "Status_Stock_SKU": clasificar_stock(stock_total_prod[cod_p], stock_min_map[cod_p], stock_max_map[cod_p]),
                    "Costo_Unitario": round(c_u, 2),
                    "Costo_Movimiento": round(cant_r * c_u, 2),
                    "Costo_Inventario_SKU": round(stock_total_prod[cod_p] * c_u, 2),
                    "Observacion": "Merma vencimiento FEFO",
                })
                mov_counter += 1

    def reponer_si_necesario(cod_p: str, fecha_act: datetime, cant_req: int, costo_act: float, vida_u: int, tipo_ab: str):
        nonlocal lote_counter, mov_counter
        dias_cierre = (FECHA_CORTE - fecha_act).days

        if dias_cierre <= 18 and cod_p in skus_agotado_cierre:
            if stock_total_prod[cod_p] >= cant_req:
                return
            cant_c = cant_req  # Queda exacto en 0 al cierre
        elif dias_cierre <= 16 and cod_p in skus_critico_cierre:
            if stock_total_prod[cod_p] >= cant_req:
                return
            cant_c = max(cant_req + 4, int(stock_min_map[cod_p] * 0.7))
        elif dias_cierre <= 10 and cod_p in skus_bajo_cierre and stock_total_prod[cod_p] >= cant_req:
            return
        else:
            if stock_total_prod[cod_p] >= cant_req and stock_total_prod[cod_p] > stock_min_map[cod_p]:
                return
            ruido = rng.uniform(0.92, 1.14)
            if vida_u <= 30 and rng.random() < 0.09:
                ruido = rng.uniform(1.22, 1.38)
            sug = int(round(demanda_diaria_prod[cod_p] * cobertura_dias[cod_p] * ruido))
            cant_c = max(cant_req + int(stock_min_map[cod_p] * 0.45), sug)
            cant_c = min(cant_c, int(stock_max_map[cod_p] * 1.15))

        f_ent = fecha_act
        f_ven = f_ent + timedelta(days=vida_u)
        l_id = f"LOT-{lote_counter:06d}"
        lote_counter += 1
        inventario_lotes[cod_p].append([l_id, f_ent, f_ven, cant_c, costo_act])
        stock_total_prod[cod_p] += cant_c
        tipo_mov = "Entrada Producción" if tipo_ab == "Producción Propia" else "Entrada Compra"

        registros_almacen.append({
            "ID_Movimiento": f"MOV-{mov_counter:06d}",
            "Fecha_Movimiento": f_ent,
            "Tipo_Movimiento": tipo_mov,
            "Referencia_Doc": f"ABAST-{lote_counter:06d}",
            "Codigo_Producto": cod_p,
            "Lote": l_id,
            "Fecha_Entrada": f_ent,
            "Fecha_Salida": pd.NaT,
            "Fecha_Vencimiento": f_ven,
            "Dias_En_Almacen": 0,
            "Dias_Para_Vencer": vida_u,
            "Estatus_Producto": "Buen Estado",
            "Cantidad_Entrada": cant_c,
            "Cantidad_Salida": 0,
            "Saldo_Stock_Lote": cant_c,
            "Inventario_Total_SKU": stock_total_prod[cod_p],
            "Status_Stock_SKU": clasificar_stock(stock_total_prod[cod_p], stock_min_map[cod_p], stock_max_map[cod_p]),
            "Costo_Unitario": round(costo_act, 2),
            "Costo_Movimiento": round(cant_c * costo_act, 2),
            "Costo_Inventario_SKU": round(stock_total_prod[cod_p] * costo_act, 2),
            "Observacion": "Reposición FEFO CEDIS",
        })
        mov_counter += 1

    # --------------------------------------------------------------------------
    # GENERACIÓN DE PEDIDOS (~12,500 PEDIDOS -> COBERTURA 100% DE LOS 5,000 CLIENTES)
    # --------------------------------------------------------------------------
    n_pedidos_cab = 12500
    fechas_ped_idx = np.random.choice(n_dias, size=n_pedidos_cab, p=pesos_dias)
    fechas_pedidos = sorted([todos_dias[i] for i in fechas_ped_idx])

    # Pesos de selección de cliente (ponderado por tipo de negocio / Pareto + concentración en Gran SD)
    pesos_cli = np.array([
        c["_Peso_Ticket"] * (1.28 if c["Macro_Region"] == "Gran Santo Domingo" else 0.92)
        for c in cli_records
    ], dtype=float)
    prob_cli = pesos_cli / pesos_cli.sum()
    # Garantizamos al menos 1 pedido por cada uno de los 5,000 clientes (0 clientes sin ventas/visitas)
    base_todos_cli = np.arange(len(cli_records))
    extra_pareto_cli = np.random.choice(len(cli_records), size=n_pedidos_cab - len(cli_records), p=prob_cli)
    cli_idx_pedidos = np.concatenate([base_todos_cli, extra_pareto_cli])
    np.random.shuffle(cli_idx_pedidos)
    cliente_ya_facturado = set()

    # Campañas activas por fecha
    camp_list = df_dim_camp.to_dict("records")

    def obtener_campana_activa(dt: datetime) -> str:
        activas = [c["Codigo_Campana"] for c in camp_list if c["Fecha_Inicio"] <= dt <= c["Fecha_Fin"]]
        if activas and rng.random() < 0.38:
            return rng.choice(activas)
        return "SIN-CAMPANA"

    # Contadores oficiales DGII e-CF (13 caracteres exactos: E + Tipo2 + Secuencial10)
    encf_seq = {"E31": 1, "E32": 1, "E34": 1, "E44": 1, "E45": 1}

    def emitir_encf(tipo: str, fecha_fac: datetime) -> tuple:
        num = encf_seq[tipo]
        encf_seq[tipo] += 1
        code = f"{tipo}{num:010d}"
        vigencia = (
            datetime(2024, 12, 31) if fecha_fac.year == 2023
            else (datetime(2025, 12, 31) if fecha_fac.year <= 2025 else datetime(2026, 12, 31))
        )
        return code, vigencia

    # Banda mensual / vendedor para cumplimiento Pedido -> Facturación (85% a 110% dinámico real)
    banda_cumpl_mes = {
        m.strftime("%Y-%m"): rng.uniform(0.85, 1.095) for m in meses_rango
    }
    banda_cumpl_ven = {
        v: rng.uniform(0.86, 1.095) for v in ven_dict.keys()
    }

    registros_visitas = []
    registros_pedidos = []
    registros_ventas = []
    registros_entregas = []
    registros_cobros = []

    vis_counter = 1
    ped_lin_counter = 1
    fac_counter = 1
    fac_lin_counter = 1
    ent_counter = 1
    cob_counter = 1

    motivos_no_pedido = [
        "Cliente con inventario suficiente",
        "Negocio cerrado al momento de la visita",
        "Encargado de compras ausente",
        "Esperando cobro / liquidez quincena",
        "Compró oferta temporal de competencia",
        "Solo visita de seguimiento / cobro",
    ]

    # 3A. Procesamos cada Pedido Preventa (con su Visita GPS previa)
    for p_num, (fecha_ped, c_i) in enumerate(zip(fechas_pedidos, cli_idx_pedidos), start=1):
        cli = cli_records[c_i]
        cod_cli = cli["Codigo_Cliente"]
        cod_ven = cli["Codigo_Vendedor"]
        ven = ven_dict[cod_ven]
        cod_prov = cli["Codigo_Provincia"]
        macro_reg = cli["Macro_Region"]
        tipo_neg = cli["Tipo_Negocio"]
        lat_c, lon_c = cli["Latitud"], cli["Longitud"]
        riesgo_mora = cli["_Riesgo_Mora"]
        metodos_pago = [m.strip() for m in cli["Metodos_Pago_Habilitados"].split(",")]

        # --- VISITA PREVENTA CON GPS HAVERSINE ---
        id_visita = f"VIS-{vis_counter:06d}"
        vis_counter += 1
        r_gps = rng.random()
        disc_gps = ven["_Disciplina_GPS"]
        if r_gps < disc_gps * 0.86:
            dist_m = rng.uniform(4.0, 140.0)
            canal_gest = "Visita Presencial Verificada"
        elif r_gps < disc_gps:
            dist_m = rng.uniform(160.0, 880.0)
            canal_gest = "Visita en Cercanía / Zona"
        else:
            dist_m = rng.uniform(1250.0, 12500.0)
            canal_gest = "Gestión Remota / Llamada"

        lat_v, lon_v = desplazar_gps(lat_c, lon_c, dist_m, rng)
        dist_calc_km = distancia_haversine_km(lat_c, lon_c, lat_v, lon_v)
        dist_calc_m = round(dist_calc_km * 1000.0, 1)

        plan_rutero = "Sí" if rng.random() < 0.84 else "No"
        dur_min = rng.randint(8, 28) if canal_gest != "Gestión Remota / Llamada" else rng.randint(3, 10)

        registros_visitas.append({
            "ID_Visita": id_visita,
            "Fecha_Visita": fecha_ped,
            "Codigo_Vendedor": cod_ven,
            "Codigo_Supervisor": ven["Codigo_Supervisor"],
            "Codigo_Cliente": cod_cli,
            "Codigo_Provincia": cod_prov,
            "Planificada_En_Rutero": plan_rutero,
            "Lat_Visita": lat_v,
            "Lon_Visita": lon_v,
            "Distancia_GPS_Metros": dist_calc_m,
            "Distancia_GPS_Km": round(dist_calc_km, 3),
            "Canal_Gestion": canal_gest,
            "Duracion_Minutos": dur_min,
            "Genero_Pedido": "Sí",
            "Motivo_No_Pedido": "N/A - Generó Pedido",
        })

        # --- LÍNEAS DEL PEDIDO (1 a 4 SKUs) ---
        id_pedido = f"PED-{p_num:06d}"
        cod_camp = obtener_campana_activa(fecha_ped)
        n_lineas_ped = rng.choices([1, 2, 3, 4], weights=[0.20, 0.35, 0.28, 0.17], k=1)[0]
        prods_idx = np.random.choice(len(CATALOGO_50_PRODUCTOS), size=n_lineas_ped, replace=False, p=prob_prod)

        # Descuento comercial por segmento / campaña
        if tipo_neg in ("Cadena de Supermercados", "Casa Distribuidora Mayorista"):
            pct_desc = round(rng.uniform(0.05, 0.09), 4)
        elif tipo_neg in ("Distribuidora", "Almacén de Provisiones", "Supermercado Independiente"):
            pct_desc = round(rng.uniform(0.03, 0.06), 4)
        elif tipo_neg in ("Minimarket / Bodega", "HORECA (Hotel / Restaurante)"):
            pct_desc = round(rng.uniform(0.01, 0.035), 4)
        else:
            pct_desc = round(rng.choice([0.0, 0.0, 0.01, 0.02]), 4)
        if cod_camp != "SIN-CAMPANA":
            pct_desc = round(min(0.12, pct_desc + 0.015), 4)

        ym = fecha_ped.strftime("%Y-%m")
        objetivo_cumpl = banda_cumpl_mes[ym] * 0.5 + banda_cumpl_ven[cod_ven] * 0.5

        # Fecha de facturación (mismo día o +1 día hábil, acotada a FECHA_CORTE)
        fecha_fac = min(FECHA_CORTE, fecha_ped + timedelta(days=rng.choices([0, 1], weights=[0.72, 0.28], k=1)[0]))
        tipo_pago = rng.choice(metodos_pago)

        # Preparar líneas facturables de este pedido
        lineas_facturables = []
        primer_pedido_cli = cod_cli not in cliente_ya_facturado
        bloqueo_credito_pedido = (not primer_pedido_cli) and (cli["Limite_Credito_RD"] > 0 and riesgo_mora >= 1.2 and rng.random() < 0.025)

        for p_i in prods_idx:
            p_info = CATALOGO_50_PRODUCTOS[p_i]
            cod_prod, _, cat, vida_u, p_comp_b, p_vent_b, tasa_itbis, peso_kg, rot_abc, _, tipo_ab, _ = p_info

            f_inf = factor_inflacion_precio(fecha_ped, cat)
            precio_compra = round(p_comp_b * f_inf, 2)
            precio_lista = round(p_vent_b * f_inf, 2)
            precio_efec = round(precio_lista * (1.0 - pct_desc), 2)

            # Cantidad pedida realista para distribuidora nacional (115 empleados / 82 flota / ventas ~RD$ 55M/mes / EBITDA positivo)
            base_q_map = {
                "Cadena de Supermercados": (800, 2200),
                "Casa Distribuidora Mayorista": (700, 1850),
                "Distribuidora": (500, 1400),
                "Almacén de Provisiones": (400, 1100),
                "Supermercado Independiente": (300, 850),
                "HORECA (Hotel / Restaurante)": (180, 520),
                "Minimarket / Bodega": (120, 360),
                "Colmado": (55, 185),
                "Cafetería / Comedor": (35, 125),
                "Persona Física / Consumidor Final": (12, 45),
            }
            q_lo, q_hi = base_q_map[tipo_neg]
            cant_pedida = max(1, int(round(rng.randint(q_lo, q_hi) * ven["_Perf_Factor"])))

            # --- EVALUACIÓN DE CUMPLIMIENTO PEDIDO -> FACTURACIÓN (85% A 110% DINÁMICO REAL) ---
            def_prod = deficit_mes_sku.get((ym, cod_prod), 1.0)
            r_eval = rng.random()
            sesgo_mes = banda_cumpl_mes[ym]  # Oscila entre 0.84 y 1.12 para dar meses bajos (~85%) y altos (~109%)

            if bloqueo_credito_pedido:
                cant_fact = 0
                estado_ped = "No Facturado - Crédito"
                motivo_var = "Límite de Crédito Excedido / Cliente en Mora"
            elif def_prod < 0.90 and r_eval < (0.34 if sesgo_mes < 0.98 else 0.16):
                if rng.random() < 0.22 and not primer_pedido_cli:
                    cant_fact = 0
                    estado_ped = "No Facturado - Quiebre"
                    motivo_var = "Producción Incompleta / Cuello de Botella en Planta"
                else:
                    cant_fact = max(1, int(round(cant_pedida * rng.uniform(0.72, 0.92))))
                    estado_ped = "Facturado Parcial"
                    motivo_var = "Producción Incompleta / Cuello de Botella en Planta"
            elif (not primer_pedido_cli) and r_eval < (0.085 if sesgo_mes < 0.95 else 0.030):
                cant_fact = 0
                estado_ped = "No Facturado - Quiebre"
                motivo_var = rng.choice([
                    "Falta de Inventario / Quiebre de Stock",
                    "Sin Abastecimiento de Proveedor",
                    "Pedido Cancelado por Cliente",
                ])
            elif r_eval < (0.34 if sesgo_mes < 0.95 else (0.18 if sesgo_mes < 1.03 else 0.09)):
                cant_fact = max(1, int(round(cant_pedida * rng.uniform(0.76, 0.94))))
                if cant_fact == cant_pedida:
                    estado_ped = "Facturado Exacto"
                    motivo_var = "Facturado Exacto (100%)"
                else:
                    estado_ped = "Facturado Parcial"
                    motivo_var = rng.choice([
                        "Falta de Inventario / Quiebre de Stock",
                        "Sin Abastecimiento de Proveedor",
                        "Producción Incompleta / Cuello de Botella en Planta",
                    ])
            elif r_eval < (0.76 if sesgo_mes < 0.95 else (0.58 if sesgo_mes < 1.03 else 0.36)):
                cant_fact = cant_pedida
                estado_ped = "Facturado Exacto"
                motivo_var = "Facturado Exacto (100%)"
            else:
                # Sobre-facturación comercial legítima (Upselling / Caja Master / Backorder)
                mult_up = rng.uniform(1.06, 1.20) * (sesgo_mes / 1.00)
                cant_fact = max(cant_pedida + 1, int(round(cant_pedida * min(1.26, max(1.04, mult_up)))))
                estado_ped = "Sobre-Facturado / Upselling"
                motivo_var = rng.choice([
                    "Upselling / Promo Volumen en Despacho",
                    "Ajuste a Caja Master / Peso Variable",
                    "Despacho de Backorder Pendiente",
                ])

            var_cant = cant_fact - cant_pedida
            ratio_cump = round(cant_fact / max(1, cant_pedida), 4)
            monto_ped_bruto = round(cant_pedida * precio_efec, 2)

            id_ped_linea = f"PDL-{ped_lin_counter:06d}"
            ped_lin_counter += 1

            registros_pedidos.append({
                "ID_Pedido_Linea": id_ped_linea,
                "ID_Pedido": id_pedido,
                "ID_Visita": id_visita,
                "Fecha_Pedido": fecha_ped,
                "Codigo_Cliente": cod_cli,
                "Codigo_Vendedor": cod_ven,
                "Codigo_Supervisor": ven["Codigo_Supervisor"],
                "Codigo_Provincia": cod_prov,
                "Codigo_Producto": cod_prod,
                "Codigo_Campana": cod_camp,
                "Cantidad_Pedida": cant_pedida,
                "Cantidad_Facturada": cant_fact,
                "Variacion_Cantidad": var_cant,
                "Ratio_Cumplimiento_Pedido": ratio_cump,
                "Monto_Pedido_Bruto": monto_ped_bruto,
                "Monto_Facturado_Bruto": round(cant_fact * precio_efec, 2),
                "Estado_Pedido": estado_ped,
                "Motivo_Variacion": motivo_var,
            })

            if cant_fact > 0:
                lineas_facturables.append((
                    id_ped_linea, p_info, cant_fact, precio_compra, precio_lista, precio_efec, pct_desc
                ))

        # --- SI HUBO LÍNEAS FACTURABLES, EMITIR FACTURA e-CF DGII + ALMACÉN + ENTREGA GPS + COBROS ---
        if not lineas_facturables:
            continue
        cliente_ya_facturado.add(cod_cli)

        id_venta = f"FAC-{fac_counter:06d}"
        fac_counter += 1
        tipo_ecf = cli["Tipo_Comprobante_Default"]
        encf_doc, fecha_vig_encf = emitir_encf(tipo_ecf, fecha_fac)

        dias_desde_fac = (FECHA_CORTE - fecha_fac).days
        if dias_desde_fac > 90:
            estatus_entrega = "Entregada" if primer_pedido_cli else np.random.choice(["Entregada", "Devuelta", "Cancelada"], p=[0.94, 0.032, 0.028])
        elif dias_desde_fac > 10:
            estatus_entrega = "Entregada" if primer_pedido_cli else np.random.choice(
                ["Entregada", "Devuelta", "Cancelada", "En Tránsito", "Reprogramada"],
                p=[0.88, 0.03, 0.025, 0.04, 0.025],
            )
        else:
            estatus_entrega = "Entregada" if primer_pedido_cli else np.random.choice(
                ["Entregada", "En Tránsito", "Pendiente de Envío", "Reprogramada", "Cancelada"],
                p=[0.55, 0.24, 0.13, 0.05, 0.03],
            )

        estado_dgii = "Anulado" if estatus_entrega == "Cancelada" else (
            "Aceptado Condicional" if rng.random() < 0.03 else "Aceptado"
        )

        # Evaluamos el Aging CxC al cierre fiscal de cada ejercicio (31-dic de cada año o FECHA_CORTE en 2026)
        fecha_corte_ej = min(FECHA_CORTE, datetime(fecha_fac.year, 12, 31))
        dias_desde_cierre = (fecha_corte_ej - fecha_fac).days
        plazo_cred = (
            15 if tipo_pago == "Crédito 15 Días"
            else (30 if tipo_pago == "Crédito 30 Días" else (60 if tipo_pago == "Crédito 60 Días" else 0))
        )
        fecha_venc_pago = fecha_fac + timedelta(days=plazo_cred)
        dias_mora = max(0, (fecha_corte_ej - fecha_venc_pago).days)

        if estatus_entrega == "Cancelada":
            status_pagos = "Anulado"
        elif estatus_entrega == "Devuelta":
            status_pagos = np.random.choice(["Nota de Crédito", "Reembolsado"], p=[0.65, 0.35])
        elif plazo_cred == 0:
            status_pagos = (
                "Aun Vigente" if (dias_desde_cierre <= 4 and tipo_pago == "Transferencia" and rng.random() < 0.28) else "Pagado"
            )
        else:
            p_m = min(0.50, max(0.08, riesgo_mora))
            if dias_desde_cierre <= plazo_cred:
                status_pagos = np.random.choice(["Aun Vigente", "Pagado"], p=[0.78, 0.22])
            elif dias_mora <= 30:
                status_pagos = "Vencido (1-30 días)" if rng.random() < max(0.18, min(0.52, 0.34 * p_m)) else "Pagado"
            elif dias_mora <= 60:
                status_pagos = "Vencido (31-60 días)" if rng.random() < max(0.14, min(0.42, 0.26 * p_m)) else "Pagado"
            elif dias_mora <= 90:
                status_pagos = "Vencido (61-90 días)" if rng.random() < max(0.11, min(0.32, 0.19 * p_m)) else "Pagado"
            else:
                r_l = rng.random()
                if r_l < min(0.03, 0.015 * p_m):
                    status_pagos = "Incobrable / Castigado"
                elif r_l < min(0.09, 0.045 * p_m):
                    status_pagos = "En Legal"
                else:
                    status_pagos = "Pagado"

        encf_nc = ""
        if status_pagos == "Nota de Crédito":
            encf_nc, _ = emitir_encf("E34", fecha_fac)

        fac_sub_bruto = fac_desc_tot = fac_itbis_bruto = fac_tot_bruto = 0.0
        fac_ajuste_tot = fac_tot_neto = fac_peso_kg = 0.0
        fac_tipos_ajuste = set()

        for (id_ped_lin, p_info, cant_fact, precio_compra, precio_lista, precio_efec, pct_desc_l) in lineas_facturables:
            cod_prod, _, cat, vida_u, _, _, tasa_itbis, peso_u_kg, _, _, tipo_ab, _ = p_info
            fac_peso_kg += cant_fact * peso_u_kg

            depurar_vencidos_sku(cod_prod, fecha_fac)
            reponer_si_necesario(cod_prod, fecha_fac, cant_fact, precio_compra, vida_u, tipo_ab)

            if estatus_entrega in ("Entregada", "Devuelta", "En Tránsito"):
                fecha_salida = min(FECHA_CORTE, fecha_fac + timedelta(days=rng.randint(0, 2)))
            elif estatus_entrega == "Reprogramada":
                f_s = fecha_fac + timedelta(days=rng.randint(2, 4))
                fecha_salida = f_s if f_s <= FECHA_CORTE else pd.NaT
            else:
                fecha_salida = pd.NaT

            if estatus_entrega == "Cancelada" or status_pagos in ("Anulado", "Reembolsado"):
                factor_aj = 0.0
                tipo_aj = "Reversión Total (Cancelada / Anulada)"
            elif estatus_entrega == "Devuelta":
                pct_nc = rng.choice([1.0, 1.0, 0.5, 0.25]) if status_pagos == "Nota de Crédito" else 1.0
                factor_aj = -pct_nc
                tipo_aj = f"Nota de Crédito e-CF E34 ({int(pct_nc * 100)}%)" if status_pagos == "Nota de Crédito" else "Devolución Total"
            else:
                factor_aj = 1.0
                tipo_aj = "Sin Ajuste (Vigente)"
            fac_tipos_ajuste.add(tipo_aj)

            fecha_ref = fecha_salida if pd.notna(fecha_salida) else fecha_fac
            cola_sku = inventario_lotes[cod_prod]
            lote_princ = cola_sku[0][0] if cola_sku else "LOT-000001"
            costo_fifo = 0.0

            if estatus_entrega == "Cancelada":
                costo_fifo = round(cant_fact * precio_compra, 2)
            else:
                por_desp = cant_fact
                lotes_desp = []
                while por_desp > 0 and cola_sku:
                    l_act = cola_sku[0]
                    l_id, f_ent, f_ven, st_l, c_u = l_act
                    tomar = min(por_desp, st_l)
                    l_act[3] -= tomar
                    stock_total_prod[cod_prod] -= tomar
                    por_desp -= tomar
                    costo_fifo += tomar * c_u
                    lotes_desp.append((l_id, f_ent, f_ven, c_u, tomar, l_act))

                    d_ven = (f_ven - fecha_ref).days
                    est_p = "Vencido" if d_ven < 0 else ("Por Vencer" if d_ven <= max(3, int(vida_u * 0.25)) else "Buen Estado")
                    registros_almacen.append({
                        "ID_Movimiento": f"MOV-{mov_counter:06d}",
                        "Fecha_Movimiento": fecha_ref,
                        "Tipo_Movimiento": "Salida Venta",
                        "Referencia_Doc": id_venta,
                        "Codigo_Producto": cod_prod,
                        "Lote": l_id,
                        "Fecha_Entrada": f_ent,
                        "Fecha_Salida": fecha_salida,
                        "Fecha_Vencimiento": f_ven,
                        "Dias_En_Almacen": max(0, (fecha_ref - f_ent).days),
                        "Dias_Para_Vencer": d_ven,
                        "Estatus_Producto": est_p,
                        "Cantidad_Entrada": 0,
                        "Cantidad_Salida": tomar,
                        "Saldo_Stock_Lote": l_act[3],
                        "Inventario_Total_SKU": stock_total_prod[cod_prod],
                        "Status_Stock_SKU": clasificar_stock(stock_total_prod[cod_prod], stock_min_map[cod_prod], stock_max_map[cod_prod]),
                        "Costo_Unitario": round(c_u, 2),
                        "Costo_Movimiento": round(tomar * c_u, 2),
                        "Costo_Inventario_SKU": round(stock_total_prod[cod_prod] * c_u, 2),
                        "Observacion": f"Despacho {id_venta}",
                    })
                    mov_counter += 1
                    if l_act[3] == 0:
                        cola_sku.popleft()

                if estatus_entrega == "Devuelta":
                    cant_dev = int(round(cant_fact * abs(factor_aj)))
                    if cant_dev > 0 and lotes_desp:
                        l_id, f_ent, f_ven, c_u, _, l_ref = lotes_desp[0]
                        f_dev = min(FECHA_CORTE, fecha_ref + timedelta(days=1))
                        l_ref[3] += cant_dev
                        if l_ref not in cola_sku:
                            cola_sku.appendleft(l_ref)
                        stock_total_prod[cod_prod] += cant_dev
                        d_v_dev = (f_ven - f_dev).days
                        est_p_dev = "Vencido" if d_v_dev < 0 else ("Por Vencer" if d_v_dev <= max(3, int(vida_u * 0.25)) else "Buen Estado")
                        registros_almacen.append({
                            "ID_Movimiento": f"MOV-{mov_counter:06d}",
                            "Fecha_Movimiento": f_dev,
                            "Tipo_Movimiento": "Entrada Devolución",
                            "Referencia_Doc": id_venta,
                            "Codigo_Producto": cod_prod,
                            "Lote": l_id,
                            "Fecha_Entrada": f_ent,
                            "Fecha_Salida": fecha_salida,
                            "Fecha_Vencimiento": f_ven,
                            "Dias_En_Almacen": max(0, (f_dev - f_ent).days),
                            "Dias_Para_Vencer": d_v_dev,
                            "Estatus_Producto": est_p_dev,
                            "Cantidad_Entrada": cant_dev,
                            "Cantidad_Salida": 0,
                            "Saldo_Stock_Lote": l_ref[3],
                            "Inventario_Total_SKU": stock_total_prod[cod_prod],
                            "Status_Stock_SKU": clasificar_stock(stock_total_prod[cod_prod], stock_min_map[cod_prod], stock_max_map[cod_prod]),
                            "Costo_Unitario": round(c_u, 2),
                            "Costo_Movimiento": round(cant_dev * c_u, 2),
                            "Costo_Inventario_SKU": round(stock_total_prod[cod_prod] * c_u, 2),
                            "Observacion": f"Devolución {id_venta}",
                        })
                        mov_counter += 1
                costo_fifo = round(costo_fifo, 2)

            sub_lista = round(cant_fact * precio_lista, 2)
            desc_m = round(sub_lista - (cant_fact * precio_efec), 2)
            subtotal = round(sub_lista - desc_m, 2)
            itbis = round(subtotal * tasa_itbis, 2)
            total = round(subtotal + itbis, 2)
            margen = round(subtotal - costo_fifo, 2)
            pct_m = round(margen / subtotal, 4) if subtotal > 0 else 0.0

            if factor_aj == 1.0:
                sub_n, itb_n, tot_n, cos_n = subtotal, itbis, total, costo_fifo
            elif factor_aj == 0.0:
                sub_n = itb_n = tot_n = cos_n = 0.0
            else:
                fr = max(0.0, 1.0 + factor_aj)
                sub_n = round(subtotal * fr, 2)
                itb_n = round(sub_n * tasa_itbis, 2)
                tot_n = round(sub_n + itb_n, 2)
                cos_n = round(costo_fifo * fr, 2)

            mar_n = round(sub_n - cos_n, 2)
            pct_mn = round(mar_n / sub_n, 4) if sub_n > 0 else 0.0

            fac_sub_bruto += subtotal
            fac_desc_tot += desc_m
            fac_itbis_bruto += itbis
            fac_tot_bruto += total
            fac_ajuste_tot += round(tot_n - total, 2)
            fac_tot_neto += tot_n

            registros_ventas.append({
                "ID_Linea": f"LIN-{fac_lin_counter:06d}",
                "ID_Venta": id_venta,
                "ID_Pedido": id_pedido,
                "ID_Pedido_Linea": id_ped_lin,
                "eNCF": encf_doc,
                "Tipo_eCF": tipo_ecf,
                "Fecha_Vencimiento_eNCF": fecha_vig_encf,
                "Estado_DGII": estado_dgii,
                "eNCF_Nota_Credito": encf_nc,
                "Fecha": fecha_fac,
                "Codigo_Vendedor": cod_ven,
                "Codigo_Supervisor": ven["Codigo_Supervisor"],
                "Codigo_Cliente": cod_cli,
                "Codigo_Provincia": cod_prov,
                "Codigo_Producto": cod_prod,
                "Codigo_Campana": cod_camp,
                "Tipo_Pago": tipo_pago,
                "Lote": lote_princ,
                "Cantidad": cant_fact,
                "Precio_Compra": precio_compra,
                "Precio_Lista": precio_lista,
                "Porcentaje_Descuento": pct_desc_l,
                "Descuento_Monto": desc_m,
                "Precio_Venta": precio_efec,
                "Tasa_ITBIS": tasa_itbis,
                "Costos": costo_fifo,
                "Subtotal": subtotal,
                "ITBIS": itbis,
                "Total": total,
                "Margen": margen,
                "Porcentaje_Margen": pct_m,
                "Tipo_Ajuste": tipo_aj,
                "Ajuste_Ingresos_Totales": round(tot_n - total, 2),
                "Subtotal_Neto": sub_n,
                "ITBIS_Neto": itb_n,
                "Total_Neto": tot_n,
                "Costo_Neto": cos_n,
                "Margen_Neto": mar_n,
                "Porcentaje_Margen_Neto": pct_mn,
                "Estatus_Entrega": estatus_entrega,
                "Status_Pagos": status_pagos,
            })
            fac_lin_counter += 1

        # --- ENTREGA LOGÍSTICA CON CHOFER, VEHÍCULO CEDIS Y GPS HAVERSINE ---
        if estatus_entrega != "Cancelada":
            chofer = rng.choice(cho_by_region[macro_reg])
            veh_info = flota_map[chofer["Codigo_Vehiculo"]]
            dist_cedis_km = round(distancia_haversine_km(CEDIS_LAT, CEDIS_LON, lat_c, lon_c) * 1.22, 1)
            dist_cedis_km = max(3.5, dist_cedis_km)

            dias_prom = 1 if macro_reg == "Gran Santo Domingo" else 2
            f_prom = min(FECHA_CORTE, fecha_fac + timedelta(days=dias_prom))
            if estatus_entrega in ("Entregada", "Devuelta"):
                a_tiempo = rng.random() < chofer["_Puntualidad_Factor"]
                retraso = 0 if a_tiempo else rng.randint(1, 2)
                f_ent_real = min(FECHA_CORTE, f_prom + timedelta(days=retraso))
                on_time = "Sí" if f_ent_real <= f_prom else "No"
            else:
                f_ent_real = pd.NaT
                on_time = "Pendiente"

            in_full = "Sí" if (estatus_entrega == "Entregada" and rng.random() < 0.94) else ("No" if estatus_entrega in ("Entregada", "Devuelta") else "Pendiente")
            otif = "Sí" if (on_time == "Sí" and in_full == "Sí") else ("No" if estatus_entrega in ("Entregada", "Devuelta") else "Pendiente")

            # GPS del chofer al entregar vs ubicación real del cliente
            r_cgps = rng.random()
            if r_cgps < 0.84:
                desv_m = rng.uniform(5.0, 145.0)
                ver_gps = "Entrega Presencial Verificada"
            elif r_cgps < 0.93:
                desv_m = rng.uniform(160.0, 750.0)
                ver_gps = "Perímetro Cercano"
            else:
                desv_m = rng.uniform(1100.0, 6500.0)
                ver_gps = "Desviación GPS / Alerta Auditoría"

            lat_e, lon_e = desplazar_gps(lat_c, lon_c, desv_m, rng)
            desv_calc_km = distancia_haversine_km(lat_c, lon_c, lat_e, lon_e)

            # Costo combustible y flete prorrateado por parada en ruta (gasoil óptimo RD ~ RD$ 239/gal)
            galones_prorrateo = (dist_cedis_km * 0.35) / max(8.0, veh_info["Consumo_Km_Galon"])
            costo_comb = round(max(120.0, galones_prorrateo * 239.10), 2)
            costo_flete = round(costo_comb + (fac_peso_kg * 3.8) + (180.0 if macro_reg == "Gran Santo Domingo" else 420.0), 2)
            hrs_trans = round(geo_map[cod_prov]["Tiempo_Transito_Horas"] * rng.uniform(0.85, 1.25), 2)

            registros_entregas.append({
                "ID_Entrega": f"ENT-{ent_counter:06d}",
                "ID_Venta": id_venta,
                "Fecha_Despacho": fecha_fac,
                "Fecha_Entrega_Prometida": f_prom,
                "Fecha_Entrega_Real": f_ent_real,
                "Codigo_Chofer": chofer["Codigo_Chofer"],
                "Codigo_Vehiculo": chofer["Codigo_Vehiculo"],
                "Codigo_Cliente": cod_cli,
                "Codigo_Provincia": cod_prov,
                "Distancia_CEDIS_Km": dist_cedis_km,
                "Peso_Despachado_Kg": round(fac_peso_kg, 2),
                "Tiempo_Transito_Horas": hrs_trans,
                "Lat_Entrega": lat_e,
                "Lon_Entrega": lon_e,
                "Desviacion_GPS_Metros": round(desv_calc_km * 1000.0, 1),
                "Desviacion_GPS_Km": round(desv_calc_km, 3),
                "Verificacion_GPS_Entrega": ver_gps,
                "Estatus_Entrega": estatus_entrega,
                "Entregado_A_Tiempo": on_time,
                "Entregado_Completo": in_full,
                "OTIF": otif,
                "Costo_Combustible_RD": costo_comb,
                "Costo_Flete_Total_RD": costo_flete,
            })
            ent_counter += 1

        # --- GESTIÓN DE COBROS CXC (CUADRE 100% CON FACT_VENTAS) ---
        fac_tot_neto = round(fac_tot_neto, 2)
        if status_pagos == "Pagado":
            m_cob, s_pend = fac_tot_neto, 0.0
            d_p = 0 if plazo_cred == 0 else rng.randint(max(1, plazo_cred - 8), plazo_cred + 10)
            f_up = min(FECHA_CORTE, fecha_fac + timedelta(days=d_p))
            r_ant = "0 - Cobrado"
        elif status_pagos in ("Anulado", "Reembolsado"):
            m_cob, s_pend, f_up, r_ant = 0.0, 0.0, pd.NaT, "0 - Revertido"
        elif status_pagos == "Nota de Crédito":
            m_cob, s_pend = fac_tot_neto, 0.0
            f_up = min(FECHA_CORTE, fecha_fac + timedelta(days=rng.randint(1, 10)))
            r_ant = "0 - Liquidado con NC"
        elif status_pagos == "Aun Vigente":
            ab = round(fac_tot_neto * rng.choice([0.0, 0.0, 0.0, 0.30]), 2)
            m_cob, s_pend = ab, round(fac_tot_neto - ab, 2)
            f_up = fecha_fac if ab > 0 else pd.NaT
            r_ant = "1 - Por Vencer (Vigente)"
        else:
            ab = round(fac_tot_neto * rng.choice([0.0, 0.0, 0.25]), 2)
            m_cob, s_pend = ab, round(fac_tot_neto - ab, 2)
            f_up = min(FECHA_CORTE, fecha_fac + timedelta(days=rng.randint(10, 22))) if ab > 0 else pd.NaT
            if dias_mora <= 30:
                r_ant = "2 - Mora 1 a 30 días"
            elif dias_mora <= 60:
                r_ant = "3 - Mora 31 a 60 días"
            elif dias_mora <= 90:
                r_ant = "4 - Mora 61 a 90 días"
            else:
                r_ant = "5 - Mora +90 días (Legal/Crítico)"

        registros_cobros.append({
            "ID_Cobro": f"COB-{cob_counter:06d}",
            "ID_Venta": id_venta,
            "eNCF": encf_doc,
            "Fecha_Emision": fecha_fac,
            "Fecha_Vencimiento_Pago": fecha_venc_pago,
            "Fecha_Ultimo_Pago": f_up,
            "Codigo_Cliente": cod_cli,
            "Codigo_Vendedor": cod_ven,
            "Codigo_Provincia": cod_prov,
            "Tipo_Pago": tipo_pago,
            "Plazo_Credito_Dias": plazo_cred,
            "Dias_Mora": dias_mora if s_pend > 0 else 0,
            "Rango_Antiguedad_Saldo": r_ant,
            "Estatus_Entrega": estatus_entrega,
            "Status_Pagos": status_pagos,
            "Subtotal_Bruto_Factura": round(fac_sub_bruto, 2),
            "Descuento_Factura": round(fac_desc_tot, 2),
            "ITBIS_Bruto_Factura": round(fac_itbis_bruto, 2),
            "Total_Bruto_Factura": round(fac_tot_bruto, 2),
            "Ajuste_Ingresos_Factura": round(fac_ajuste_tot, 2),
            "Total_Neto_Facturado": fac_tot_neto,
            "Monto_Cobrado": m_cob,
            "Saldo_Pendiente": s_pend,
            "Porcentaje_Recuperado": round(m_cob / fac_tot_neto, 4) if fac_tot_neto > 0 else 1.0,
        })
        cob_counter += 1

    # 3B. Generamos ~19,500 Visitas SIN Pedido adicionales (para efectividad real de preventa ~30%-45%!)
    n_visitas_sin = 19500
    f_vis_sin_idx = np.random.choice(n_dias, size=n_visitas_sin, p=pesos_dias)
    c_vis_sin_idx = np.random.choice(len(cli_records), size=n_visitas_sin)

    for fv_i, cv_i in zip(f_vis_sin_idx, c_vis_sin_idx):
        dt_v = todos_dias[fv_i]
        cli = cli_records[cv_i]
        cod_ven = cli["Codigo_Vendedor"]
        ven = ven_dict[cod_ven]
        lat_c, lon_c = cli["Latitud"], cli["Longitud"]
        disc_gps = ven["_Disciplina_GPS"]

        r_g = rng.random()
        if r_g < disc_gps * 0.80:
            dist_m = rng.uniform(5.0, 145.0)
            canal_g = "Visita Presencial Verificada"
        elif r_g < disc_gps * 0.96:
            dist_m = rng.uniform(160.0, 900.0)
            canal_g = "Visita en Cercanía / Zona"
        else:
            dist_m = rng.uniform(1200.0, 14000.0)
            canal_g = "Gestión Remota / Llamada"

        lat_v, lon_v = desplazar_gps(lat_c, lon_c, dist_m, rng)
        d_km = distancia_haversine_km(lat_c, lon_c, lat_v, lon_v)

        registros_visitas.append({
            "ID_Visita": f"VIS-{vis_counter:06d}",
            "Fecha_Visita": dt_v,
            "Codigo_Vendedor": cod_ven,
            "Codigo_Supervisor": ven["Codigo_Supervisor"],
            "Codigo_Cliente": cli["Codigo_Cliente"],
            "Codigo_Provincia": cli["Codigo_Provincia"],
            "Planificada_En_Rutero": "Sí" if rng.random() < 0.88 else "No",
            "Lat_Visita": lat_v,
            "Lon_Visita": lon_v,
            "Distancia_GPS_Metros": round(d_km * 1000.0, 1),
            "Distancia_GPS_Km": round(d_km, 3),
            "Canal_Gestion": canal_g,
            "Duracion_Minutos": rng.randint(4, 15) if canal_g != "Gestión Remota / Llamada" else rng.randint(2, 6),
            "Genero_Pedido": "No",
            "Motivo_No_Pedido": rng.choice(motivos_no_pedido),
        })
        vis_counter += 1

    # Depuración final FEFO al cierre
    for p in CATALOGO_50_PRODUCTOS:
        depurar_vencidos_sku(p[0], FECHA_CORTE + timedelta(days=1))

    df_fact_visitas = pd.DataFrame(registros_visitas).sort_values("Fecha_Visita").reset_index(drop=True)
    df_fact_pedidos = pd.DataFrame(registros_pedidos)
    df_fact_ventas = pd.DataFrame(registros_ventas)
    df_fact_almacen = pd.DataFrame(registros_almacen)
    df_fact_entregas = pd.DataFrame(registros_entregas)
    df_fact_cobros = pd.DataFrame(registros_cobros)

    # --------------------------------------------------------------------------
    # 4/6 FACT_METAS_COMERCIALES (GRANO MES x VENDEDOR = 2,100 FILAS)
    # --------------------------------------------------------------------------
    print("4/6 Generando Fact_Metas_Comerciales, Fact_Nomina_RRHH y Fact_Marketing_Inversion...")
    fv_mes = df_fact_ventas[["Fecha", "Codigo_Vendedor", "Subtotal_Neto", "Margen_Neto", "Cantidad"]].copy()
    fv_mes["Fecha_Mes"] = fv_mes["Fecha"].values.astype("datetime64[M]")
    agg_vm = fv_mes.groupby(["Fecha_Mes", "Codigo_Vendedor"], as_index=False).agg(
        Venta_Real=("Subtotal_Neto", "sum"),
        Margen_Real=("Margen_Neto", "sum"),
        Uds_Reales=("Cantidad", "sum"),
    )
    vm_lookup = {(r["Fecha_Mes"], r["Codigo_Vendedor"]): r for _, r in agg_vm.iterrows()}

    metas_rows = []
    meta_id = 1
    meta_lookup = {}
    for m_dt in meses_rango:
        m_py = m_dt.to_pydatetime()
        for cod_v, v_info in ven_dict.items():
            rec = vm_lookup.get((m_dt, cod_v))
            v_real = rec["Venta_Real"] if rec is not None else 180000.0
            m_real = rec["Margen_Real"] if rec is not None else 50000.0
            u_real = rec["Uds_Reales"] if rec is not None else 900
            perf = v_info["_Perf_Factor"]
            ratio_m = min(1.16, max(0.84, perf * rng.uniform(0.92, 1.08)))
            meta_v = round(v_real / ratio_m, 2)
            meta_m = round(m_real / ratio_m, 2)
            meta_u = max(10, int(round(u_real / ratio_m)))
            meta_lookup[(m_py, cod_v)] = (v_real, meta_v)
            metas_rows.append({
                "ID_Meta": f"MET-{meta_id:05d}",
                "Fecha_Mes": m_py,
                "Codigo_Vendedor": cod_v,
                "Codigo_Supervisor": v_info["Codigo_Supervisor"],
                "Meta_Venta_Neta": meta_v,
                "Meta_Margen_Neto": meta_m,
                "Meta_Unidades": meta_u,
            })
            meta_id += 1
    df_fact_metas = pd.DataFrame(metas_rows)

    # --------------------------------------------------------------------------
    # 5/6 FACT_NOMINA_RRHH (42 MESES x 115 EMPLEADOS = 4,830 FILAS — TSS/ISR RD REAL)
    # --------------------------------------------------------------------------
    # Pre-agregados mensuales para vincular comisiones e incentivos a resultados reales
    sup_ventas_mes = (
        df_fact_ventas.assign(Fecha_Mes=df_fact_ventas["Fecha"].values.astype("datetime64[M]"))
        .groupby(["Fecha_Mes", "Codigo_Supervisor"])["Subtotal_Neto"]
        .sum()
        .to_dict()
    )
    cho_otif_mes = (
        df_fact_entregas[df_fact_entregas["OTIF"].isin(["Sí", "No"])]
        .assign(Fecha_Mes=lambda d: d["Fecha_Despacho"].values.astype("datetime64[M]"))
        .groupby(["Fecha_Mes", "Codigo_Chofer"])["OTIF"]
        .apply(lambda s: (s == "Sí").mean())
        .to_dict()
    )

    nomina_rows = []
    nom_id = 1
    for m_dt in meses_rango:
        m_py = m_dt.to_pydatetime()
        for _, emp in df_dim_emp.iterrows():
            sal_base = float(emp["Salario_Base_RD"])
            # Ajuste salarial anual progresivo: -3.5% en 2023, base 2024, +3.5% en 2025, +7.1% en 2026
            if m_py.year == 2023:
                sal_base = round(sal_base * 0.965, 2)
            elif m_py.year == 2025:
                sal_base = round(sal_base * 1.035, 2)
            elif m_py.year == 2026:
                sal_base = round(sal_base * 1.071, 2)

            valor_hora = sal_base / 23.83 / 8.0  # Fórmula oficial Código de Trabajo RD (23.83 días/mes)
            he_35 = he_100 = 0.0
            if emp["Elegible_Horas_Extras"] == "Sí":
                he_35 = round(rng.uniform(4.0, 22.0), 1)
                he_100 = round(rng.uniform(0.0, 8.0), 1)
            monto_he = round((he_35 * valor_hora * 1.35) + (he_100 * valor_hora * 2.00), 2)

            comision = 0.0
            incentivo = 0.0
            viaticos = 0.0
            ref = emp["Codigo_Rol_Ref"]

            if ref.startswith("VEN-"):
                v_real, meta_v = meta_lookup.get((m_py, ref), (0.0, 1.0))
                # Comisión escalonada realista sobre ventas mayoristas (0.5% a 0.9%)
                com_pct = ven_dict[ref]["Comision_Pct"] * 0.25
                comision = round(v_real * com_pct, 2)
                cumpl_v = v_real / max(1.0, meta_v)
                if cumpl_v >= 1.05:
                    incentivo = round(sal_base * 0.22, 2)
                elif cumpl_v >= 0.98:
                    incentivo = round(sal_base * 0.12, 2)
                viaticos = 7500.0 if ven_dict[ref]["Tipo_Fuerza"] == "Motorizado SD" else (
                    14500.0 if ven_dict[ref]["Tipo_Fuerza"] == "Vehículo Urbano SD" else 18500.0
                )
            elif ref.startswith("SUP-"):
                v_sup = sup_ventas_mes.get((m_dt, ref), 0.0)
                comision = round(v_sup * 0.0022, 2)
                incentivo = round(sal_base * rng.choice([0.10, 0.14, 0.18]), 2)
                viaticos = 18000.0
            elif ref.startswith("CHO-"):
                otif_r = cho_otif_mes.get((m_dt, ref), 0.88)
                incentivo = round(5500.0 if otif_r >= 0.90 else (2500.0 if otif_r >= 0.82 else 0.0), 2)
                viaticos = 9500.0 if emp["Macro_Region"] != "Gran Santo Domingo" else 4000.0
            else:
                incentivo = round(sal_base * 0.05, 2) if rng.random() < 0.35 else 0.0

            salario_cotizable = sal_base + comision + incentivo
            total_dev = round(sal_base + monto_he + comision + incentivo + viaticos, 2)

            # Deducciones TSS RD (AFP 2.87% tope 20 SMN; SFS 3.04% tope 10 SMN)
            afp_emp = round(min(salario_cotizable, 387050.0) * 0.0287, 2)
            sfs_emp = round(min(salario_cotizable, 193525.0) * 0.0304, 2)
            base_isr = max(0.0, (sal_base + monto_he + comision + incentivo) - afp_emp - sfs_emp)
            isr_emp = calcular_isr_mensual_rd(base_isr)
            sal_neto = round(total_dev - afp_emp - sfs_emp - isr_emp, 2)

            # Costo Patronal RD (AFP 7.10% + SFS 7.09% + SRL 1.10% + INFOTEP 1.00%)
            costo_pat = round(
                min(salario_cotizable, 387050.0) * 0.0710
                + min(salario_cotizable, 193525.0) * 0.0709
                + min(salario_cotizable, 77410.0) * 0.0110
                + salario_cotizable * 0.0100,
                2,
            )

            nomina_rows.append({
                "ID_Nomina": f"NOM-{nom_id:06d}",
                "Fecha_Mes": m_py,
                "Codigo_Empleado": emp["Codigo_Empleado"],
                "Codigo_Rol_Ref": ref,
                "Departamento": emp["Departamento"],
                "Salario_Base_RD": sal_base,
                "Horas_Extras_35": he_35,
                "Horas_Extras_100": he_100,
                "Monto_Horas_Extras_RD": monto_he,
                "Comisiones_RD": comision,
                "Incentivos_Bonos_RD": incentivo,
                "Viaticos_Combustible_RD": viaticos,
                "Total_Devengado_RD": total_dev,
                "Deduccion_AFP_RD": afp_emp,
                "Deduccion_SFS_RD": sfs_emp,
                "Retencion_ISR_RD": isr_emp,
                "Salario_Neto_RD": sal_neto,
                "Costo_Patronal_TSS_RD": costo_pat,
                "Costo_Total_Empresa_RD": round(total_dev + costo_pat, 2),
            })
            nom_id += 1
    df_fact_nomina = pd.DataFrame(nomina_rows)

    # --------------------------------------------------------------------------
    # 6/6 FACT_MARKETING_INVERSION Y AGG_RESUMEN_INVENTARIO
    # --------------------------------------------------------------------------
    regiones_4 = [("Gran Santo Domingo", 0.50), ("Norte / Cibao", 0.26), ("Este", 0.14), ("Sur", 0.10)]
    mkt_rows = []
    mkt_id = 1
    for c in camp_list:
        ms = pd.date_range(start=c["Fecha_Inicio"].replace(day=1), end=c["Fecha_Fin"].replace(day=1), freq="MS")
        n_m = max(1, len(ms))
        for m_dt in ms:
            if m_dt > FECHA_CORTE:
                continue
            for reg_nom, reg_w in regiones_4:
                inv_plan = (c["Presupuesto_RD"] / n_m) * reg_w
                inv_real = round(inv_plan * rng.uniform(0.90, 1.09), 2)
                impresiones = int(round(inv_real * rng.uniform(1.8, 4.2)))
                leads = int(round(impresiones * rng.uniform(0.008, 0.022)))
                mkt_rows.append({
                    "ID_Inversion_Mkt": f"MKT-{mkt_id:05d}",
                    "Fecha_Mes": m_dt.to_pydatetime(),
                    "Codigo_Campana": c["Codigo_Campana"],
                    "Macro_Region": reg_nom,
                    "Presupuesto_Asignado_RD": round(inv_plan, 2),
                    "Inversion_Real_RD": inv_real,
                    "Impresiones_Alcance": impresiones,
                    "Clientes_Impactados": int(round(leads * 0.45)),
                    "Leads_Generados": leads,
                })
                mkt_id += 1
    df_fact_mkt = pd.DataFrame(mkt_rows)

    # Agg_Resumen_Inventario (Snapshot al 2026-06-30 para los 50 SKUs)
    sal_v = df_fact_almacen[df_fact_almacen["Tipo_Movimiento"] == "Salida Venta"].groupby("Codigo_Producto")["Cantidad_Salida"].sum().rename("Total_Salidas_Venta")
    dev_e = df_fact_almacen[df_fact_almacen["Tipo_Movimiento"] == "Entrada Devolución"].groupby("Codigo_Producto")["Cantidad_Entrada"].sum().rename("Total_Devoluciones")
    mer_q = df_fact_almacen[df_fact_almacen["Tipo_Movimiento"] == "Baja por Vencimiento"].groupby("Codigo_Producto")["Cantidad_Salida"].sum().rename("Total_Merma_Vencimiento")
    mer_c = df_fact_almacen[df_fact_almacen["Tipo_Movimiento"] == "Baja por Vencimiento"].groupby("Codigo_Producto")["Costo_Movimiento"].sum().rename("Costo_Merma_Vencimiento")
    ent_t = df_fact_almacen.groupby("Codigo_Producto").agg(
        Total_Entradas=("Cantidad_Entrada", "sum"),
        Total_Salidas_Globales=("Cantidad_Salida", "sum"),
        Cantidad_Movimientos=("ID_Movimiento", "count"),
    )

    df_res = df_dim_prod[[
        "Codigo_Producto", "Producto", "Categoria", "Clasificacion_Perecedero",
        "Vida_Util_Dias", "Rotacion_ABC", "Precio_Compra_Base", "Precio_Venta_Base",
        "Stock_Minimo", "Stock_Maximo",
    ]].copy()
    for s in (ent_t, sal_v, dev_e, mer_q, mer_c):
        df_res = df_res.merge(s, on="Codigo_Producto", how="left")
    for col in ["Total_Entradas", "Total_Salidas_Globales", "Total_Salidas_Venta", "Total_Devoluciones", "Total_Merma_Vencimiento", "Costo_Merma_Vencimiento"]:
        df_res[col] = df_res[col].fillna(0)

    df_res["Inventario_Final"] = (df_res["Total_Entradas"] - df_res["Total_Salidas_Globales"]).astype(int)
    df_res["Costo_Unitario_Cierre"] = df_res.apply(lambda r: round(r["Precio_Compra_Base"] * factor_inflacion_precio(FECHA_CORTE, r["Categoria"]), 2), axis=1)
    df_res["Precio_Venta_Cierre"] = df_res.apply(lambda r: round(r["Precio_Venta_Base"] * factor_inflacion_precio(FECHA_CORTE, r["Categoria"]), 2), axis=1)
    df_res["Costo_Inventario_Final"] = (df_res["Inventario_Final"] * df_res["Costo_Unitario_Cierre"]).round(2)
    df_res["Valor_Inventario_Venta"] = (df_res["Inventario_Final"] * df_res["Precio_Venta_Cierre"]).round(2)
    df_res["Costo_Merma_Vencimiento"] = df_res["Costo_Merma_Vencimiento"].round(2)
    venta_d_real = df_res["Total_Salidas_Venta"] / n_dias
    st_prom = (df_res["Stock_Minimo"] + df_res["Stock_Maximo"]) / 2.0
    df_res["Indice_Rotacion_Anual"] = ((df_res["Total_Salidas_Venta"] / (n_dias / 365.0)) / st_prom).round(2)
    df_res["Dias_Inventario_DOH"] = (df_res["Inventario_Final"] / venta_d_real.replace(0, np.nan)).fillna(0).round(1)
    df_res["Tasa_Merma_Pct"] = (df_res["Total_Merma_Vencimiento"] / df_res["Total_Entradas"].replace(0, np.nan)).fillna(0).round(4)
    df_res["Status_Stock_Cierre"] = df_res.apply(lambda r: clasificar_stock(int(r["Inventario_Final"]), int(r["Stock_Minimo"]), int(r["Stock_Maximo"])), axis=1)
    df_res = df_res.drop(columns=["Total_Salidas_Globales", "Precio_Compra_Base", "Precio_Venta_Base"])

    # Limpiamos columnas auxiliares internas `_` de las Dimensiones
    df_dim_ven = df_dim_ven_full[[c for c in df_dim_ven_full.columns if not c.startswith("_")]].copy()
    df_dim_cho = df_dim_cho_full[[c for c in df_dim_cho_full.columns if not c.startswith("_")]].copy()
    df_dim_cli = df_dim_cli_full[[c for c in df_dim_cli_full.columns if not c.startswith("_")]].copy()

    print(f"Generación completa finalizada en {time.time() - t0:.2f}s.")
    return {
        # 10 Dimensiones Conformadas
        "Dim_Calendario": df_dim_cal,
        "Dim_Geografia_RD": df_dim_geo,
        "Dim_Supervisores": df_dim_sup,
        "Dim_Vendedores": df_dim_ven,
        "Dim_Choferes": df_dim_cho,
        "Dim_Flota_Vehiculos": df_dim_flota,
        "Dim_Clientes": df_dim_cli,
        "Dim_Productos": df_dim_prod,
        "Dim_Empleados_RRHH": df_dim_emp,
        "Dim_Campanas_Marketing": df_dim_camp,
        # 9 Tablas de Hechos + 1 Snapshot Inventario
        "Fact_Visitas_Preventa": df_fact_visitas,
        "Fact_Pedidos": df_fact_pedidos,
        "Fact_Ventas": df_fact_ventas,
        "Fact_Entregas_Logistica": df_fact_entregas,
        "Fact_Produccion": df_fact_produccion,
        "Fact_Gestion_Almacen": df_fact_almacen,
        "Fact_Gestion_Cobros": df_fact_cobros,
        "Fact_Metas_Comerciales": df_fact_metas,
        "Fact_Nomina_RRHH": df_fact_nomina,
        "Fact_Marketing_Inversion": df_fact_mkt,
        "Agg_Resumen_Inventario": df_res,
    }
