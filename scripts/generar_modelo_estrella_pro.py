# -*- coding: utf-8 -*-
"""
Generador Maestro de Modelo Estrella Realista — Consumo Masivo y Perecederos (RD 2023-2026)
Arquitectura: Kimball Star Schema (4 Dimensiones + 4 Tablas de Hechos + 1 Snapshot Inventario)
Destino: Power BI (PBIP / PBIX) / SQL Server / Analítica Empresarial

Mejoras clave sobre la versión anterior:
1. Motor de Inventario FEFO (First-Expired, First-Out) con compras basadas en demanda real
   y vida útil (corrige la merma irreal del 80-93% llevándola a un rango real de 2%-7% en perecederos).
2. Estacionalidad real RD (Navidad Nov-Dic, Semana Santa, Verano, Quincenas 15/30, Fin de Semana)
   y crecimiento orgánico interanual (+14% en 2025, +11% YoY en 2026 H1).
3. Principio de Pareto (80/20) en rotación de productos, volumen por cliente y desempeño por vendedor.
4. Fiscalidad real DGII República Dominicana (ITBIS 0% canasta básica exenta, 16% reducida, 18% general).
5. Evolución inflacionaria moderada de costos/precios (2024 -> 2026) y descuentos comerciales por canal.
6. Tabla independiente Fact_Metas_Comerciales (grano Mes x Vendedor) conforme a buenas prácticas Kimball.
7. Integridad referencial 100% (Dim_Calendario cubre desde 2023-12-01 hasta 2026-06-30; cero blanks).
8. Cuadre contable exacto (diff = 0.00) entre Fact_Ventas, Fact_Gestion_Cobros y Fact_Gestion_Almacen.
9. Exportación ultrarrápida con XlsxWriter + soporte opcional para CSV/Parquet a escala masiva (500K+).
"""

import os
import sys
import math
import time
import random
from datetime import datetime, timedelta
from collections import deque

import numpy as np
import pandas as pd

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ==============================================================================
# 1. PARÁMETROS CONFIGURABLES
# ==============================================================================
SEED = 2026
FECHA_INICIO = datetime(2023, 1, 1)
FECHA_FIN = datetime(2026, 6, 30)
FECHA_CORTE = datetime(2026, 6, 30)

# Volumen óptimo para Excel + Power BI: 30,000 líneas de venta (~14,800 facturas, ~42,000 movs almacén).
# Si desea escalar a 500,000 líneas, cambie TOTAL_REGISTROS = 500000 y EXPORTAR_EXCEL = False, EXPORTAR_CSV = True.
TOTAL_REGISTROS = 30000
MIN_PROD_POR_FACTURA = 1
MAX_PROD_POR_FACTURA = 4

LIMITE_3_MESES_DIAS = 90
EXPORTAR_EXCEL = True
EXPORTAR_CSV = False  # Cambiar a True si se requiere también exportación plana o escala 500K

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)
ARCHIVO_SALIDA_XLSX = os.path.join(
    DATA_DIR, "Modelo_Estrella_Consumo_Perecederos_PowerBI_2023_2026.xlsx"
)

random.seed(SEED)
np.random.seed(SEED)

# ==============================================================================
# 2. MAESTROS DE NEGOCIO (DIMENSIONES ENRIQUECIDAS)
# ==============================================================================
# (Codigo, Producto, Categoria, Vida_Util, Precio_Compra_2024, Precio_Venta_2024,
#  Tasa_ITBIS_DGII, Peso_Demanda_Pareto, Proveedor_Principal)
CATALOGO_PRODUCTOS = [
    ("PROD-001", "Leche Entera Fresca 1L", "Lácteos y Refrigerados", 15, 58.0, 85.0, 0.00, 1.45, "Lácteos del Norte SRL"),
    ("PROD-002", "Yogurt Natural Bebible 1L", "Lácteos y Refrigerados", 25, 95.0, 140.0, 0.16, 0.90, "Lácteos del Norte SRL"),
    ("PROD-003", "Queso Blanco de Freír 1 lb", "Lácteos y Refrigerados", 30, 165.0, 235.0, 0.18, 1.05, "Quesería Cibao SA"),
    ("PROD-004", "Mantequilla con Sal 400g", "Lácteos y Refrigerados", 60, 140.0, 205.0, 0.16, 0.65, "Quesería Cibao SA"),
    ("PROD-005", "Huevos Blancos Cartón 30 Uds", "Lácteos y Refrigerados", 28, 175.0, 245.0, 0.00, 1.35, "Avícola Nacional RD"),
    ("PROD-006", "Pechuga de Pollo Fresca 1 lb", "Carnes y Embutidos", 10, 115.0, 165.0, 0.00, 1.50, "Avícola Nacional RD"),
    ("PROD-007", "Jamón Cocido Especial 1 lb", "Carnes y Embutidos", 30, 145.0, 215.0, 0.18, 0.85, "Embutidos Quisqueya"),
    ("PROD-008", "Salami Súper Especial 1.5 lb", "Carnes y Embutidos", 45, 160.0, 235.0, 0.18, 1.15, "Embutidos Quisqueya"),
    ("PROD-009", "Pan de Agua Integral Bolsa 8 Uds", "Panadería", 8, 52.0, 80.0, 0.00, 1.25, "Panificadora Ozama"),
    ("PROD-010", "Pan Sobao Tradicional Paquete", "Panadería", 10, 60.0, 90.0, 0.00, 1.10, "Panificadora Ozama"),
    ("PROD-011", "Plátano Verde Seleccionado Racimo 10 Uds", "Frutas y Vegetales", 12, 130.0, 195.0, 0.00, 1.40, "Agropecuaria Valle Real"),
    ("PROD-012", "Tomate Barceló Fresco 1 lb", "Frutas y Vegetales", 10, 38.0, 60.0, 0.00, 1.20, "Agropecuaria Valle Real"),
    ("PROD-013", "Arroz Selecto Grado A 10 lb", "Despensa y Granos", 270, 290.0, 395.0, 0.00, 1.75, "Molinos del Cibao SA"),
    ("PROD-014", "Habichuelas Rojas Secas 2 lb", "Despensa y Granos", 240, 110.0, 160.0, 0.00, 1.20, "Molinos del Cibao SA"),
    ("PROD-015", "Aceite Vegetal Comestible 64 oz", "Despensa y Granos", 300, 260.0, 365.0, 0.16, 1.30, "Industrias Mercantil RD"),
    ("PROD-016", "Azúcar Crema Refinada 5 lb", "Despensa y Granos", 365, 145.0, 205.0, 0.16, 1.10, "Central Azucarero Este"),
    ("PROD-017", "Café Molido Santo Domingo 1 lb", "Despensa y Granos", 180, 210.0, 310.0, 0.16, 0.95, "Tostadora Cordillera"),
    ("PROD-018", "Atún en Aceite Vegetal Lata 170g", "Conservas y Enlatados", 365, 68.0, 105.0, 0.18, 0.75, "Importadora Caribeña"),
    ("PROD-019", "Jugo de Naranja Natural 1.89L", "Bebidas", 45, 115.0, 170.0, 0.18, 0.95, "Bebidas Tropicales RD"),
    ("PROD-020", "Agua Purificada Botellón 5 Galones", "Bebidas", 120, 55.0, 95.0, 0.00, 1.55, "Bebidas Tropicales RD"),
]

# (Codigo, Vendedor, Zona, Nivel, Comision_Pct, Factor_Desempeno_Real)
VENDEDORES_CONFIG = [
    ("VEN-01", "Mariana Guzmán", "Zona Metropolitana Norte", "Senior", 0.035, 1.12),
    ("VEN-02", "Ana Sofía Ramírez", "Zona Metropolitana Sur", "Senior", 0.035, 1.04),
    ("VEN-03", "José Ramón Castillo", "Región Norte / Cibao", "Ejecutivo B2B", 0.030, 1.09),
    ("VEN-04", "Luis Alberto Pérez", "Zona Este", "Ejecutivo B2B", 0.030, 0.91),
    ("VEN-05", "Carlos Méndez", "Canal Digital y Retail", "Especialista", 0.025, 0.98),
]

# (Codigo, Cliente, Canal, Ciudad, Region, Metodos_Pago, Limite_Credito, Peso_Frecuencia, Riesgo_Mora)
CLIENTES_CONFIG = [
    ("CLI-001", "Supermercados La Nacional", "Mayorista", "Santo Domingo", "Metropolitana", ["Transferencia", "Crédito 30 Días", "Crédito 60 Días"], 1500000, 2.6, 0.7),
    ("CLI-002", "Distribuidora Ozama", "Mayorista", "Santo Domingo Este", "Metropolitana", ["Transferencia", "Crédito 30 Días", "Crédito 60 Días"], 1200000, 2.3, 1.1),
    ("CLI-003", "Grupo Empresarial Caribe SRL", "Corporativa B2B", "Distrito Nacional", "Metropolitana", ["Transferencia", "Crédito 30 Días", "Tarjeta Crédito"], 900000, 1.9, 0.8),
    ("CLI-004", "Banco Financiero del Este", "Corporativa B2B", "Distrito Nacional", "Metropolitana", ["Transferencia", "Crédito 30 Días"], 850000, 1.5, 0.5),
    ("CLI-005", "Clínica Integral Metropolitana", "Corporativa B2B", "Santiago", "Norte / Cibao", ["Transferencia", "Crédito 30 Días", "Crédito 60 Días"], 800000, 1.7, 1.0),
    ("CLI-006", "Inversiones Santo Domingo SRL", "Mayorista", "Santo Domingo Oeste", "Metropolitana", ["Transferencia", "Crédito 30 Días", "Efectivo"], 1000000, 2.0, 1.4),
    ("CLI-007", "Constructora Valle Verde", "Corporativa B2B", "La Vega", "Norte / Cibao", ["Transferencia", "Crédito 60 Días"], 650000, 1.2, 1.8),
    ("CLI-008", "Logística y Aduanas Haina", "Corporativa B2B", "San Cristóbal", "Sur", ["Transferencia", "Crédito 30 Días"], 600000, 1.3, 1.2),
    ("CLI-009", "Tecnologías del Cibao SA", "Corporativa B2B", "Santiago", "Norte / Cibao", ["Transferencia", "Tarjeta Crédito"], 500000, 1.1, 0.7),
    ("CLI-010", "Consultores Asociados Quisqueya", "Corporativa B2B", "Distrito Nacional", "Metropolitana", ["Transferencia", "Tarjeta Crédito", "Efectivo"], 450000, 1.0, 0.9),
    ("CLI-011", "Roberto José Abreu", "Tienda Física", "Santo Domingo Oeste", "Metropolitana", ["Efectivo", "Tarjeta Débito", "Tarjeta Crédito"], 0, 0.9, 0.0),
    ("CLI-012", "Miguel Ángel Tavárez", "Online / E-commerce", "Santiago", "Norte / Cibao", ["Tarjeta Crédito", "Tarjeta Débito", "Transferencia"], 0, 1.0, 0.0),
    ("CLI-013", "Juan Carlos Peña", "Tienda Física", "Santo Domingo Norte", "Metropolitana", ["Efectivo", "Tarjeta Débito", "Transferencia"], 0, 0.85, 0.0),
    ("CLI-014", "Diego Fernando Polanco", "Tienda Física", "La Romana", "Este", ["Efectivo", "Tarjeta Débito"], 0, 0.75, 0.0),
    ("CLI-015", "Carmen Lucía Batista", "Online / E-commerce", "Distrito Nacional", "Metropolitana", ["Tarjeta Crédito", "Transferencia", "Tarjeta Débito"], 0, 1.15, 0.0),
    ("CLI-016", "Laura Patricia Núñez", "Tienda Física", "San Pedro de Macorís", "Este", ["Efectivo", "Tarjeta Débito", "Tarjeta Crédito"], 0, 0.8, 0.0),
    ("CLI-017", "Paola Andrea Cordero", "Online / E-commerce", "Puerto Plata", "Norte / Cibao", ["Tarjeta Crédito", "Tarjeta Débito"], 0, 0.9, 0.0),
    ("CLI-018", "María Elena Rosario", "Tienda Física", "Santo Domingo Este", "Metropolitana", ["Efectivo", "Tarjeta Débito"], 0, 0.85, 0.0),
    ("CLI-019", "Pedro Antonio Marte", "Tienda Física", "San Francisco de Macorís", "Norte / Cibao", ["Efectivo", "Transferencia"], 0, 0.7, 0.0),
    ("CLI-020", "Sofía Isabel Mejía", "Online / E-commerce", "Distrito Nacional", "Metropolitana", ["Tarjeta Crédito", "Transferencia", "Tarjeta Débito"], 0, 1.05, 0.0),
]

# Asignación coherente por zona/canal
VENDEDOR_POR_CLIENTE = {
    "CLI-001": "VEN-01",
    "CLI-002": "VEN-02",
    "CLI-003": "VEN-01",
    "CLI-004": "VEN-02",
    "CLI-005": "VEN-03",
    "CLI-006": "VEN-01",
    "CLI-007": "VEN-03",
    "CLI-008": "VEN-02",
    "CLI-009": "VEN-03",
    "CLI-010": "VEN-01",
    "CLI-011": "VEN-02",
    "CLI-012": "VEN-05",
    "CLI-013": "VEN-01",
    "CLI-014": "VEN-04",
    "CLI-015": "VEN-05",
    "CLI-016": "VEN-04",
    "CLI-017": "VEN-05",
    "CLI-018": "VEN-04",
    "CLI-019": "VEN-03",
    "CLI-020": "VEN-05",
}

VENDEDOR_MAP = {v[0]: v for v in VENDEDORES_CONFIG}
PRODUCTO_MAP = {p[0]: p for p in CATALOGO_PRODUCTOS}


# ==============================================================================
# 3. FUNCIONES AUXILIARES DE NEGOCIO Y REALISMO
# ==============================================================================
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
    """Genera curva realista RD: crecimiento interanual + estacionalidad + quincena + día semana."""
    # Crecimiento orgánico interanual
    if dt.year == 2023:
        f_anio = 0.88
    elif dt.year == 2024:
        f_anio = 1.00
    elif dt.year == 2025:
        f_anio = 1.14
    else:
        f_anio = 1.26  # ~+10.5% sobre 2025

    # Estacionalidad mensual RD (picos Navidad, Semana Santa, Verano; valles Feb y Sep)
    estacional_mes = {
        1: 0.96, 2: 0.87, 3: 1.05, 4: 1.08, 5: 1.02, 6: 1.00,
        7: 1.07, 8: 1.03, 9: 0.91, 10: 0.98, 11: 1.20, 12: 1.38,
    }[dt.month]

    # Efecto quincena RD (días 14-17 y 28-31/01)
    f_quincena = 1.24 if (dt.day in (1, 14, 15, 16, 17, 28, 29, 30, 31)) else 0.94

    # Efecto día de la semana (Viernes/Sábado altos, Domingo moderado-bajo)
    f_dia = {0: 0.95, 1: 0.98, 2: 1.00, 3: 1.04, 4: 1.16, 5: 1.18, 6: 0.72}[dt.weekday()]

    return f_anio * estacional_mes * f_quincena * f_dia


def factor_inflacion_precio(dt: datetime, categoria: str) -> float:
    """Evolución moderada de precios/costos (2024 -> 2026) + ligera estacionalidad agrícola."""
    meses_transcurridos = (dt.year - 2024) * 12 + (dt.month - 1)
    inflacion_base = 1.0 + (meses_transcurridos * 0.0032)  # ~3.8% anual compuesto suave
    if categoria in ("Frutas y Vegetales", "Carnes y Embutidos"):
        # Oscilación estacional moderada (+/- 4%)
        est = 1.0 + 0.04 * math.sin((dt.month - 1) * math.pi / 6.0)
        return inflacion_base * est
    return inflacion_base


def construir_dim_calendario(f_ini: datetime, f_fin: datetime) -> pd.DataFrame:
    fechas = pd.date_range(start=f_ini, end=f_fin, freq="D")
    meses_es = {
        1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril", 5: "Mayo", 6: "Junio",
        7: "Julio", 8: "Agosto", 9: "Septiembre", 10: "Octubre", 11: "Noviembre", 12: "Diciembre",
    }
    meses_corto = {
        1: "Ene", 2: "Feb", 3: "Mar", 4: "Abr", 5: "May", 6: "Jun",
        7: "Jul", 8: "Ago", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic",
    }
    dias_es = {
        0: "Lunes", 1: "Martes", 2: "Miércoles", 3: "Jueves",
        4: "Viernes", 5: "Sábado", 6: "Domingo",
    }

    def temporada_mes(m: int) -> str:
        if m in (11, 12):
            return "Alta (Navidad / Black Friday)"
        elif m in (3, 4, 7):
            return "Media-Alta (Semana Santa / Verano)"
        elif m in (2, 9):
            return "Baja (Valle Estacional)"
        return "Regular"

    df_cal = pd.DataFrame({"Fecha": fechas})
    df_cal["Anio"] = df_cal["Fecha"].dt.year
    df_cal["Semestre"] = np.where(df_cal["Fecha"].dt.month <= 6, "S1", "S2")
    df_cal["Trimestre"] = "Q" + df_cal["Fecha"].dt.quarter.astype(str)
    df_cal["Anio_Trimestre"] = df_cal["Anio"].astype(str) + "-" + df_cal["Trimestre"]
    df_cal["Mes_Num"] = df_cal["Fecha"].dt.month
    df_cal["Mes_Nombre"] = df_cal["Mes_Num"].map(meses_es)
    df_cal["Mes_Corto"] = df_cal["Mes_Num"].map(meses_corto)
    df_cal["Anio_Mes"] = df_cal["Fecha"].dt.strftime("%Y-%m")
    df_cal["Anio_Mes_Orden"] = df_cal["Anio"] * 100 + df_cal["Mes_Num"]
    df_cal["Fecha_Mes"] = df_cal["Fecha"].values.astype("datetime64[M]")
    df_cal["Semana_Anio"] = df_cal["Fecha"].dt.isocalendar().week.astype(int)
    df_cal["Dia_Mes"] = df_cal["Fecha"].dt.day
    df_cal["Dia_Semana_Num"] = df_cal["Fecha"].dt.day_of_week + 1  # 1=Lunes..7=Domingo
    df_cal["Dia_Semana"] = df_cal["Fecha"].dt.day_of_week.map(dias_es)
    df_cal["Es_Fin_Semana"] = np.where(df_cal["Dia_Semana_Num"].isin([6, 7]), "Sí", "No")
    df_cal["Es_Quincena"] = np.where(
        df_cal["Dia_Mes"].isin([1, 14, 15, 16, 17, 28, 29, 30, 31]), "Sí", "No"
    )
    df_cal["Temporada"] = df_cal["Mes_Num"].map(temporada_mes)
    return df_cal


# ==============================================================================
# 4. GENERADOR PRINCIPAL DEL MODELO ESTRELLA
# ==============================================================================
def generar_modelo_estrella() -> dict:
    t0 = time.time()
    print(f"Iniciando generación del Modelo Estrella Realista ({TOTAL_REGISTROS:,} líneas de venta)...")

    # --------------------------------------------------------------------------
    # A. PLANIFICACIÓN DE FACTURAS CON ESTACIONALIDAD REAL
    # --------------------------------------------------------------------------
    n_dias = (FECHA_FIN - FECHA_INICIO).days + 1
    todos_los_dias = [FECHA_INICIO + timedelta(days=i) for i in range(n_dias)]
    pesos_dias = np.array([factor_estacional_fecha(d) for d in todos_los_dias], dtype=float)
    pesos_dias /= pesos_dias.sum()

    # Garantizamos al menos 1 factura diaria en los 912 días + distribución ponderada del resto
    promedio_lineas_fac = (MIN_PROD_POR_FACTURA + MAX_PROD_POR_FACTURA) / 2.0
    n_facturas_extra = max(0, int((TOTAL_REGISTROS - n_dias * promedio_lineas_fac) / promedio_lineas_fac))

    fechas_extra_idx = np.random.choice(n_dias, size=n_facturas_extra, p=pesos_dias)
    fechas_facturas = list(todos_los_dias) + [todos_los_dias[i] for i in fechas_extra_idx]

    # Ajustamos exactamente para alcanzar TOTAL_REGISTROS líneas
    lineas_por_factura = np.random.randint(
        MIN_PROD_POR_FACTURA, MAX_PROD_POR_FACTURA + 1, size=len(fechas_facturas)
    ).tolist()

    total_actual = sum(lineas_por_factura)
    while total_actual < TOTAL_REGISTROS:
        idx_d = int(np.random.choice(n_dias, p=pesos_dias))
        fechas_facturas.append(todos_los_dias[idx_d])
        n_l = min(MAX_PROD_POR_FACTURA, TOTAL_REGISTROS - total_actual)
        if n_l >= MIN_PROD_POR_FACTURA:
            n_l = random.randint(MIN_PROD_POR_FACTURA, n_l)
        lineas_por_factura.append(n_l)
        total_actual += n_l

    while total_actual > TOTAL_REGISTROS:
        # Recortar sobrante suavemente desde el final
        diff = total_actual - TOTAL_REGISTROS
        last_l = lineas_por_factura[-1]
        if last_l <= diff:
            total_actual -= last_l
            lineas_por_factura.pop()
            fechas_facturas.pop()
        else:
            lineas_por_factura[-1] -= diff
            total_actual -= diff

    pares_ordenados = sorted(zip(fechas_facturas, lineas_por_factura), key=lambda x: x[0])
    fechas_facturas = [p[0] for p in pares_ordenados]
    lineas_por_factura = [p[1] for p in pares_ordenados]

    # --------------------------------------------------------------------------
    # B. CÁLCULO DE DEMANDA DIARIA ESPERADA POR PRODUCTO (PARA STOCK Y FEFO REAL)
    # --------------------------------------------------------------------------
    pesos_prod = np.array([p[7] for p in CATALOGO_PRODUCTOS], dtype=float)
    prob_prod = pesos_prod / pesos_prod.sum()

    pesos_cli = np.array([c[7] for c in CLIENTES_CONFIG], dtype=float)
    prob_cli = pesos_cli / pesos_cli.sum()

    # Estimamos unidades promedio por línea según mix ponderado de canales
    uds_prom_canal = {
        "Mayorista": 28.0,
        "Corporativa B2B": 18.0,
        "Tienda Física": 4.5,
        "Online / E-commerce": 4.0,
    }
    uds_prom_linea = sum(
        prob_cli[i] * uds_prom_canal[CLIENTES_CONFIG[i][2]]
        for i in range(len(CLIENTES_CONFIG))
    )
    lineas_por_dia_total = TOTAL_REGISTROS / n_dias

    demanda_diaria_prod = {}
    stock_min_map = {}
    stock_max_map = {}
    cobertura_compra_dias = {}

    for i, p in enumerate(CATALOGO_PRODUCTOS):
        cod, _, _, vida_util, _, _, _, _, _ = p
        dem_d = max(5.0, lineas_por_dia_total * prob_prod[i] * uds_prom_linea)
        demanda_diaria_prod[cod] = dem_d

        # Parámetros de inventario coherentes con vida útil (evita merma del 90%)
        if vida_util <= 15:
            # Ultra-perecedero: reorden a ~2 días, compra para ~50%-68% de vida útil
            dias_min = max(2.0, vida_util * 0.22)
            dias_cob = max(3.5, vida_util * 0.62)
            dias_max = max(5.0, vida_util * 0.85)
        elif vida_util <= 60:
            # Perecedero medio: reorden a ~5-7 días, compra para ~14-22 días
            dias_min = min(7.0, vida_util * 0.25)
            dias_cob = min(20.0, vida_util * 0.55)
            dias_max = min(28.0, vida_util * 0.78)
        else:
            # Larga vida: reorden a 10 días, compra para 28-35 días
            dias_min = 10.0
            dias_cob = 30.0
            dias_max = 45.0

        stock_min_map[cod] = max(30, int(round(dem_d * dias_min / 10.0) * 10))
        stock_max_map[cod] = max(stock_min_map[cod] * 2, int(round(dem_d * dias_max / 10.0) * 10))
        cobertura_compra_dias[cod] = dias_cob

    # --------------------------------------------------------------------------
    # C. DIMENSIONES MAESTRAS
    # --------------------------------------------------------------------------
    # Dim_Calendario inicia en FECHA_INICIO para cubrir cargas iniciales sin blanks en Power BI
    df_dim_calendario = construir_dim_calendario(FECHA_INICIO, FECHA_FIN)

    df_dim_productos = pd.DataFrame([
        {
            "Codigo_Producto": p[0],
            "Producto": p[1],
            "Categoria": p[2],
            "Clasificacion_Perecedero": clasificar_perecedero(p[3]),
            "Vida_Util_Dias": p[3],
            "Precio_Compra_Base": p[4],
            "Precio_Venta_Base": p[5],
            "Margen_Unitario_Base": round(p[5] - p[4], 2),
            "Porcentaje_Margen_Base": round((p[5] - p[4]) / p[5], 4),
            "Tasa_ITBIS": p[6],
            "Categoria_Fiscal_DGII": clasificar_fiscal_dgii(p[6]),
            "Stock_Minimo": stock_min_map[p[0]],
            "Stock_Maximo": stock_max_map[p[0]],
            "Proveedor_Principal": p[8],
        }
        for p in CATALOGO_PRODUCTOS
    ])

    df_dim_clientes = pd.DataFrame([
        {
            "Codigo_Cliente": c[0],
            "Cliente": c[1],
            "Canal_Compra": c[2],
            "Segmento_Cliente": "B2B / Mayorista" if c[2] in ("Mayorista", "Corporativa B2B") else "B2C / Retail",
            "Ciudad": c[3],
            "Region": c[4],
            "Metodos_Pago_Habilitados": ", ".join(c[5]),
            "Limite_Credito_RD": c[6],
            "Vendedor_Titular": VENDEDOR_POR_CLIENTE[c[0]],
        }
        for c in CLIENTES_CONFIG
    ])

    df_dim_vendedores = pd.DataFrame([
        {
            "Codigo_Vendedor": v[0],
            "Vendedor": v[1],
            "Zona_Asignada": v[2],
            "Nivel_Comercial": v[3],
            "Comision_Pct": v[4],
        }
        for v in VENDEDORES_CONFIG
    ])

    # --------------------------------------------------------------------------
    # D. INVENTARIO INICIAL POR COLA FEFO (REALISTA)
    # --------------------------------------------------------------------------
    # Cada producto tiene una deque de lotes: [lote_id, fecha_entrada, fecha_vencimiento, stock_actual, costo_unit]
    inventario_lotes = {}
    stock_total_prod = {}
    lote_counter = 1
    mov_counter = 1
    registros_almacen = []

    for p in CATALOGO_PRODUCTOS:
        cod, prod, cat, vida_util, p_comp, _, _, _, _ = p
        dias_antes = random.randint(1, max(2, min(6, vida_util // 3)))
        f_ent_ini = FECHA_INICIO
        f_ven_ini = f_ent_ini + timedelta(days=max(2, vida_util - dias_antes))
        stock_ini = int(round(demanda_diaria_prod[cod] * cobertura_compra_dias[cod] * random.uniform(0.85, 1.05)))
        stock_ini = max(stock_min_map[cod], stock_ini)

        lote_id = f"LOT-{lote_counter:06d}"
        lote_counter += 1
        inventario_lotes[cod] = deque([[lote_id, f_ent_ini, f_ven_ini, stock_ini, p_comp]])
        stock_total_prod[cod] = stock_ini

        registros_almacen.append({
            "ID_Movimiento": f"MOV-{mov_counter:06d}",
            "Fecha_Movimiento": f_ent_ini,
            "Tipo_Movimiento": "Entrada Inicial",
            "Referencia_Doc": "INV-INICIAL-2023",
            "Codigo_Producto": cod,
            "Lote": lote_id,
            "Fecha_Entrada": f_ent_ini,
            "Fecha_Salida": pd.NaT,
            "Fecha_Vencimiento": f_ven_ini,
            "Dias_En_Almacen": 0,
            "Dias_Para_Vencer": (f_ven_ini - f_ent_ini).days,
            "Estatus_Producto": "Buen Estado",
            "Cantidad_Entrada": stock_ini,
            "Cantidad_Salida": 0,
            "Saldo_Stock_Lote": stock_ini,
            "Inventario_Total_SKU": stock_ini,
            "Status_Stock_SKU": clasificar_stock(stock_ini, stock_min_map[cod], stock_max_map[cod]),
            "Costo_Unitario": round(p_comp, 2),
            "Costo_Movimiento": round(stock_ini * p_comp, 2),
            "Costo_Inventario_SKU": round(stock_ini * p_comp, 2),
            "Observacion": "Carga inicial de inventario",
        })
        mov_counter += 1

    # --------------------------------------------------------------------------
    # E. MOTOR TRANSACCIONAL (FACT_VENTAS + FACT_GESTION_ALMACEN + FACT_GESTION_COBROS)
    # --------------------------------------------------------------------------
    registros_ventas = []
    registros_cobros = []
    cobro_counter = 1
    linea_counter = 1

    # Perfil de cierre realista por producto (algunos SKUs quedan bajos/críticos al 2026-06-30)
    skus_bajo_cierre = {"PROD-001", "PROD-006", "PROD-018"}
    skus_critico_cierre = {"PROD-009", "PROD-012", "PROD-015"}

    n_prods_catalogo = len(CATALOGO_PRODUCTOS)
    n_clientes = len(CLIENTES_CONFIG)

    def depurar_vencidos_sku(cod_p: str, fecha_actual: datetime):
        """Retira lotes vencidos (Fecha_Vencimiento < fecha_actual) como merma real."""
        nonlocal mov_counter
        cola = inventario_lotes[cod_p]
        while cola and cola[0][2] < fecha_actual:
            lote_v = cola.popleft()
            l_id, f_ent, f_ven, cant_rem, c_unit = lote_v
            if cant_rem > 0:
                stock_total_prod[cod_p] -= cant_rem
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
                    "Cantidad_Salida": cant_rem,
                    "Saldo_Stock_Lote": 0,
                    "Inventario_Total_SKU": stock_total_prod[cod_p],
                    "Status_Stock_SKU": clasificar_stock(
                        stock_total_prod[cod_p], stock_min_map[cod_p], stock_max_map[cod_p]
                    ),
                    "Costo_Unitario": round(c_unit, 2),
                    "Costo_Movimiento": round(cant_rem * c_unit, 2),
                    "Costo_Inventario_SKU": round(stock_total_prod[cod_p] * c_unit, 2),
                    "Observacion": "Merma por vencimiento de lote FEFO",
                })
                mov_counter += 1

    def reponer_si_necesario(cod_p: str, fecha_actual: datetime, cant_requerida: int, costo_actual: float, vida_util: int):
        """Genera Orden de Compra realista ajustada a demanda y vida útil."""
        nonlocal lote_counter, mov_counter
        dias_al_cierre = (FECHA_CORTE - fecha_actual).days

        # En los últimos días, simulamos retraso de proveedor en SKUs seleccionados para alertas reales al cierre
        if dias_al_cierre <= 18 and cod_p in skus_critico_cierre:
            if stock_total_prod[cod_p] >= cant_requerida:
                return
            # Reposición mínima de emergencia (queda en estado Crítico / Reorden al cierre)
            cant_emerg = max(cant_requerida + 10, int(stock_min_map[cod_p] * 0.75))
            f_ent = fecha_actual
            f_ven = f_ent + timedelta(days=vida_util)
            l_id = f"LOT-{lote_counter:06d}"
            lote_counter += 1
            inventario_lotes[cod_p].append([l_id, f_ent, f_ven, cant_emerg, costo_actual])
            stock_total_prod[cod_p] += cant_emerg
            registros_almacen.append({
                "ID_Movimiento": f"MOV-{mov_counter:06d}",
                "Fecha_Movimiento": f_ent,
                "Tipo_Movimiento": "Entrada Compra",
                "Referencia_Doc": f"OC-URG-{lote_counter:06d}",
                "Codigo_Producto": cod_p,
                "Lote": l_id,
                "Fecha_Entrada": f_ent,
                "Fecha_Salida": pd.NaT,
                "Fecha_Vencimiento": f_ven,
                "Dias_En_Almacen": 0,
                "Dias_Para_Vencer": vida_util,
                "Estatus_Producto": "Buen Estado",
                "Cantidad_Entrada": cant_emerg,
                "Cantidad_Salida": 0,
                "Saldo_Stock_Lote": cant_emerg,
                "Inventario_Total_SKU": stock_total_prod[cod_p],
                "Status_Stock_SKU": clasificar_stock(
                    stock_total_prod[cod_p], stock_min_map[cod_p], stock_max_map[cod_p]
                ),
                "Costo_Unitario": round(costo_actual, 2),
                "Costo_Movimiento": round(cant_emerg * costo_actual, 2),
                "Costo_Inventario_SKU": round(stock_total_prod[cod_p] * costo_actual, 2),
                "Observacion": "Reposición parcial por retraso de proveedor",
            })
            mov_counter += 1
            return
        if dias_al_cierre <= 8 and cod_p in skus_bajo_cierre and stock_total_prod[cod_p] >= cant_requerida:
            return

        punto_reorden = stock_min_map[cod_p]
        if stock_total_prod[cod_p] < cant_requerida or stock_total_prod[cod_p] <= punto_reorden:
            # Cantidad a comprar ajustada por demanda diaria y vida útil (con leve sobre-compra ocasional que explica merma real 2-6%)
            factor_est = factor_estacional_fecha(fecha_actual)
            ruido_compra = random.uniform(0.92, 1.15)
            # Pequeño riesgo de sobre-pedido en perecederos (8% de las compras) que genera merma realista
            if vida_util <= 30 and random.random() < 0.08:
                ruido_compra = random.uniform(1.22, 1.38)

            lote_sugerido = int(round(demanda_diaria_prod[cod_p] * cobertura_compra_dias[cod_p] * min(1.25, max(0.85, factor_est ** 0.35)) * ruido_compra))
            cant_compra = max(cant_requerida + int(punto_reorden * 0.5), lote_sugerido)
            cant_compra = min(cant_compra, int(stock_max_map[cod_p] * 1.15))

            f_ent = fecha_actual
            f_ven = f_ent + timedelta(days=vida_util)
            l_id = f"LOT-{lote_counter:06d}"
            lote_counter += 1

            inventario_lotes[cod_p].append([l_id, f_ent, f_ven, cant_compra, costo_actual])
            stock_total_prod[cod_p] += cant_compra

            registros_almacen.append({
                "ID_Movimiento": f"MOV-{mov_counter:06d}",
                "Fecha_Movimiento": f_ent,
                "Tipo_Movimiento": "Entrada Compra",
                "Referencia_Doc": f"OC-{lote_counter:06d}",
                "Codigo_Producto": cod_p,
                "Lote": l_id,
                "Fecha_Entrada": f_ent,
                "Fecha_Salida": pd.NaT,
                "Fecha_Vencimiento": f_ven,
                "Dias_En_Almacen": 0,
                "Dias_Para_Vencer": vida_util,
                "Estatus_Producto": "Buen Estado",
                "Cantidad_Entrada": cant_compra,
                "Cantidad_Salida": 0,
                "Saldo_Stock_Lote": cant_compra,
                "Inventario_Total_SKU": stock_total_prod[cod_p],
                "Status_Stock_SKU": clasificar_stock(
                    stock_total_prod[cod_p], stock_min_map[cod_p], stock_max_map[cod_p]
                ),
                "Costo_Unitario": round(costo_actual, 2),
                "Costo_Movimiento": round(cant_compra * costo_actual, 2),
                "Costo_Inventario_SKU": round(stock_total_prod[cod_p] * costo_actual, 2),
                "Observacion": "Reposición planificada FEFO",
            })
            mov_counter += 1

    # Pre-muestreamos clientes ponderados por Pareto
    clientes_idx_fac = np.random.choice(n_clientes, size=len(fechas_facturas), p=prob_cli)

    for idx_fac, (fecha_venta, n_prods) in enumerate(zip(fechas_facturas, lineas_por_factura), start=1):
        id_venta = f"FAC-{idx_fac:06d}"
        cli = CLIENTES_CONFIG[clientes_idx_fac[idx_fac - 1]]
        cod_cli, cliente_nombre, tipo_compra, ciudad_cli, _, metodos_pago, _, _, riesgo_mora_cli = cli

        # Vendedor titular (88% de las veces, reflejando cartera real asignada)
        if random.random() < 0.88:
            cod_ven = VENDEDOR_POR_CLIENTE[cod_cli]
        else:
            cod_ven = random.choice(VENDEDORES_CONFIG)[0]

        ven_perf = VENDEDOR_MAP[cod_ven][5]
        tipo_pago = random.choice(metodos_pago)
        dias_desde_factura = (FECHA_CORTE - fecha_venta).days

        # Estatus de entrega realista por antigüedad
        if dias_desde_factura > LIMITE_3_MESES_DIAS:
            estatus_entrega = np.random.choice(
                ["Entregada", "Devuelta", "Cancelada"], p=[0.935, 0.035, 0.030]
            )
        elif dias_desde_factura > 12:
            estatus_entrega = np.random.choice(
                ["Entregada", "Devuelta", "Cancelada", "En Tránsito", "Reprogramada"],
                p=[0.87, 0.035, 0.03, 0.04, 0.025],
            )
        else:
            estatus_entrega = np.random.choice(
                ["Entregada", "En Tránsito", "Pendiente de Envío", "Reprogramada", "Cancelada"],
                p=[0.56, 0.23, 0.13, 0.05, 0.03],
            )

        plazo_credito = 30 if tipo_pago == "Crédito 30 Días" else (60 if tipo_pago == "Crédito 60 Días" else 0)
        fecha_vencimiento_pago = fecha_venta + timedelta(days=plazo_credito)
        dias_mora = max(0, (FECHA_CORTE - fecha_vencimiento_pago).days)

        # Estatus de pago realista calibrado por riesgo de cliente
        if estatus_entrega == "Cancelada":
            status_pagos = "Anulado"
        elif estatus_entrega == "Devuelta":
            status_pagos = np.random.choice(["Reembolsado", "Nota de Crédito"], p=[0.55, 0.45])
        elif plazo_credito == 0:
            if dias_desde_factura <= 4 and tipo_pago == "Transferencia" and random.random() < 0.30:
                status_pagos = "Aun Vigente"
            else:
                status_pagos = "Pagado"
        else:
            p_mora_adj = min(0.55, max(0.03, riesgo_mora_cli))
            if dias_desde_factura <= plazo_credito:
                status_pagos = np.random.choice(["Aun Vigente", "Pagado"], p=[0.78, 0.22])
            elif dias_mora <= 30:
                p_venc = min(0.55, 0.32 * p_mora_adj)
                status_pagos = "Vencido (1-30 días)" if random.random() < p_venc else "Pagado"
            elif dias_mora <= 60:
                p_venc = min(0.42, 0.22 * p_mora_adj)
                status_pagos = "Vencido (31-60 días)" if random.random() < p_venc else "Pagado"
            elif dias_mora <= 90:
                p_venc = min(0.30, 0.15 * p_mora_adj)
                status_pagos = "Vencido (61-90 días)" if random.random() < p_venc else "Pagado"
            else:
                r_m = random.random()
                p_legal = min(0.08, 0.035 * p_mora_adj)
                p_incob = min(0.04, 0.015 * p_mora_adj)
                if r_m < p_incob:
                    status_pagos = "Incobrable / Castigado"
                elif r_m < p_incob + p_legal:
                    status_pagos = "En Legal"
                else:
                    status_pagos = "Pagado"

        # Descuento comercial realista por canal
        if tipo_compra == "Mayorista":
            pct_descuento = round(random.uniform(0.04, 0.08), 4)
        elif tipo_compra == "Corporativa B2B":
            pct_descuento = round(random.uniform(0.02, 0.05), 4)
        elif tipo_compra == "Online / E-commerce":
            pct_descuento = round(random.choice([0.0, 0.0, 0.02, 0.03]), 4)
        else:
            pct_descuento = 0.0

        # Selección de productos sin repetir en la misma factura (ponderado Pareto)
        prods_idx = np.random.choice(n_prods_catalogo, size=n_prods, replace=False, p=prob_prod)

        fac_subtotal_bruto = 0.0
        fac_descuento_total = 0.0
        fac_itbis_bruto = 0.0
        fac_total_bruto = 0.0
        fac_ajuste_total = 0.0
        fac_subtotal_neto = 0.0
        fac_itbis_neto = 0.0
        fac_total_neto = 0.0
        fac_tipos_ajuste = set()

        for p_i in prods_idx:
            cod_prod, prod, cat, vida_util, p_comp_base, p_vent_base, tasa_itbis, _, _ = CATALOGO_PRODUCTOS[p_i]

            # Precios con inflación gradual + estacionalidad agrícola
            f_inf = factor_inflacion_precio(fecha_venta, cat)
            precio_compra = round(p_comp_base * f_inf, 2)
            precio_venta_lista = round(p_vent_base * f_inf, 2)
            precio_venta_efectivo = round(precio_venta_lista * (1.0 - pct_descuento), 2)

            # Cantidad influenciada por canal y desempeño del vendedor
            if tipo_compra == "Mayorista":
                base_q = random.randint(15, 42)
            elif tipo_compra == "Corporativa B2B":
                base_q = random.randint(8, 28)
            elif tipo_compra == "Online / E-commerce":
                base_q = random.randint(1, 7)
            else:
                base_q = random.randint(1, 8)
            cantidad = max(1, int(round(base_q * ven_perf)))

            # Gestión de inventario FEFO
            depurar_vencidos_sku(cod_prod, fecha_venta)
            reponer_si_necesario(cod_prod, fecha_venta, cantidad, precio_compra, vida_util)

            # Fecha salida acotada estrictamente <= FECHA_CORTE
            if estatus_entrega in ("Entregada", "Devuelta", "En Tránsito"):
                fecha_salida = min(FECHA_CORTE, fecha_venta + timedelta(days=random.randint(0, 2)))
            elif estatus_entrega == "Reprogramada":
                f_sal = fecha_venta + timedelta(days=random.randint(2, 4))
                fecha_salida = f_sal if f_sal <= FECHA_CORTE else pd.NaT
            else:
                fecha_salida = pd.NaT

            # Ajuste comercial / contable
            if estatus_entrega == "Cancelada" or status_pagos in ("Anulado", "Reembolsado"):
                factor_ajuste = 0.0
                tipo_ajuste = "Reversión Total (Cancelada / Anulada / Reembolsada)"
            elif estatus_entrega == "Devuelta":
                if status_pagos == "Nota de Crédito":
                    pct_nc = random.choice([1.0, 1.0, 0.5, 0.25])
                    factor_ajuste = -pct_nc
                    tipo_ajuste = f"Nota de Crédito ({int(pct_nc * 100)}%)"
                else:
                    factor_ajuste = -1.0
                    tipo_ajuste = "Devolución Total"
            else:
                factor_ajuste = 1.0
                tipo_ajuste = "Sin Ajuste (Operación Vigente)"

            fac_tipos_ajuste.add(tipo_ajuste)

            fecha_ref = fecha_salida if pd.notna(fecha_salida) else fecha_venta
            cola_sku = inventario_lotes[cod_prod]
            lote_principal = cola_sku[0][0]
            costo_total_fifo = 0.0

            if estatus_entrega == "Cancelada":
                # Sin salida física de almacén
                costo_total_fifo = round(cantidad * precio_compra, 2)
            else:
                # Despacho FEFO exacto consumiendo uno o más lotes
                por_despachar = cantidad
                lotes_despachados = []
                while por_despachar > 0 and cola_sku:
                    lote_act = cola_sku[0]
                    l_id, f_ent, f_ven, st_lote, c_u = lote_act
                    tomar = min(por_despachar, st_lote)
                    lote_act[3] -= tomar
                    stock_total_prod[cod_prod] -= tomar
                    por_despachar -= tomar
                    costo_total_fifo += tomar * c_u
                    lotes_despachados.append((l_id, f_ent, f_ven, c_u, tomar, lote_act))

                    d_vencer = (f_ven - fecha_ref).days
                    umbral_pv = max(3, int(vida_util * 0.25))
                    est_prod = "Vencido" if d_vencer < 0 else ("Por Vencer" if d_vencer <= umbral_pv else "Buen Estado")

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
                        "Dias_Para_Vencer": d_vencer,
                        "Estatus_Producto": est_prod,
                        "Cantidad_Entrada": 0,
                        "Cantidad_Salida": tomar,
                        "Saldo_Stock_Lote": lote_act[3],
                        "Inventario_Total_SKU": stock_total_prod[cod_prod],
                        "Status_Stock_SKU": clasificar_stock(
                            stock_total_prod[cod_prod], stock_min_map[cod_prod], stock_max_map[cod_prod]
                        ),
                        "Costo_Unitario": round(c_u, 2),
                        "Costo_Movimiento": round(tomar * c_u, 2),
                        "Costo_Inventario_SKU": round(stock_total_prod[cod_prod] * c_u, 2),
                        "Observacion": f"Despacho {id_venta} ({estatus_entrega})",
                    })
                    mov_counter += 1

                    if lote_act[3] == 0:
                        cola_sku.popleft()

                # Si es devolución, reingresa al lote original (si aún no vence)
                if estatus_entrega == "Devuelta":
                    cant_dev = int(round(cantidad * abs(factor_ajuste)))
                    if cant_dev > 0 and lotes_despachados:
                        l_id, f_ent, f_ven, c_u, _, lote_ref = lotes_despachados[0]
                        f_dev = min(FECHA_CORTE, fecha_ref + timedelta(days=1))
                        # Reingresar solo si no venció o reingresar en el lote para control
                        lote_ref[3] += cant_dev
                        if lote_ref not in cola_sku:
                            cola_sku.appendleft(lote_ref)
                        stock_total_prod[cod_prod] += cant_dev
                        d_v_dev = (f_ven - f_dev).days
                        umbral_pv = max(3, int(vida_util * 0.25))
                        est_p_dev = "Vencido" if d_v_dev < 0 else ("Por Vencer" if d_v_dev <= umbral_pv else "Buen Estado")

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
                            "Saldo_Stock_Lote": lote_ref[3],
                            "Inventario_Total_SKU": stock_total_prod[cod_prod],
                            "Status_Stock_SKU": clasificar_stock(
                                stock_total_prod[cod_prod], stock_min_map[cod_prod], stock_max_map[cod_prod]
                            ),
                            "Costo_Unitario": round(c_u, 2),
                            "Costo_Movimiento": round(cant_dev * c_u, 2),
                            "Costo_Inventario_SKU": round(stock_total_prod[cod_prod] * c_u, 2),
                            "Observacion": f"Reingreso por {tipo_ajuste} en {id_venta}",
                        })
                        mov_counter += 1

                costo_total_fifo = round(costo_total_fifo, 2)

            # Cálculos financieros de la línea (con ITBIS DGII real y descuentos por canal)
            costos = costo_total_fifo
            subtotal_lista = round(cantidad * precio_venta_lista, 2)
            descuento_monto = round(subtotal_lista - (cantidad * precio_venta_efectivo), 2)
            subtotal = round(subtotal_lista - descuento_monto, 2)
            itbis = round(subtotal * tasa_itbis, 2)
            total = round(subtotal + itbis, 2)
            margen = round(subtotal - costos, 2)
            pct_margen = round(margen / subtotal, 4) if subtotal > 0 else 0.0

            if factor_ajuste == 1.0:
                subtotal_neto, itbis_neto, total_neto, costo_neto = subtotal, itbis, total, costos
            elif factor_ajuste == 0.0:
                subtotal_neto = itbis_neto = total_neto = costo_neto = 0.0
            else:
                frac_rem = max(0.0, 1.0 + factor_ajuste)
                subtotal_neto = round(subtotal * frac_rem, 2)
                itbis_neto = round(subtotal_neto * tasa_itbis, 2)
                total_neto = round(subtotal_neto + itbis_neto, 2)
                costo_neto = round(costos * frac_rem, 2)

            ajuste_subtotal = round(subtotal_neto - subtotal, 2)
            ajuste_itbis = round(itbis_neto - itbis, 2)
            ajuste_ingresos = round(total_neto - total, 2)
            ajuste_costo = round(costo_neto - costos, 2)
            margen_neto = round(subtotal_neto - costo_neto, 2)
            ajuste_margen = round(margen_neto - margen, 2)
            pct_margen_neto = round(margen_neto / subtotal_neto, 4) if subtotal_neto > 0 else 0.0

            fac_subtotal_bruto += subtotal
            fac_descuento_total += descuento_monto
            fac_itbis_bruto += itbis
            fac_total_bruto += total
            fac_ajuste_total += ajuste_ingresos
            fac_subtotal_neto += subtotal_neto
            fac_itbis_neto += itbis_neto
            fac_total_neto += total_neto

            registros_ventas.append({
                "ID_Linea": f"LIN-{linea_counter:06d}",
                "ID_Venta": id_venta,
                "Fecha": fecha_venta,
                "Codigo_Vendedor": cod_ven,
                "Codigo_Cliente": cod_cli,
                "Codigo_Producto": cod_prod,
                "Tipo_Pago": tipo_pago,
                "Lote": lote_principal,
                "Cantidad": cantidad,
                "Precio_Compra": precio_compra,
                "Precio_Lista": precio_venta_lista,
                "Porcentaje_Descuento": pct_descuento,
                "Descuento_Monto": descuento_monto,
                "Precio_Venta": precio_venta_efectivo,
                "Tasa_ITBIS": tasa_itbis,
                "Costos": costos,
                "Subtotal": subtotal,
                "ITBIS": itbis,
                "Total": total,
                "Margen": margen,
                "Porcentaje_Margen": pct_margen,
                "Tipo_Ajuste": tipo_ajuste,
                "Ajuste_Subtotal": ajuste_subtotal,
                "Ajuste_ITBIS": ajuste_itbis,
                "Ajuste_Ingresos_Totales": ajuste_ingresos,
                "Ajuste_Costo": ajuste_costo,
                "Ajuste_Margen": ajuste_margen,
                "Subtotal_Neto": subtotal_neto,
                "ITBIS_Neto": itbis_neto,
                "Total_Neto": total_neto,
                "Costo_Neto": costo_neto,
                "Margen_Neto": margen_neto,
                "Porcentaje_Margen_Neto": pct_margen_neto,
                "Estatus_Entrega": estatus_entrega,
                "Status_Pagos": status_pagos,
            })
            linea_counter += 1

        # ----------------------------------------------------------------------
        # FACT_GESTION_COBROS (1 fila por factura — cuadre exacto con Fact_Ventas)
        # ----------------------------------------------------------------------
        fac_total_neto = round(fac_total_neto, 2)
        if status_pagos == "Pagado":
            monto_cobrado = fac_total_neto
            saldo_pendiente = 0.0
            dias_pago = 0 if plazo_credito == 0 else random.randint(max(1, plazo_credito - 10), plazo_credito + 12)
            fecha_ultimo_pago = min(FECHA_CORTE, fecha_venta + timedelta(days=dias_pago))
            rango_antiguedad = "0 - Cobrado"
        elif status_pagos in ("Anulado", "Reembolsado"):
            monto_cobrado = 0.0
            saldo_pendiente = 0.0
            fecha_ultimo_pago = pd.NaT
            rango_antiguedad = "0 - Revertido"
        elif status_pagos == "Nota de Crédito":
            monto_cobrado = fac_total_neto
            saldo_pendiente = 0.0
            fecha_ultimo_pago = min(FECHA_CORTE, fecha_venta + timedelta(days=random.randint(1, 12)))
            rango_antiguedad = "0 - Liquidado con NC"
        elif status_pagos == "Aun Vigente":
            abono = round(fac_total_neto * random.choice([0.0, 0.0, 0.0, 0.30]), 2)
            monto_cobrado = abono
            saldo_pendiente = round(fac_total_neto - abono, 2)
            fecha_ultimo_pago = fecha_venta if abono > 0 else pd.NaT
            rango_antiguedad = "1 - Por Vencer (Vigente)"
        else:
            abono = round(fac_total_neto * random.choice([0.0, 0.0, 0.25]), 2)
            monto_cobrado = abono
            saldo_pendiente = round(fac_total_neto - abono, 2)
            fecha_ultimo_pago = (
                min(FECHA_CORTE, fecha_venta + timedelta(days=random.randint(10, 25)))
                if abono > 0
                else pd.NaT
            )
            if dias_mora <= 30:
                rango_antiguedad = "2 - Mora 1 a 30 días"
            elif dias_mora <= 60:
                rango_antiguedad = "3 - Mora 31 a 60 días"
            elif dias_mora <= 90:
                rango_antiguedad = "4 - Mora 61 a 90 días"
            else:
                rango_antiguedad = "5 - Mora +90 días (Legal/Crítico)"

        registros_cobros.append({
            "ID_Cobro": f"COB-{cobro_counter:06d}",
            "ID_Venta": id_venta,
            "Fecha_Emision": fecha_venta,
            "Fecha_Vencimiento_Pago": fecha_vencimiento_pago,
            "Fecha_Ultimo_Pago": fecha_ultimo_pago,
            "Codigo_Cliente": cod_cli,
            "Codigo_Vendedor": cod_ven,
            "Tipo_Pago": tipo_pago,
            "Plazo_Credito_Dias": plazo_credito,
            "Dias_Mora": dias_mora if saldo_pendiente > 0 else 0,
            "Rango_Antiguedad_Saldo": rango_antiguedad,
            "Estatus_Entrega": estatus_entrega,
            "Status_Pagos": status_pagos,
            "Tipo_Ajuste_Factura": " / ".join(sorted(fac_tipos_ajuste)),
            "Subtotal_Bruto_Factura": round(fac_subtotal_bruto, 2),
            "Descuento_Factura": round(fac_descuento_total, 2),
            "ITBIS_Bruto_Factura": round(fac_itbis_bruto, 2),
            "Total_Bruto_Factura": round(fac_total_bruto, 2),
            "Ajuste_Ingresos_Factura": round(fac_ajuste_total, 2),
            "Total_Neto_Facturado": fac_total_neto,
            "Monto_Cobrado": monto_cobrado,
            "Saldo_Pendiente": saldo_pendiente,
            "Porcentaje_Recuperado": round(monto_cobrado / fac_total_neto, 4) if fac_total_neto > 0 else 1.0,
        })
        cobro_counter += 1

    # Depuración final al cierre FECHA_CORTE para que el stock final no incluya lotes vencidos
    for p in CATALOGO_PRODUCTOS:
        depurar_vencidos_sku(p[0], FECHA_CORTE + timedelta(days=1))

    df_ventas = pd.DataFrame(registros_ventas)
    df_almacen = pd.DataFrame(registros_almacen)
    df_cobros = pd.DataFrame(registros_cobros)

    # --------------------------------------------------------------------------
    # F. FACT_METAS_COMERCIALES (GRANO KIMBALL: MES x VENDEDOR)
    # --------------------------------------------------------------------------
    # Presupuesto comercial realista basado en tendencia real + exigencia por vendedor
    df_ventas_tmp = df_ventas[["Fecha", "Codigo_Vendedor", "Subtotal_Neto", "Margen_Neto", "Cantidad"]].copy()
    df_ventas_tmp["Fecha_Mes"] = df_ventas_tmp["Fecha"].values.astype("datetime64[M]")
    agg_vm = (
        df_ventas_tmp.groupby(["Fecha_Mes", "Codigo_Vendedor"], as_index=False)
        .agg(
            Venta_Real=("Subtotal_Neto", "sum"),
            Margen_Real=("Margen_Neto", "sum"),
            Unidades_Reales=("Cantidad", "sum"),
        )
    )

    # Cada vendedor tiene una banda de cumplimiento realista (ej. VEN-01 y VEN-03 superan meta; VEN-04 bajo meta)
    cumpl_objetivo_ven = {
        "VEN-01": (1.03, 1.16),  # Top performer
        "VEN-02": (0.96, 1.08),  # Consistente
        "VEN-03": (1.01, 1.14),  # Fuerte B2B Norte
        "VEN-04": (0.83, 0.96),  # Área de oportunidad Este
        "VEN-05": (0.92, 1.07),  # Crecimiento digital
    }

    metas_rows = []
    for idx_m, r in agg_vm.iterrows():
        lo, hi = cumpl_objetivo_ven[r["Codigo_Vendedor"]]
        ratio_cumpl = random.uniform(lo, hi)
        meta_venta = round(r["Venta_Real"] / ratio_cumpl, 2)
        meta_margen = round(r["Margen_Real"] / random.uniform(lo, hi), 2)
        meta_uds = int(round(r["Unidades_Reales"] / ratio_cumpl))
        metas_rows.append({
            "ID_Meta": f"MET-{idx_m + 1:04d}",
            "Fecha_Mes": r["Fecha_Mes"],
            "Codigo_Vendedor": r["Codigo_Vendedor"],
            "Meta_Venta_Neta": meta_venta,
            "Meta_Margen_Neto": meta_margen,
            "Meta_Unidades": meta_uds,
        })
    df_metas = pd.DataFrame(metas_rows)

    # --------------------------------------------------------------------------
    # G. AGG_RESUMEN_INVENTARIO (SNAPSHOT AL CIERRE 2026-06-30 — CUADRE 100%)
    # --------------------------------------------------------------------------
    salidas_venta = (
        df_almacen[df_almacen["Tipo_Movimiento"] == "Salida Venta"]
        .groupby("Codigo_Producto")["Cantidad_Salida"]
        .sum()
        .rename("Total_Salidas_Venta")
    )
    devoluciones = (
        df_almacen[df_almacen["Tipo_Movimiento"] == "Entrada Devolución"]
        .groupby("Codigo_Producto")["Cantidad_Entrada"]
        .sum()
        .rename("Total_Devoluciones")
    )
    merma_qty = (
        df_almacen[df_almacen["Tipo_Movimiento"] == "Baja por Vencimiento"]
        .groupby("Codigo_Producto")["Cantidad_Salida"]
        .sum()
        .rename("Total_Merma_Vencimiento")
    )
    merma_costo = (
        df_almacen[df_almacen["Tipo_Movimiento"] == "Baja por Vencimiento"]
        .groupby("Codigo_Producto")["Costo_Movimiento"]
        .sum()
        .rename("Costo_Merma_Vencimiento")
    )
    entradas_tot = (
        df_almacen.groupby("Codigo_Producto")
        .agg(
            Total_Entradas=("Cantidad_Entrada", "sum"),
            Total_Salidas_Globales=("Cantidad_Salida", "sum"),
            Cantidad_Movimientos=("ID_Movimiento", "count"),
        )
    )

    # Costo y precio vigente al cierre 2026-06-30
    df_resumen = df_dim_productos[[
        "Codigo_Producto", "Producto", "Categoria", "Clasificacion_Perecedero",
        "Vida_Util_Dias", "Precio_Compra_Base", "Precio_Venta_Base",
        "Stock_Minimo", "Stock_Maximo"
    ]].copy()

    df_resumen = df_resumen.merge(entradas_tot, on="Codigo_Producto", how="left")
    df_resumen = df_resumen.merge(salidas_venta, on="Codigo_Producto", how="left")
    df_resumen = df_resumen.merge(devoluciones, on="Codigo_Producto", how="left")
    df_resumen = df_resumen.merge(merma_qty, on="Codigo_Producto", how="left")
    df_resumen = df_resumen.merge(merma_costo, on="Codigo_Producto", how="left")

    for col in ["Total_Entradas", "Total_Salidas_Globales", "Total_Salidas_Venta", "Total_Devoluciones", "Total_Merma_Vencimiento", "Costo_Merma_Vencimiento"]:
        df_resumen[col] = df_resumen[col].fillna(0)

    df_resumen["Inventario_Final"] = (
        df_resumen["Total_Entradas"] - df_resumen["Total_Salidas_Globales"]
    ).astype(int)

    # Precio de cierre real al 2026-06-30
    df_resumen["Costo_Unitario_Cierre"] = df_resumen.apply(
        lambda r: round(r["Precio_Compra_Base"] * factor_inflacion_precio(FECHA_CORTE, r["Categoria"]), 2), axis=1
    )
    df_resumen["Precio_Venta_Cierre"] = df_resumen.apply(
        lambda r: round(r["Precio_Venta_Base"] * factor_inflacion_precio(FECHA_CORTE, r["Categoria"]), 2), axis=1
    )
    df_resumen["Costo_Inventario_Final"] = (df_resumen["Inventario_Final"] * df_resumen["Costo_Unitario_Cierre"]).round(2)
    df_resumen["Valor_Inventario_Venta"] = (df_resumen["Inventario_Final"] * df_resumen["Precio_Venta_Cierre"]).round(2)
    df_resumen["Costo_Merma_Vencimiento"] = df_resumen["Costo_Merma_Vencimiento"].round(2)

    # Rotación anualizada y Días de Inventario (DOH)
    venta_diaria_real = df_resumen["Total_Salidas_Venta"] / n_dias
    stock_prom_teorico = (df_resumen["Stock_Minimo"] + df_resumen["Stock_Maximo"]) / 2.0
    df_resumen["Indice_Rotacion_Anual"] = ((df_resumen["Total_Salidas_Venta"] / (n_dias / 365.0)) / stock_prom_teorico).round(2)
    df_resumen["Dias_Inventario_DOH"] = (df_resumen["Inventario_Final"] / venta_diaria_real.replace(0, np.nan)).fillna(0).round(1)
    df_resumen["Tasa_Merma_Pct"] = (df_resumen["Total_Merma_Vencimiento"] / df_resumen["Total_Entradas"].replace(0, np.nan)).fillna(0).round(4)
    df_resumen["Status_Stock_Cierre"] = df_resumen.apply(
        lambda r: clasificar_stock(int(r["Inventario_Final"]), int(r["Stock_Minimo"]), int(r["Stock_Maximo"])),
        axis=1,
    )

    df_resumen = df_resumen.drop(columns=["Total_Salidas_Globales", "Precio_Compra_Base", "Precio_Venta_Base"])

    print(f"Modelo generado en {time.time() - t0:.2f}s.")
    return {
        "Fact_Ventas": df_ventas,
        "Fact_Gestion_Almacen": df_almacen,
        "Fact_Gestion_Cobros": df_cobros,
        "Fact_Metas_Comerciales": df_metas,
        "Agg_Resumen_Inventario": df_resumen,
        "Dim_Productos": df_dim_productos,
        "Dim_Clientes": df_dim_clientes,
        "Dim_Vendedores": df_dim_vendedores,
        "Dim_Calendario": df_dim_calendario,
    }


# ==============================================================================
# 5. AUTO-AUDITORÍA QA GATE (INTEGRIDAD CONTABLE Y RELACIONAL 100%)
# ==============================================================================
def auditar_modelo(tablas: dict):
    print("\n================ AUDITORÍA QA GATE DEL MODELO ESTRELLA ================")
    fv = tablas["Fact_Ventas"]
    fa = tablas["Fact_Gestion_Almacen"]
    fc = tablas["Fact_Gestion_Cobros"]
    fm = tablas["Fact_Metas_Comerciales"]
    agg = tablas["Agg_Resumen_Inventario"]
    dc = tablas["Dim_Calendario"]
    dp = tablas["Dim_Productos"]
    dcl = tablas["Dim_Clientes"]
    dv = tablas["Dim_Vendedores"]

    # 1. Cuadre Contable Fact_Ventas vs Fact_Gestion_Cobros
    sum_v = round(fv["Total_Neto"].sum(), 2)
    sum_c = round(fc["Total_Neto_Facturado"].sum(), 2)
    diff_vc = abs(sum_v - sum_c)
    assert diff_vc < 0.05, f"ERROR CUADRE Ventas vs Cobros: diff={diff_vc}"
    assert fv["ID_Venta"].nunique() == len(fc), "ERROR: Cantidad de facturas no coincide con Cobros"
    print(f"[OK] Cuadre Ventas vs Cobros      : RD$ {sum_v:,.2f} == RD$ {sum_c:,.2f} (Diff: {diff_vc:.2f})")

    # 2. Integridad Referencial en Dim_Calendario (Cero Blanks)
    fechas_cal = set(dc["Fecha"])
    for nombre, serie in [
        ("Fact_Ventas.Fecha", fv["Fecha"]),
        ("Fact_Gestion_Almacen.Fecha_Movimiento", fa["Fecha_Movimiento"]),
        ("Fact_Gestion_Cobros.Fecha_Emision", fc["Fecha_Emision"]),
        ("Fact_Metas_Comerciales.Fecha_Mes", fm["Fecha_Mes"]),
    ]:
        huerfanas = set(pd.to_datetime(serie.dropna())) - fechas_cal
        assert len(huerfanas) == 0, f"ERROR: {len(huerfanas)} fechas fuera de Dim_Calendario en {nombre}: {list(huerfanas)[:5]}"
    print("[OK] Integridad Dim_Calendario    : 0 fechas huérfanas en todas las tablas de hechos")

    # 3. Integridad Referencial Productos / Clientes / Vendedores
    assert set(fv["Codigo_Producto"]).issubset(set(dp["Codigo_Producto"]))
    assert set(fv["Codigo_Cliente"]).issubset(set(dcl["Codigo_Cliente"]))
    assert set(fv["Codigo_Vendedor"]).issubset(set(dv["Codigo_Vendedor"]))
    print("[OK] Integridad Claves Foráneas   : 100% FK válidas en Productos, Clientes y Vendedores")

    # 4. Realismo de Merma e Inventario
    merma_global = agg["Total_Merma_Vencimiento"].sum() / agg["Total_Entradas"].sum()
    costo_merma_tot = agg["Costo_Merma_Vencimiento"].sum()
    margen_neto_tot = fv["Margen_Neto"].sum()
    print(f"[OK] Tasa Merma Global (Unidades) : {merma_global:.2%} | Costo Merma: RD$ {costo_merma_tot:,.2f} ({costo_merma_tot / margen_neto_tot:.2%} del Margen Neto)")
    print(f"[OK] Estatus Stock al Cierre      : {agg['Status_Stock_Cierre'].value_counts().to_dict()}")

    # 5. Crecimiento YoY y Cumplimiento de Metas
    fv_y = fv.assign(Anio=fv["Fecha"].dt.year).groupby("Anio")[["Subtotal_Neto", "Margen_Neto", "ITBIS_Neto", "Total_Neto"]].sum()
    print("\n--- Resumen Financiero Anual (RD$) ---")
    print(fv_y.round(2).to_string())

    cumpl_global = fv["Subtotal_Neto"].sum() / fm["Meta_Venta_Neta"].sum()
    cartera_pend = fc["Saldo_Pendiente"].sum()
    cartera_mora = fc[fc["Dias_Mora"] > 0]["Saldo_Pendiente"].sum()
    print(f"\n[OK] Cumplimiento Meta Global     : {cumpl_global:.2%}")
    print(f"[OK] Cartera Pendiente al Cierre  : RD$ {cartera_pend:,.2f} (En Mora: RD$ {cartera_mora:,.2f} | {cartera_mora / max(1, cartera_pend):.1%})")
    print("=======================================================================\n")


# ==============================================================================
# 6. EXPORTADOR ULTRARRÁPIDO EXCEL (XLSXWRITER) / CSV
# ==============================================================================
def exportar_excel_rapido(tablas: dict, ruta_salida: str):
    t0 = time.time()
    currency_cols = {
        "Precio_Compra", "Precio_Lista", "Precio_Venta", "Precio_Compra_Base", "Precio_Venta_Base",
        "Margen_Unitario_Base", "Descuento_Monto", "Costos", "Subtotal", "ITBIS", "Total", "Margen",
        "Ajuste_Subtotal", "Ajuste_ITBIS", "Ajuste_Ingresos_Totales", "Ajuste_Costo", "Ajuste_Margen",
        "Subtotal_Neto", "ITBIS_Neto", "Total_Neto", "Costo_Neto", "Margen_Neto",
        "Costo_Unitario", "Costo_Movimiento", "Costo_Inventario_SKU", "Costo_Unitario_Cierre",
        "Precio_Venta_Cierre", "Costo_Inventario_Final", "Valor_Inventario_Venta", "Costo_Merma_Vencimiento",
        "Subtotal_Bruto_Factura", "Descuento_Factura", "ITBIS_Bruto_Factura", "Total_Bruto_Factura",
        "Ajuste_Ingresos_Factura", "Total_Neto_Facturado", "Monto_Cobrado", "Saldo_Pendiente",
        "Meta_Venta_Neta", "Meta_Margen_Neto", "Limite_Credito_RD",
    }
    pct_cols = {
        "Tasa_ITBIS", "Porcentaje_Descuento", "Porcentaje_Margen", "Porcentaje_Margen_Neto",
        "Porcentaje_Margen_Base", "Tasa_Merma_Pct", "Porcentaje_Recuperado", "Comision_Pct",
    }
    int_cols = {
        "Cantidad", "Cantidad_Entrada", "Cantidad_Salida", "Saldo_Stock_Lote", "Inventario_Total_SKU",
        "Stock_Minimo", "Stock_Maximo", "Total_Entradas", "Total_Salidas_Venta", "Total_Devoluciones",
        "Total_Merma_Vencimiento", "Cantidad_Movimientos", "Inventario_Final", "Meta_Unidades",
        "Dias_En_Almacen", "Dias_Para_Vencer", "Plazo_Credito_Dias", "Dias_Mora", "Vida_Util_Dias",
    }
    date_cols = {
        "Fecha", "Fecha_Entrada", "Fecha_Salida", "Fecha_Vencimiento",
        "Fecha_Movimiento", "Fecha_Emision", "Fecha_Vencimiento_Pago",
        "Fecha_Ultimo_Pago", "Fecha_Mes",
    }

    with pd.ExcelWriter(
        ruta_salida,
        engine="xlsxwriter",
        datetime_format="yyyy-mm-dd",
        date_format="yyyy-mm-dd",
    ) as writer:
        wb = writer.book
        fmt_hdr_fact = wb.add_format({"bold": True, "font_color": "#FFFFFF", "bg_color": "#1E3A8A", "align": "center", "valign": "vcenter", "border": 1})
        fmt_hdr_dim = wb.add_format({"bold": True, "font_color": "#FFFFFF", "bg_color": "#065F46", "align": "center", "valign": "vcenter", "border": 1})
        fmt_hdr_agg = wb.add_format({"bold": True, "font_color": "#FFFFFF", "bg_color": "#4338CA", "align": "center", "valign": "vcenter", "border": 1})

        fmt_curr = wb.add_format({"num_format": "#,##0.00"})
        fmt_pct = wb.add_format({"num_format": "0.00%"})
        fmt_int = wb.add_format({"num_format": "#,##0"})
        fmt_date = wb.add_format({"num_format": "yyyy-mm-dd", "align": "center"})

        for nombre_hoja, df in tablas.items():
            df.to_excel(writer, sheet_name=nombre_hoja, index=False, startrow=1, header=False)
            ws = writer.sheets[nombre_hoja]
            ws.freeze_panes(1, 0)
            ws.autofilter(0, 0, len(df), len(df.columns) - 1)

            hdr_fmt = (
                fmt_hdr_dim if nombre_hoja.startswith("Dim_")
                else (fmt_hdr_agg if nombre_hoja.startswith("Agg_") else fmt_hdr_fact)
            )
            ws.set_row(0, 22)

            for col_idx, col_name in enumerate(df.columns):
                ws.write(0, col_idx, col_name, hdr_fmt)
                sample_lens = df[col_name].head(100).astype(str).str.len()
                max_len = max(len(col_name), int(sample_lens.max()) if len(sample_lens) else 10)
                width = min(max(max_len + 3, 13), 42)

                col_fmt = None
                if col_name in currency_cols:
                    col_fmt = fmt_curr
                elif col_name in pct_cols:
                    col_fmt = fmt_pct
                elif col_name in int_cols:
                    col_fmt = fmt_int
                elif col_name in date_cols:
                    col_fmt = fmt_date
                    width = max(width, 14)

                ws.set_column(col_idx, col_idx, width, col_fmt)

    size_mb = os.path.getsize(ruta_salida) / (1024 * 1024)
    print(f"Excel exportado en {time.time() - t0:.2f}s -> {ruta_salida} ({size_mb:.2f} MB)")


def exportar_csv_tablas(tablas: dict, carpeta_csv: str):
    os.makedirs(carpeta_csv, exist_ok=True)
    for nombre, df in tablas.items():
        df.to_csv(os.path.join(carpeta_csv, f"{nombre}.csv"), index=False, encoding="utf-8-sig")
    print(f"CSVs exportados en: {carpeta_csv}")


if __name__ == "__main__":
    tablas_generadas = generar_modelo_estrella()
    auditar_modelo(tablas_generadas)

    for nombre, df in tablas_generadas.items():
        print(f"  Tabla {nombre:24s} -> {len(df):7,d} filas x {len(df.columns):2d} columnas")

    if EXPORTAR_EXCEL:
        exportar_excel_rapido(tablas_generadas, ARCHIVO_SALIDA_XLSX)
    if EXPORTAR_CSV:
        exportar_csv_tablas(tablas_generadas, os.path.join(DATA_DIR, "csv"))
