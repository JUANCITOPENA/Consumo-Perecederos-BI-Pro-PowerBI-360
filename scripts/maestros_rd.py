# -*- coding: utf-8 -*-
"""
Módulo 1: Maestros Empresariales de República Dominicana (32 Demarcaciones,
RandomUser API, 8 Supervisores, 50 Vendedores con Rutero Exclusivo, 32 Choferes,
82 Vehículos de Flota, 5,000 Clientes Georreferenciados con RNC/Cédula DGII válidos,
50 Productos ABC con Fiscalidad DGII, 115 Empleados RRHH y 18 Campañas Marketing).
"""

import os
import json
import math
import random
import urllib.request
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

# Centro de Distribución Nacional (CEDIS) - Santo Domingo (Merca SD / Autopista Duarte)
CEDIS_LAT = 18.5150
CEDIS_LON = -70.0150

# ==============================================================================
# 1. VALIDACIÓN Y GENERACIÓN OFICIAL DGII (RNC MÓDULO 11 / CÉDULA MÓDULO 10)
# ==============================================================================
def calcular_dv_rnc(base8: str) -> str:
    pesos = [7, 9, 8, 6, 5, 4, 3, 2]
    suma = sum(int(base8[i]) * pesos[i] for i in range(8))
    residuo = suma % 11
    if residuo == 0:
        dv = 2
    elif residuo == 1:
        dv = 1
    else:
        dv = 11 - residuo
    return str(dv)


def generar_rnc_valido(rng: random.Random, usados: set) -> str:
    """Genera un RNC ficticio de 9 dígitos matemáticamente válido (Módulo 11 DGII)."""
    while True:
        prefijo = rng.choice(["101", "130", "131", "132", "102", "105"])
        cuerpo = f"{rng.randint(10000, 99999)}"
        base8 = prefijo + cuerpo
        rnc = base8 + calcular_dv_rnc(base8)
        if rnc not in usados:
            usados.add(rnc)
            return rnc


def validar_rnc(rnc: str) -> bool:
    limpio = "".join(filter(str.isdigit, str(rnc)))
    if len(limpio) != 9:
        return False
    return calcular_dv_rnc(limpio[:8]) == limpio[8]


def calcular_dv_cedula(base10: str) -> str:
    pesos = [1, 2, 1, 2, 1, 2, 1, 2, 1, 2]
    suma = 0
    for i in range(10):
        prod = int(base10[i]) * pesos[i]
        suma += (prod - 9) if prod >= 10 else prod
    digito = (10 - (suma % 10)) % 10
    return str(digito)


def generar_cedula_valida(rng: random.Random, serie_municipio: str, usados: set) -> str:
    """Genera una Cédula RD ficticia de 11 dígitos matemáticamente válida (Módulo 10 Luhn)."""
    while True:
        cuerpo = f"{rng.randint(1000000, 9999999)}"
        base10 = serie_municipio + cuerpo
        ced = base10 + calcular_dv_cedula(base10)
        if ced not in usados:
            usados.add(ced)
            return ced


def validar_cedula(cedula: str) -> bool:
    limpio = "".join(filter(str.isdigit, str(cedula)))
    if len(limpio) != 11:
        return False
    return calcular_dv_cedula(limpio[:10]) == limpio[10]


def distancia_haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2.0) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2.0) ** 2
    return 2.0 * r * math.asin(min(1.0, math.sqrt(a)))


# ==============================================================================
# 2. LAS 32 DEMARCACIONES OFICIALES DE REPÚBLICA DOMINICANA (GPS REALES)
# ==============================================================================
# (Cod_Prov, Provincia, Capital_Cabecera, Macro_Region, Lat, Lon, Serie_Cedula, Peso_Mercado, Horas_Transito_CEDIS)
PROVINCIAS_RD = [
    ("PRV-01", "Distrito Nacional", "Santo Domingo (DN)", "Gran Santo Domingo", 18.4719, -69.9312, "001", 23.0, 0.7),
    ("PRV-02", "Santo Domingo", "Santo Domingo Este / Norte / Oeste", "Gran Santo Domingo", 18.5001, -69.8565, "223", 30.0, 0.9),
    ("PRV-03", "Santiago", "Santiago de los Caballeros", "Norte / Cibao", 19.4517, -70.6970, "031", 12.5, 2.5),
    ("PRV-04", "La Vega", "Concepción de La Vega", "Norte / Cibao", 19.2220, -70.5296, "047", 3.5, 2.0),
    ("PRV-05", "San Cristóbal", "San Cristóbal", "Sur", 18.4167, -70.1000, "002", 3.4, 0.8),
    ("PRV-06", "La Altagracia", "Higüey / Punta Cana", "Este", 18.6150, -68.7079, "028", 3.8, 2.8),
    ("PRV-07", "San Pedro de Macorís", "San Pedro de Macorís", "Este", 18.4539, -69.3086, "023", 2.2, 1.3),
    ("PRV-08", "Duarte", "San Francisco de Macorís", "Norte / Cibao", 19.3009, -70.2526, "056", 2.6, 2.2),
    ("PRV-09", "Puerto Plata", "San Felipe de Puerto Plata", "Norte / Cibao", 19.7934, -70.6884, "037", 2.4, 3.6),
    ("PRV-10", "La Romana", "La Romana", "Este", 18.4273, -68.9728, "026", 2.3, 1.9),
    ("PRV-11", "Espaillat", "Moca", "Norte / Cibao", 19.3935, -70.5260, "054", 1.7, 2.4),
    ("PRV-12", "Peravia", "Baní", "Sur", 18.2796, -70.3318, "003", 1.4, 1.2),
    ("PRV-13", "Azua", "Azua de Compostela", "Sur", 18.4532, -70.7349, "010", 1.2, 2.1),
    ("PRV-14", "San Juan", "San Juan de la Maguana", "Sur", 18.8059, -71.2299, "012", 1.2, 3.3),
    ("PRV-15", "Monseñor Nouel", "Bonao", "Norte / Cibao", 18.9369, -70.4092, "048", 1.2, 1.5),
    ("PRV-16", "Barahona", "Santa Cruz de Barahona", "Sur", 18.2085, -71.1008, "018", 1.1, 3.4),
    ("PRV-17", "Monte Plata", "Monte Plata", "Este", 18.8070, -69.7840, "008", 0.9, 1.4),
    ("PRV-18", "Valverde", "Mao", "Norte / Cibao", 19.5519, -71.0781, "034", 0.9, 3.3),
    ("PRV-19", "Sánchez Ramírez", "Cotuí", "Norte / Cibao", 19.0527, -70.1494, "049", 0.8, 1.8),
    ("PRV-20", "María Trinidad Sánchez", "Nagua", "Norte / Cibao", 19.3832, -69.8474, "071", 0.8, 2.6),
    ("PRV-21", "Samaná", "Santa Bárbara de Samaná", "Norte / Cibao", 19.2056, -69.3369, "065", 0.7, 3.1),
    ("PRV-22", "Monte Cristi", "San Fernando de Monte Cristi", "Norte / Cibao", 19.8483, -71.6460, "041", 0.6, 4.4),
    ("PRV-23", "Hato Mayor", "Hato Mayor del Rey", "Este", 18.7628, -69.2568, "027", 0.5, 2.0),
    ("PRV-24", "El Seibo", "Santa Cruz de El Seibo", "Este", 18.7656, -69.0389, "025", 0.5, 2.3),
    ("PRV-25", "Hermanas Mirabal", "Salcedo", "Norte / Cibao", 19.3776, -70.4176, "055", 0.5, 2.3),
    ("PRV-26", "Bahoruco", "Neiba", "Sur", 18.4814, -71.4197, "022", 0.4, 3.9),
    ("PRV-27", "Dajabón", "Dajabón", "Norte / Cibao", 19.5488, -71.7083, "044", 0.4, 4.5),
    ("PRV-28", "San José de Ocoa", "San José de Ocoa", "Sur", 18.5466, -70.5063, "013", 0.4, 2.0),
    ("PRV-29", "Santiago Rodríguez", "San Ignacio de Sabaneta", "Norte / Cibao", 19.4779, -71.3413, "046", 0.35, 3.8),
    ("PRV-30", "Elías Piña", "Comendador", "Sur", 18.8775, -71.7028, "016", 0.3, 4.4),
    ("PRV-31", "Independencia", "Jimaní", "Sur", 18.4917, -71.8502, "077", 0.25, 4.8),
    ("PRV-32", "Pedernales", "Pedernales", "Sur", 18.0384, -71.7440, "069", 0.2, 5.2),
]

PROV_MAP = {p[0]: p for p in PROVINCIAS_RD}

# ==============================================================================
# 3. 50 RUTAS EXCLUSIVAS SIN SOLAPAMIENTO (25 GRAN SANTO DOMINGO + 25 INTERIOR)
# ==============================================================================
# Cada vendedor es dueño EXCLUSIVO de una micro-zona/corredor con centro GPS propio y radio acotado.
# (Cod_Ruta, Nombre_MicroZona, Cod_Prov_Principal, Provincias_Cubiertas, Lat_Centro, Lon_Centro, Radio_Deg, Tipo_Fuerza, Cod_Supervisor)
RUTAS_EXCLUSIVAS_50 = [
    # --- GRAN SANTO DOMINGO: 10 VEHÍCULOS (Cuentas B2B, Supermercados, Polígonos Amplios) ---
    ("RUT-001", "DN - Piantini / Naco / Ens. Paraíso", "PRV-01", ["PRV-01"], 18.4730, -69.9390, 0.008, "Vehículo Urbano SD", "SUP-01"),
    ("RUT-002", "DN - Bella Vista / Mirador Sur / Evaristo Morales", "PRV-01", ["PRV-01"], 18.4520, -69.9480, 0.009, "Vehículo Urbano SD", "SUP-01"),
    ("RUT-003", "DN - Gazcue / Zona Colonial / Ciudad Nueva", "PRV-01", ["PRV-01"], 18.4710, -69.8950, 0.008, "Vehículo Urbano SD", "SUP-01"),
    ("RUT-004", "DN - Arroyo Hondo / Los Ríos / Cuesta Hermosa", "PRV-01", ["PRV-01"], 18.5020, -69.9480, 0.010, "Vehículo Urbano SD", "SUP-01"),
    ("RUT-005", "DN - Los Prados / El Millón / Urbanización Real", "PRV-01", ["PRV-01"], 18.4630, -69.9630, 0.008, "Vehículo Urbano SD", "SUP-02"),
    ("RUT-006", "SDE - Ensanche Ozama / Alma Rosa I y II", "PRV-02", ["PRV-02"], 18.4880, -69.8580, 0.010, "Vehículo Urbano SD", "SUP-03"),
    ("RUT-007", "SDE - Autopista San Isidro / Corales / Brisa Oriental", "PRV-02", ["PRV-02"], 18.5060, -69.8100, 0.014, "Vehículo Urbano SD", "SUP-03"),
    ("RUT-008", "SDO - Herrera / Zona Industrial / Las Caobas", "PRV-02", ["PRV-02"], 18.4810, -69.9920, 0.012, "Vehículo Urbano SD", "SUP-04"),
    ("RUT-009", "SDN - Villa Mella / Av. Jacobo Majluta / Colinas", "PRV-02", ["PRV-02"], 18.5480, -69.9150, 0.014, "Vehículo Urbano SD", "SUP-04"),
    ("RUT-010", "SDE - Boca Chica / Andrés / Zona Franca Las Américas", "PRV-02", ["PRV-02"], 18.4540, -69.6120, 0.018, "Vehículo Urbano SD", "SUP-03"),

    # --- GRAN SANTO DOMINGO: 15 MOTORIZADOS (Alta Densidad Colmados, Cafeterías, Retail) ---
    ("RUT-011", "DN - Villa Juana / Villa Consuelo / San Carlos", "PRV-01", ["PRV-01"], 18.4840, -69.9030, 0.006, "Motorizado SD", "SUP-01"),
    ("RUT-012", "DN - Cristo Rey / La Agustina / Ens. La Fe", "PRV-01", ["PRV-01"], 18.5010, -69.9210, 0.007, "Motorizado SD", "SUP-01"),
    ("RUT-013", "DN - Mejoramiento Social / Villa Francisca / María Auxiliadora", "PRV-01", ["PRV-01"], 18.4910, -69.8880, 0.006, "Motorizado SD", "SUP-02"),
    ("RUT-014", "DN - Gualey / Capotillo / Simón Bolívar / 24 de Abril", "PRV-01", ["PRV-01"], 18.5070, -69.8920, 0.007, "Motorizado SD", "SUP-02"),
    ("RUT-015", "DN - Honduras / Feria / Mata Hambre / Zona Universitaria", "PRV-01", ["PRV-01"], 18.4500, -69.9250, 0.007, "Motorizado SD", "SUP-02"),
    ("RUT-016", "DN - Los Cacicazgos / Renacimiento / Mirador Norte", "PRV-01", ["PRV-01"], 18.4430, -69.9680, 0.007, "Motorizado SD", "SUP-02"),
    ("RUT-017", "DN - Villas Agrícolas / Villa María / Ens. Espaillat", "PRV-01", ["PRV-01"], 18.4970, -69.9050, 0.006, "Motorizado SD", "SUP-01"),
    ("RUT-018", "SDE - Los Mina Norte y Sur / Katanga", "PRV-02", ["PRV-02"], 18.5140, -69.8690, 0.008, "Motorizado SD", "SUP-03"),
    ("RUT-019", "SDE - Villa Duarte / Los Mameyes / Parque del Este", "PRV-02", ["PRV-02"], 18.4680, -69.8620, 0.008, "Motorizado SD", "SUP-03"),
    ("RUT-020", "SDE - Invivienda / Mendoza / Villa Faro", "PRV-02", ["PRV-02"], 18.5080, -69.8350, 0.008, "Motorizado SD", "SUP-03"),
    ("RUT-021", "SDE - Sabana Perdida / Los Guaricanos", "PRV-02", ["PRV-02"], 18.5450, -69.8740, 0.010, "Motorizado SD", "SUP-04"),
    ("RUT-022", "SDO - Buenos Aires / Bayona / Manoguayabo", "PRV-02", ["PRV-02"], 18.4680, -70.0080, 0.010, "Motorizado SD", "SUP-04"),
    ("RUT-023", "SDO - Los Alcarrizos / Pantoja / Palmarejo", "PRV-02", ["PRV-02"], 18.5190, -70.0170, 0.012, "Motorizado SD", "SUP-04"),
    ("RUT-024", "SDN - Punta / Santa Cruz / Haras Nacionales", "PRV-02", ["PRV-02"], 18.5670, -69.9080, 0.012, "Motorizado SD", "SUP-04"),
    ("RUT-025", "SDE - Guerra / San Luis / El Almirante", "PRV-02", ["PRV-02"], 18.5320, -69.8050, 0.014, "Motorizado SD", "SUP-03"),

    # --- REGIÓN NORTE / CIBAO: 14 VENDEDORES EN CARROS / CAMIONETAS ---
    ("RUT-026", "Santiago Centro / Monumento / Los Jardines", "PRV-03", ["PRV-03"], 19.4520, -70.6950, 0.015, "Vehículo Provincial", "SUP-05"),
    ("RUT-027", "Santiago Norte / Gurabo / Los Cerros / Tamboril", "PRV-03", ["PRV-03"], 19.4780, -70.6650, 0.020, "Vehículo Provincial", "SUP-05"),
    ("RUT-028", "Santiago Oeste / Cienfuegos / Villa González / Navarrete", "PRV-03", ["PRV-03"], 19.4850, -70.7550, 0.025, "Vehículo Provincial", "SUP-05"),
    ("RUT-029", "Santiago Sur / Pekín / Puñal / Licey al Medio", "PRV-03", ["PRV-03"], 19.4120, -70.6750, 0.020, "Vehículo Provincial", "SUP-05"),
    ("RUT-030", "La Vega Ciudad / Cutupú / Jima Abajo", "PRV-04", ["PRV-04"], 19.2220, -70.5290, 0.025, "Vehículo Provincial", "SUP-05"),
    ("RUT-031", "La Vega Montaña / Jarabacoa / Constanza", "PRV-04", ["PRV-04"], 19.1180, -70.6400, 0.030, "Vehículo Provincial", "SUP-05"),
    ("RUT-032", "Duarte - San Francisco de Macorís Urbano", "PRV-08", ["PRV-08"], 19.3010, -70.2520, 0.018, "Vehículo Provincial", "SUP-06"),
    ("RUT-033", "Duarte Este - Pimentel / Castillo / Villa Riva / Arenoso", "PRV-08", ["PRV-08"], 19.2050, -70.0600, 0.028, "Vehículo Provincial", "SUP-06"),
    ("RUT-034", "Puerto Plata / Sosúa / Cabarete / Montellano", "PRV-09", ["PRV-09"], 19.7900, -70.6800, 0.035, "Vehículo Provincial", "SUP-06"),
    ("RUT-035", "Espaillat - Moca / Gaspar Hernández / Cayetano Germosén", "PRV-11", ["PRV-11"], 19.3930, -70.5260, 0.025, "Vehículo Provincial", "SUP-05"),
    ("RUT-036", "Corredor Central - Monseñor Nouel (Bonao) + Sánchez Ramírez (Cotuí)", "PRV-15", ["PRV-15", "PRV-19"], 18.9900, -70.2900, 0.030, "Vehículo Provincial", "SUP-05"),
    ("RUT-037", "Línea Noroeste A - Valverde (Mao) + Santiago Rodríguez", "PRV-18", ["PRV-18", "PRV-29"], 19.5200, -71.1800, 0.035, "Vehículo Provincial", "SUP-06"),
    ("RUT-038", "Línea Noroeste B - Monte Cristi + Dajabón", "PRV-22", ["PRV-22", "PRV-27"], 19.7000, -71.6700, 0.035, "Vehículo Provincial", "SUP-06"),
    ("RUT-039", "Nordeste - María Trinidad Sánchez (Nagua) + Samaná + Hnas. Mirabal", "PRV-20", ["PRV-20", "PRV-21", "PRV-25"], 19.3300, -69.8500, 0.035, "Vehículo Provincial", "SUP-06"),

    # --- REGIÓN ESTE: 5 VENDEDORES EN CAMIONETAS / SUVs ---
    ("RUT-040", "La Altagracia - Higüey Ciudad / Otra Banda / Yuma", "PRV-06", ["PRV-06"], 18.6150, -68.7080, 0.025, "Vehículo Provincial", "SUP-07"),
    ("RUT-041", "La Altagracia Turística - Bávaro / Punta Cana / Verón", "PRV-06", ["PRV-06"], 18.6650, -68.4150, 0.030, "Vehículo Provincial", "SUP-07"),
    ("RUT-042", "La Romana / Villa Hermosa / Casa de Campo / Guaymate", "PRV-10", ["PRV-10"], 18.4270, -68.9730, 0.022, "Vehículo Provincial", "SUP-07"),
    ("RUT-043", "San Pedro de Macorís / Juan Dolio / Consuelo / Ramón Santana", "PRV-07", ["PRV-07"], 18.4540, -69.3080, 0.025, "Vehículo Provincial", "SUP-07"),
    ("RUT-044", "Este Interior - Hato Mayor + El Seibo + Monte Plata", "PRV-17", ["PRV-17", "PRV-23", "PRV-24"], 18.7800, -69.3600, 0.035, "Vehículo Provincial", "SUP-07"),

    # --- REGIÓN SUR: 6 VENDEDORES EN CAMIONETAS 4x4 ---
    ("RUT-045", "San Cristóbal Centro / Madre Vieja / Cambita", "PRV-05", ["PRV-05"], 18.4170, -70.1000, 0.018, "Vehículo Provincial", "SUP-08"),
    ("RUT-046", "San Cristóbal Industrial - Bajos de Haina / Nigua / Villa Altagracia", "PRV-05", ["PRV-05"], 18.4280, -70.0330, 0.022, "Vehículo Provincial", "SUP-08"),
    ("RUT-047", "Valdesia - Peravia (Baní) + San José de Ocoa", "PRV-12", ["PRV-12", "PRV-28"], 18.3600, -70.3900, 0.028, "Vehículo Provincial", "SUP-08"),
    ("RUT-048", "Sur Central - Azua + San Juan de la Maguana", "PRV-13", ["PRV-13", "PRV-14"], 18.6100, -70.9500, 0.035, "Vehículo Provincial", "SUP-08"),
    ("RUT-049", "Enriquillo Costa - Barahona + Pedernales", "PRV-16", ["PRV-16", "PRV-32"], 18.1800, -71.2200, 0.035, "Vehículo Provincial", "SUP-08"),
    ("RUT-050", "Sur Fronterizo - Bahoruco (Neiba) + Independencia + Elías Piña", "PRV-26", ["PRV-26", "PRV-31", "PRV-30"], 18.5600, -71.6000, 0.035, "Vehículo Provincial", "SUP-08"),
]

# ==============================================================================
# 4. CATÁLOGO DE 50 PRODUCTOS DE CONSUMO MASIVO Y PERECEDEROS (DGII REAL + ABC)
# ==============================================================================
# (Cod, Producto, Categoria, Vida_Util_Dias, Costo_Base, Precio_Lista, Tasa_ITBIS, Peso_Kg,
#  Rotacion_ABC, Peso_Demanda, Tipo_Abastecimiento, Proveedor_Planta)
CATALOGO_50_PRODUCTOS = [
    # --- LÁCTEOS Y REFRIGERADOS (7) ---
    ("PROD-001", "Leche Entera Fresca 1L", "Lácteos y Refrigerados", 15, 58.0, 85.0, 0.00, 1.03, "A - Rápida", 2.10, "Producción Propia", "Planta Lácteos Norte"),
    ("PROD-002", "Leche Evaporada Lata 315g", "Lácteos y Refrigerados", 240, 48.0, 72.0, 0.16, 0.35, "A - Rápida", 1.70, "Compra Proveedor", "Industrias Lácteas Caribe"),
    ("PROD-003", "Yogurt Natural Bebible 1L", "Lácteos y Refrigerados", 25, 95.0, 142.0, 0.16, 1.05, "B - Media", 1.05, "Producción Propia", "Planta Lácteos Norte"),
    ("PROD-004", "Queso Blanco de Freír 1 lb", "Lácteos y Refrigerados", 30, 165.0, 238.0, 0.18, 0.45, "A - Rápida", 1.55, "Producción Propia", "Planta Quesería Cibao"),
    ("PROD-005", "Queso Cheddar Rebanado 200g", "Lácteos y Refrigerados", 60, 115.0, 168.0, 0.18, 0.20, "B - Media", 0.90, "Compra Proveedor", "Importadora Láctea RD"),
    ("PROD-006", "Mantequilla con Sal 400g", "Lácteos y Refrigerados", 60, 140.0, 205.0, 0.16, 0.40, "C - Lenta", 0.55, "Compra Proveedor", "Importadora Láctea RD"),
    ("PROD-007", "Huevos Blancos Cartón 30 Uds", "Lácteos y Refrigerados", 28, 175.0, 245.0, 0.00, 1.80, "A - Rápida", 1.95, "Compra Proveedor", "Avícola Nacional RD"),

    # --- CARNES Y EMBUTIDOS (6) ---
    ("PROD-008", "Pechuga de Pollo Fresca 1 lb", "Carnes y Embutidos", 10, 118.0, 168.0, 0.00, 0.45, "A - Rápida", 2.05, "Producción Propia", "Planta Avícola Cibao"),
    ("PROD-009", "Pollo Entero Congelado 3.5 lb", "Carnes y Embutidos", 45, 210.0, 295.0, 0.00, 1.60, "A - Rápida", 1.80, "Producción Propia", "Planta Avícola Cibao"),
    ("PROD-010", "Salami Súper Especial 1.5 lb", "Carnes y Embutidos", 45, 160.0, 235.0, 0.18, 0.68, "A - Rápida", 1.85, "Producción Propia", "Planta Embutidos Quisqueya"),
    ("PROD-011", "Jamón Cocido Especial 1 lb", "Carnes y Embutidos", 30, 145.0, 215.0, 0.18, 0.45, "B - Media", 1.10, "Producción Propia", "Planta Embutidos Quisqueya"),
    ("PROD-012", "Chuleta Ahumada Empacada 1 lb", "Carnes y Embutidos", 35, 172.0, 248.0, 0.18, 0.45, "B - Media", 0.95, "Producción Propia", "Planta Embutidos Quisqueya"),
    ("PROD-013", "Salchichas Tipo Viena Paquete 12 Uds", "Carnes y Embutidos", 40, 88.0, 132.0, 0.18, 0.40, "B - Media", 1.00, "Producción Propia", "Planta Embutidos Quisqueya"),

    # --- PANADERÍA Y REPOSTERÍA (4) ---
    ("PROD-014", "Pan de Agua Integral Bolsa 8 Uds", "Panadería", 8, 52.0, 80.0, 0.00, 0.50, "A - Rápida", 1.65, "Producción Propia", "Planta Panificadora Ozama"),
    ("PROD-015", "Pan Sobao Tradicional Paquete", "Panadería", 10, 60.0, 92.0, 0.00, 0.55, "A - Rápida", 1.50, "Producción Propia", "Planta Panificadora Ozama"),
    ("PROD-016", "Pan de Molde Blanco Grande 680g", "Panadería", 14, 78.0, 118.0, 0.00, 0.68, "B - Media", 1.15, "Producción Propia", "Planta Panificadora Ozama"),
    ("PROD-017", "Galletas de Soda Familiar 400g", "Panadería", 180, 62.0, 95.0, 0.18, 0.40, "B - Media", 1.00, "Compra Proveedor", "Molinos Modernos RD"),

    # --- FRUTAS Y VEGETALES FRESCOS (5) ---
    ("PROD-018", "Plátano Verde Seleccionado Racimo 10 Uds", "Frutas y Vegetales", 12, 130.0, 195.0, 0.00, 3.20, "A - Rápida", 1.95, "Compra Proveedor", "Agropecuaria Valle Real"),
    ("PROD-019", "Tomate Barceló Fresco 1 lb", "Frutas y Vegetales", 10, 38.0, 60.0, 0.00, 0.45, "A - Rápida", 1.60, "Compra Proveedor", "Agropecuaria Valle Real"),
    ("PROD-020", "Cebolla Roja Seleccionada Malla 2 lb", "Frutas y Vegetales", 25, 72.0, 110.0, 0.00, 0.90, "B - Media", 1.25, "Compra Proveedor", "Agropecuaria Valle Real"),
    ("PROD-021", "Papa Fresca Lavada Malla 3 lb", "Frutas y Vegetales", 30, 85.0, 128.0, 0.00, 1.36, "B - Media", 1.20, "Compra Proveedor", "Cooperativa Constanza"),
    ("PROD-022", "Aguacate Criollo Caja 6 Uds", "Frutas y Vegetales", 9, 195.0, 285.0, 0.00, 2.40, "C - Lenta", 0.65, "Compra Proveedor", "Agropecuaria Sur Ocoa"),

    # --- DESPENSA Y GRANOS (9) ---
    ("PROD-023", "Arroz Selecto Grado A 10 lb", "Despensa y Granos", 270, 290.0, 398.0, 0.00, 4.54, "A - Rápida", 2.40, "Producción Propia", "Planta Empaque Granos Cibao"),
    ("PROD-024", "Arroz Premium Saco 25 lb (B2B)", "Despensa y Granos", 270, 690.0, 925.0, 0.00, 11.34, "A - Rápida", 1.75, "Producción Propia", "Planta Empaque Granos Cibao"),
    ("PROD-025", "Habichuelas Rojas Secas 2 lb", "Despensa y Granos", 240, 110.0, 160.0, 0.00, 0.91, "A - Rápida", 1.60, "Producción Propia", "Planta Empaque Granos Cibao"),
    ("PROD-026", "Aceite Vegetal Comestible 64 oz", "Despensa y Granos", 300, 265.0, 372.0, 0.16, 1.85, "A - Rápida", 1.90, "Compra Proveedor", "Industrias Mercantil RD"),
    ("PROD-027", "Aceite de Oliva Extra Virgen 500ml", "Despensa y Granos", 365, 340.0, 485.0, 0.16, 0.55, "C - Lenta", 0.40, "Compra Proveedor", "Importadora Mediterránea"),
    ("PROD-028", "Azúcar Crema Refinada 5 lb", "Despensa y Granos", 365, 145.0, 205.0, 0.16, 2.27, "A - Rápida", 1.50, "Compra Proveedor", "Central Azucarero Este"),
    ("PROD-029", "Café Molido Santo Domingo 1 lb", "Despensa y Granos", 180, 215.0, 315.0, 0.16, 0.45, "A - Rápida", 1.45, "Compra Proveedor", "Tostadora Cordillera"),
    ("PROD-030", "Espaguetis Tradicionales 400g", "Despensa y Granos", 365, 32.0, 50.0, 0.18, 0.40, "A - Rápida", 1.55, "Compra Proveedor", "Molinos Modernos RD"),
    ("PROD-031", "Harina de Maíz Amarilla 1 lb", "Despensa y Granos", 210, 36.0, 55.0, 0.00, 0.45, "B - Media", 0.95, "Compra Proveedor", "Molinos Modernos RD"),

    # --- CONSERVAS Y ENLATADOS (5) ---
    ("PROD-032", "Atún en Aceite Vegetal Lata 170g", "Conservas y Enlatados", 365, 68.0, 105.0, 0.18, 0.19, "B - Media", 1.05, "Compra Proveedor", "Importadora Caribeña"),
    ("PROD-033", "Salsa de Tomate Pasta Lata 16 oz", "Conservas y Enlatados", 300, 74.0, 112.0, 0.18, 0.48, "A - Rápida", 1.50, "Producción Propia", "Planta Conservas Sur"),
    ("PROD-034", "Guandules Verdes en Lata 15 oz", "Conservas y Enlatados", 365, 64.0, 98.0, 0.18, 0.44, "B - Media", 1.15, "Producción Propia", "Planta Conservas Sur"),
    ("PROD-035", "Maíz Dulce en Grano Lata 15 oz", "Conservas y Enlatados", 365, 58.0, 89.0, 0.18, 0.44, "B - Media", 0.90, "Compra Proveedor", "Importadora Caribeña"),
    ("PROD-036", "Sardinas en Salsa de Tomate 425g", "Conservas y Enlatados", 365, 72.0, 110.0, 0.18, 0.45, "C - Lenta", 0.60, "Compra Proveedor", "Importadora Caribeña"),

    # --- BEBIDAS Y JUGOS (6) ---
    ("PROD-037", "Agua Purificada Botellón 5 Galones", "Bebidas", 120, 55.0, 95.0, 0.00, 19.00, "A - Rápida", 2.00, "Producción Propia", "Planta Bebidas Tropicales"),
    ("PROD-038", "Agua Embotellada Pack 24x500ml", "Bebidas", 240, 185.0, 275.0, 0.00, 12.20, "A - Rápida", 1.65, "Producción Propia", "Planta Bebidas Tropicales"),
    ("PROD-039", "Jugo de Naranja Natural 1.89L", "Bebidas", 45, 115.0, 172.0, 0.18, 1.95, "B - Media", 1.20, "Producción Propia", "Planta Bebidas Tropicales"),
    ("PROD-040", "Refresco Cola Familiar 2.5L", "Bebidas", 180, 62.0, 95.0, 0.18, 2.55, "A - Rápida", 1.75, "Compra Proveedor", "Embotelladora Nacional"),
    ("PROD-041", "Malta Morena Pack 6 Botellas", "Bebidas", 180, 165.0, 240.0, 0.18, 2.10, "B - Media", 1.10, "Compra Proveedor", "Embotelladora Nacional"),
    ("PROD-042", "Té Frío Limón Botella 1.5L", "Bebidas", 150, 72.0, 110.0, 0.18, 1.55, "C - Lenta", 0.55, "Producción Propia", "Planta Bebidas Tropicales"),

    # --- SNACKS Y CONFITERÍA (3) ---
    ("PROD-043", "Platanitos Fritos Salados Display 12 Uds", "Snacks y Confitería", 90, 180.0, 265.0, 0.18, 0.85, "B - Media", 1.15, "Producción Propia", "Planta Snacks Cibao"),
    ("PROD-044", "Papas Fritas Crujientes Familiar 180g", "Snacks y Confitería", 120, 82.0, 125.0, 0.18, 0.20, "B - Media", 0.85, "Compra Proveedor", "Distribuidora Snacks RD"),
    ("PROD-045", "Chocolate de Mesa Barra 10 Uds", "Snacks y Confitería", 270, 98.0, 148.0, 0.16, 0.35, "C - Lenta", 0.50, "Compra Proveedor", "Cacaos del Nordeste"),

    # --- LIMPIEZA Y HOGAR (5) ---
    ("PROD-046", "Detergente en Polvo Multiuso 2 kg", "Limpieza y Hogar", 365, 195.0, 285.0, 0.18, 2.05, "A - Rápida", 1.45, "Compra Proveedor", "Química Hogar RD"),
    ("PROD-047", "Cloro Desinfectante Galón 3.78L", "Limpieza y Hogar", 270, 95.0, 145.0, 0.18, 3.85, "A - Rápida", 1.35, "Compra Proveedor", "Química Hogar RD"),
    ("PROD-048", "Lavaplatos Líquido Limón 750ml", "Limpieza y Hogar", 365, 78.0, 118.0, 0.18, 0.80, "B - Media", 0.95, "Compra Proveedor", "Química Hogar RD"),
    ("PROD-049", "Papel Higiénico Doble Hoja Pack 12 Rollos", "Limpieza y Hogar", 365, 245.0, 355.0, 0.18, 1.45, "A - Rápida", 1.50, "Compra Proveedor", "Papelera Dominicana"),
    ("PROD-050", "Desinfectante Pisos Lavanda Galón", "Limpieza y Hogar", 365, 112.0, 168.0, 0.18, 3.80, "C - Lenta", 0.50, "Compra Proveedor", "Química Hogar RD"),
]

# ==============================================================================
# 5. CONSUMO RANDOMUSER API (CON CACHÉ LOCAL REPRODUCIBLE)
# ==============================================================================
def cargar_perfiles_randomuser(cache_path: str, total: int = 120) -> list:
    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if len(data.get("results", [])) >= total:
                return data["results"]

    url = f"https://randomuser.me/api/?results={total}&seed=jpv2026rd&nat=es,mx,us,br"
    req = urllib.request.Request(url, headers={"User-Agent": "Antigravity-JPV/1.0"})
    data = json.loads(urllib.request.urlopen(req, timeout=25).read().decode("utf-8"))
    os.makedirs(os.path.dirname(cache_path), exist_ok=True)
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return data["results"]


# ==============================================================================
# 6. CONSTRUCTORES DE DIMENSIONES MAESTRAS
# ==============================================================================
def construir_dim_geografia() -> pd.DataFrame:
    rows = []
    for cod, prov, cap, reg, lat, lon, serie, peso, hrs in PROVINCIAS_RD:
        dist_km = round(distancia_haversine_km(CEDIS_LAT, CEDIS_LON, lat, lon) * 1.22, 1)  # Factor vial RD
        rows.append({
            "Codigo_Provincia": cod,
            "Provincia": prov,
            "Ciudad_Cabecera": cap,
            "Macro_Region": reg,
            "Latitud_Centro": lat,
            "Longitud_Centro": lon,
            "Distancia_CEDIS_Km": max(4.5, dist_km),
            "Tiempo_Transito_Horas": hrs,
            "Peso_Mercado_Pct": round(peso / 100.0, 4),
            "Serie_Cedula": serie,
        })
    return pd.DataFrame(rows)


def construir_flota_82(rng: random.Random) -> pd.DataFrame:
    """
    82 Vehículos con marcas y modelos reales:
    - 10 Carros/SUVs Vendedores Santo Domingo
    - 15 Motores Vendedores Santo Domingo
    - 25 Carros/Camionetas Vendedores Provincias
    - 12 Unidades Reparto Urbano SD (6 Camionetas + 6 Camiones Medianos)
    - 20 Unidades Reparto Troncal Provincias (Camiones Grandes Secos y Refrigerados)
    """
    vehiculos = []
    v_idx = 1

    def placa_rd(pref: str) -> str:
        return f"{pref}{rng.randint(100000, 999999)}"

    carros_sd = [
        ("Toyota", "Corolla 2023", "Sedán", 450, 38.0, 12500),
        ("Hyundai", "Tucson 2024", "SUV Compacta", 550, 32.0, 15500),
        ("Kia", "Rio 2023", "Sedán", 420, 40.0, 11800),
        ("Toyota", "Hilux 4x2 2023", "Camioneta", 950, 28.0, 18000),
        ("Suzuki", "Vitara 2024", "SUV Compacta", 500, 34.0, 14000),
    ]
    motores_sd = [
        ("Honda", "Super Cub 110", "Motocicleta", 60, 115.0, 3800),
        ("Suzuki", "AX100 Comercial", "Motocicleta", 55, 110.0, 3500),
        ("Bajaj", "Boxer BM 150", "Motocicleta", 70, 105.0, 4000),
        ("Yamaha", "Crux 110", "Motocicleta", 60, 112.0, 3700),
    ]
    carros_prov = [
        ("Toyota", "Hilux 4x4 2024", "Camioneta 4x4", 1050, 26.0, 21000),
        ("Mitsubishi", "L200 Sportero 4x4", "Camioneta 4x4", 1000, 27.0, 20500),
        ("Isuzu", "D-Max 4x4 2023", "Camioneta 4x4", 1100, 28.0, 19800),
        ("Nissan", "Frontier NP300 4x4", "Camioneta 4x4", 1000, 27.0, 20000),
        ("Hyundai", "Creta 2024", "SUV", 550, 33.0, 16000),
    ]
    reparto_sd_camionetas = [
        ("Hyundai", "Porter H100 Refrigerada", "Camioneta Reparto", 1500, 24.0, 24500, "Sí"),
        ("Kia", "Bongo K2700 Furgón", "Camioneta Reparto", 1500, 25.0, 23000, "No"),
        ("Daihatsu", "Delta Urbano 2T", "Camioneta Reparto", 2000, 22.0, 25000, "Sí"),
    ]
    reparto_sd_medianos = [
        ("Isuzu", "NPR 4.5T Thermo King", "Camión Mediano", 4500, 18.0, 36000, "Sí"),
        ("Hino", "Serie 300 5T Furgón", "Camión Mediano", 5000, 17.5, 35000, "No"),
        ("Mitsubishi Fuso", "Canter FE84 Refrigerado", "Camión Mediano", 4800, 18.0, 37000, "Sí"),
    ]
    reparto_prov_grandes = [
        ("Hino", "Serie 500 10T Thermo King", "Camión Grande Refrigerado", 10000, 12.0, 58000, "Sí"),
        ("Isuzu", "FVR 12T Furgón Seco", "Camión Grande", 12000, 11.5, 54000, "No"),
        ("Freightliner", "M2 106 14T Refrigerado", "Camión Grande Refrigerado", 14000, 10.5, 68000, "Sí"),
        ("Mack", "MD7 12T Furgón Mixto", "Camión Grande Refrigerado", 12000, 11.0, 64000, "Sí"),
        ("Isuzu", "FRR 8T Thermo King", "Camión Grande Refrigerado", 8000, 13.5, 49000, "Sí"),
    ]

    # 1..10 Vehículos Vendedores SD
    for i in range(10):
        m, mod, tipo, cap, kpg, mant = carros_sd[i % len(carros_sd)]
        vehiculos.append({
            "Codigo_Vehiculo": f"VEH-{v_idx:03d}", "Placa_RD": placa_rd("A"),
            "Flota_Operacion": "Comercial - Preventa SD", "Marca": m, "Modelo": mod,
            "Tipo_Vehiculo": tipo, "Anio_Fabricacion": rng.choice([2022, 2023, 2024]),
            "Capacidad_Kg": cap, "Refrigerado": "No", "Consumo_Km_Galon": kpg,
            "Costo_Mantenimiento_Mensual_RD": mant, "Base_Operacion": "CEDIS Santo Domingo",
        })
        v_idx += 1

    # 11..25 Motorizados Vendedores SD
    for i in range(15):
        m, mod, tipo, cap, kpg, mant = motores_sd[i % len(motores_sd)]
        vehiculos.append({
            "Codigo_Vehiculo": f"VEH-{v_idx:03d}", "Placa_RD": placa_rd("K"),
            "Flota_Operacion": "Comercial - Motorizado SD", "Marca": m, "Modelo": mod,
            "Tipo_Vehiculo": tipo, "Anio_Fabricacion": rng.choice([2022, 2023, 2024]),
            "Capacidad_Kg": cap, "Refrigerado": "No", "Consumo_Km_Galon": kpg,
            "Costo_Mantenimiento_Mensual_RD": mant, "Base_Operacion": "CEDIS Santo Domingo",
        })
        v_idx += 1

    # 26..50 Vehículos Vendedores Provincias
    for i in range(25):
        m, mod, tipo, cap, kpg, mant = carros_prov[i % len(carros_prov)]
        vehiculos.append({
            "Codigo_Vehiculo": f"VEH-{v_idx:03d}", "Placa_RD": placa_rd("L"),
            "Flota_Operacion": "Comercial - Preventa Interior", "Marca": m, "Modelo": mod,
            "Tipo_Vehiculo": tipo, "Anio_Fabricacion": rng.choice([2022, 2023, 2024]),
            "Capacidad_Kg": cap, "Refrigerado": "No", "Consumo_Km_Galon": kpg,
            "Costo_Mantenimiento_Mensual_RD": mant, "Base_Operacion": "Regional Interior",
        })
        v_idx += 1

    # 51..56 Camionetas Reparto SD
    for i in range(6):
        m, mod, tipo, cap, kpg, mant, ref = reparto_sd_camionetas[i % len(reparto_sd_camionetas)]
        vehiculos.append({
            "Codigo_Vehiculo": f"VEH-{v_idx:03d}", "Placa_RD": placa_rd("L"),
            "Flota_Operacion": "Logística - Reparto Urbano SD", "Marca": m, "Modelo": mod,
            "Tipo_Vehiculo": tipo, "Anio_Fabricacion": rng.choice([2021, 2022, 2023, 2024]),
            "Capacidad_Kg": cap, "Refrigerado": ref, "Consumo_Km_Galon": kpg,
            "Costo_Mantenimiento_Mensual_RD": mant, "Base_Operacion": "CEDIS Santo Domingo",
        })
        v_idx += 1

    # 57..62 Camiones Medianos Reparto SD
    for i in range(6):
        m, mod, tipo, cap, kpg, mant, ref = reparto_sd_medianos[i % len(reparto_sd_medianos)]
        vehiculos.append({
            "Codigo_Vehiculo": f"VEH-{v_idx:03d}", "Placa_RD": placa_rd("L"),
            "Flota_Operacion": "Logística - Reparto Urbano SD", "Marca": m, "Modelo": mod,
            "Tipo_Vehiculo": tipo, "Anio_Fabricacion": rng.choice([2021, 2022, 2023, 2024]),
            "Capacidad_Kg": cap, "Refrigerado": ref, "Consumo_Km_Galon": kpg,
            "Costo_Mantenimiento_Mensual_RD": mant, "Base_Operacion": "CEDIS Santo Domingo",
        })
        v_idx += 1

    # 63..82 Camiones Grandes Reparto Troncales Provincias (20 unidades)
    for i in range(20):
        m, mod, tipo, cap, kpg, mant, ref = reparto_prov_grandes[i % len(reparto_prov_grandes)]
        vehiculos.append({
            "Codigo_Vehiculo": f"VEH-{v_idx:03d}", "Placa_RD": placa_rd("L"),
            "Flota_Operacion": "Logística - Troncales Provincias", "Marca": m, "Modelo": mod,
            "Tipo_Vehiculo": tipo, "Anio_Fabricacion": rng.choice([2021, 2022, 2023, 2024]),
            "Capacidad_Kg": cap, "Refrigerado": ref, "Consumo_Km_Galon": kpg,
            "Costo_Mantenimiento_Mensual_RD": mant, "Base_Operacion": "CEDIS Santo Domingo",
        })
        v_idx += 1

    return pd.DataFrame(vehiculos)


def construir_personal_y_rrhh(perfiles_ru: list, rng: random.Random) -> tuple:
    """
    Construye con fotos reales de RandomUser API:
    - Dim_Supervisores (8)
    - Dim_Vendedores (50)
    - Dim_Choferes (32)
    - Dim_Empleados_RRHH (115: 8 Sup + 50 Ven + 32 Cho + 25 Planta/Almacén/Admin)
    """
    ru_idx = 0

    def next_person(genero_pref=None):
        nonlocal ru_idx
        p = perfiles_ru[ru_idx % len(perfiles_ru)]
        ru_idx += 1
        nombre = f"{p['name']['first']} {p['name']['last']}"
        foto = p["picture"]["large"]
        email_base = f"{p['name']['first'].lower()}.{p['name']['last'].lower()}".replace(" ", "")
        email = f"{email_base}{ru_idx}@distribuidorard.com.do"
        tel = f"809-{rng.randint(200, 999)}-{rng.randint(1000, 9999)}"
        return nombre, foto, email, tel

    # 1. Supervisores (8)
    sup_specs = [
        ("SUP-01", "Distrito Nacional Norte / Centro", "Gran Santo Domingo", 88000),
        ("SUP-02", "Distrito Nacional Sur / Oeste", "Gran Santo Domingo", 86000),
        ("SUP-03", "Santo Domingo Este / Boca Chica", "Gran Santo Domingo", 85000),
        ("SUP-04", "Santo Domingo Norte / Oeste / Alcarrizos", "Gran Santo Domingo", 85000),
        ("SUP-05", "Cibao Central (Santiago / La Vega / Moca)", "Norte / Cibao", 84000),
        ("SUP-06", "Cibao Nordeste y Línea Noroeste", "Norte / Cibao", 82000),
        ("SUP-07", "Región Este (Punta Cana / Romana / SPM)", "Este", 84000),
        ("SUP-08", "Región Sur (San Cristóbal a Pedernales)", "Sur", 82000),
    ]
    supervisores = []
    empleados = []
    emp_counter = 1

    for cod_s, zona_s, macro_s, sal_s in sup_specs:
        nom, foto, email, tel = next_person()
        f_ing = datetime(rng.randint(2017, 2021), rng.randint(1, 12), rng.randint(1, 28))
        supervisores.append({
            "Codigo_Supervisor": cod_s,
            "Supervisor": nom,
            "Foto_URL": foto,
            "Email_Corporativo": email,
            "Telefono": tel,
            "Zona_Supervision": zona_s,
            "Macro_Region": macro_s,
            "Salario_Base_RD": sal_s,
            "Fecha_Ingreso": f_ing,
        })
        empleados.append({
            "Codigo_Empleado": f"EMP-{emp_counter:04d}",
            "Codigo_Rol_Ref": cod_s,
            "Nombre_Completo": nom,
            "Foto_URL": foto,
            "Departamento": "Dirección Comercial",
            "Puesto": "Supervisor Regional de Ventas",
            "Macro_Region": macro_s,
            "Fecha_Ingreso": f_ing,
            "Salario_Base_RD": sal_s,
            "Elegible_Horas_Extras": "No",
            "Elegible_Comisiones": "Sí",
            "Estado_Empleado": "Activo",
        })
        emp_counter += 1

    # 2. Vendedores (50) — asignados 1:1 a RUTAS_EXCLUSIVAS_50 y VEH-001..VEH-050
    vendedores = []
    for idx, ruta in enumerate(RUTAS_EXCLUSIVAS_50, start=1):
        cod_ruta, nom_zona, cod_prov, provs_cub, lat_c, lon_c, rad_deg, tipo_f, cod_sup = ruta
        cod_v = f"VEN-{idx:03d}"
        cod_veh = f"VEH-{idx:03d}"
        nom, foto, email, tel = next_person()
        f_ing = datetime(rng.randint(2019, 2023), rng.randint(1, 12), rng.randint(1, 28))
        prov_info = PROV_MAP[cod_prov]

        if tipo_f == "Vehículo Urbano SD":
            nivel, sal_base, com_pct = "Ejecutivo Cuentas Clave", rng.choice([42000, 45000, 48000]), 0.025
        elif tipo_f == "Motorizado SD":
            nivel, sal_base, com_pct = "Preventista Motorizado", rng.choice([28000, 30000, 32000]), 0.030
        else:
            nivel, sal_base, com_pct = "Ejecutivo Regional", rng.choice([36000, 38000, 42000]), 0.028

        # Desempeño individual realista (entre 0.85 y 1.15)
        perf_factor = round(rng.uniform(0.86, 1.15), 3)
        # Disciplina GPS realista (la mayoría 85-97% presencial; algunos pocos 60-78% para detectar con BI!)
        disciplina_gps = round(rng.uniform(0.82, 0.96) if rng.random() > 0.14 else rng.uniform(0.58, 0.76), 3)

        vendedores.append({
            "Codigo_Vendedor": cod_v,
            "Vendedor": nom,
            "Foto_URL": foto,
            "Email_Corporativo": email,
            "Telefono": tel,
            "Codigo_Supervisor": cod_sup,
            "Codigo_Ruta": cod_ruta,
            "Micro_Zona_Exclusiva": nom_zona,
            "Codigo_Provincia_Base": cod_prov,
            "Macro_Region": prov_info[3],
            "Tipo_Fuerza": tipo_f,
            "Nivel_Comercial": nivel,
            "Codigo_Vehiculo": cod_veh,
            "Salario_Base_RD": sal_base,
            "Comision_Pct": com_pct,
            "Fecha_Ingreso": f_ing,
            "_Perf_Factor": perf_factor,
            "_Disciplina_GPS": disciplina_gps,
            "_Lat_Centro": lat_c,
            "_Lon_Centro": lon_c,
            "_Radio_Deg": rad_deg,
            "_Provincias_Cubiertas": ",".join(provs_cub),
        })
        empleados.append({
            "Codigo_Empleado": f"EMP-{emp_counter:04d}",
            "Codigo_Rol_Ref": cod_v,
            "Nombre_Completo": nom,
            "Foto_URL": foto,
            "Departamento": "Ventas y Preventa",
            "Puesto": nivel,
            "Macro_Region": prov_info[3],
            "Fecha_Ingreso": f_ing,
            "Salario_Base_RD": sal_base,
            "Elegible_Horas_Extras": "No",
            "Elegible_Comisiones": "Sí",
            "Estado_Empleado": "Activo",
        })
        emp_counter += 1

    # 3. Choferes de Reparto (32) — asignados 1:1 a VEH-051..VEH-082
    zonas_choferes = (
        [("Gran Santo Domingo", "Reparto Urbano SD", "Categoría 3", 32000)] * 12
        + [("Norte / Cibao", "Troncal Norte / Cibao", "Categoría 4 (Pesado)", 42000)] * 9
        + [("Este", "Troncal Este", "Categoría 4 (Pesado)", 41000)] * 5
        + [("Sur", "Troncal Sur", "Categoría 4 (Pesado)", 41000)] * 6
    )
    choferes = []
    for idx, (macro_c, tipo_ruta, lic, sal_c) in enumerate(zonas_choferes, start=1):
        cod_ch = f"CHO-{idx:03d}"
        cod_veh = f"VEH-{50 + idx:03d}"
        nom, foto, email, tel = next_person()
        f_ing = datetime(rng.randint(2019, 2023), rng.randint(1, 12), rng.randint(1, 28))
        sal_real = sal_c + rng.choice([-2000, 0, 2000, 3000])
        choferes.append({
            "Codigo_Chofer": cod_ch,
            "Chofer": nom,
            "Foto_URL": foto,
            "Telefono": tel,
            "Licencia_Tipo": lic,
            "Tipo_Ruta_Logistica": tipo_ruta,
            "Macro_Region_Asignada": macro_c,
            "Codigo_Vehiculo": cod_veh,
            "Base_Salida": "CEDIS Santo Domingo",
            "Salario_Base_RD": sal_real,
            "Fecha_Ingreso": f_ing,
            "_Puntualidad_Factor": round(rng.uniform(0.84, 0.98), 3),
        })
        empleados.append({
            "Codigo_Empleado": f"EMP-{emp_counter:04d}",
            "Codigo_Rol_Ref": cod_ch,
            "Nombre_Completo": nom,
            "Foto_URL": foto,
            "Departamento": "Logística y Distribución",
            "Puesto": f"Chofer {tipo_ruta}",
            "Macro_Region": macro_c,
            "Fecha_Ingreso": f_ing,
            "Salario_Base_RD": sal_real,
            "Elegible_Horas_Extras": "Sí",
            "Elegible_Comisiones": "No",
            "Estado_Empleado": "Activo",
        })
        emp_counter += 1

    # 4. Personal Planta, Almacén, Créditos, Marketing y Finanzas (25)
    otros_roles = [
        ("Producción y Planta", "Operario de Línea", 26500, "Sí", 8),
        ("Producción y Planta", "Supervisor de Calidad y Planta", 58000, "No", 2),
        ("Almacén e Inventario", "Auxiliar de Almacén FEFO / Montacarguista", 27500, "Sí", 7),
        ("Almacén e Inventario", "Encargado de Inventario CEDIS", 54000, "No", 1),
        ("Créditos y Cobros", "Analista de Cartera CxC", 42000, "No", 3),
        ("Marketing y Trade", "Especialista Trade Marketing", 52000, "No", 2),
        ("Gestión Humana y Finanzas", "Analista RRHH / Contabilidad DGII", 56000, "No", 2),
    ]
    for dept, puesto, sal, he, cant in otros_roles:
        for _ in range(cant):
            nom, foto, _, _ = next_person()
            f_ing = datetime(rng.randint(2018, 2023), rng.randint(1, 12), rng.randint(1, 28))
            empleados.append({
                "Codigo_Empleado": f"EMP-{emp_counter:04d}",
                "Codigo_Rol_Ref": f"ADM-{emp_counter:04d}",
                "Nombre_Completo": nom,
                "Foto_URL": foto,
                "Departamento": dept,
                "Puesto": puesto,
                "Macro_Region": "Gran Santo Domingo",
                "Fecha_Ingreso": f_ing,
                "Salario_Base_RD": sal + rng.choice([-1500, 0, 2000, 3500]),
                "Elegible_Horas_Extras": he,
                "Elegible_Comisiones": "No",
                "Estado_Empleado": "Activo",
            })
            emp_counter += 1

    return (
        pd.DataFrame(supervisores),
        pd.DataFrame(vendedores),
        pd.DataFrame(choferes),
        pd.DataFrame(empleados),
    )


def construir_clientes_5000(df_vendedores: pd.DataFrame, rng: random.Random) -> pd.DataFrame:
    """
    Genera exactamente 5,000 clientes georreferenciados en las 32 demarcaciones de RD:
    - 100% asignados a un vendedor/rutero exclusivo (cero solapamientos).
    - ~53% en Gran Santo Domingo, ~27% Norte/Cibao, ~11% Este, ~9% Sur.
    - 10 tipos de negocio retail/B2B con RNC (Módulo 11) o Cédula (Luhn) válidos DGII.
    """
    # (Tipo_Negocio, Segmento, Peso_Clientes, Usa_RNC_Prob, Comprobante_Default, Frec_Visita, Metodos_Pago, Limite_Cred_Min, Limite_Cred_Max, Peso_Ticket, Riesgo_Mora)
    TIPOS_NEGOCIO = [
        ("Colmado", "Tradicional / Canal Detalle", 0.36, 0.35, "E32", "Semanal", ["Efectivo", "Transferencia", "Crédito 15 Días"], 15000, 75000, 1.0, 1.0),
        ("Cafetería / Comedor", "Tradicional / Canal Detalle", 0.14, 0.45, "E31", "Semanal", ["Efectivo", "Transferencia", "Tarjeta Débito"], 10000, 50000, 0.9, 0.8),
        ("Persona Física / Consumidor Final", "B2C / Directo", 0.14, 0.00, "E32", "Mensual", ["Efectivo", "Tarjeta Débito", "Tarjeta Crédito"], 0, 0, 0.5, 0.0),
        ("Minimarket / Bodega", "Retail Moderno Pequeño", 0.12, 0.85, "E31", "Semanal", ["Transferencia", "Tarjeta Crédito", "Crédito 30 Días"], 80000, 250000, 1.8, 0.9),
        ("Supermercado Independiente", "Retail Moderno", 0.08, 1.00, "E31", "Semanal", ["Transferencia", "Crédito 30 Días", "Crédito 60 Días"], 300000, 950000, 3.6, 1.1),
        ("Almacén de Provisiones", "Mayorista", 0.05, 1.00, "E31", "Quincenal", ["Transferencia", "Crédito 30 Días", "Crédito 60 Días"], 400000, 1200000, 4.2, 1.3),
        ("Distribuidora", "Mayorista", 0.04, 1.00, "E31", "Quincenal", ["Transferencia", "Crédito 30 Días", "Crédito 60 Días"], 500000, 1600000, 4.8, 1.2),
        ("HORECA (Hotel / Restaurante)", "Corporativa B2B", 0.035, 1.00, "E31", "Semanal", ["Transferencia", "Crédito 30 Días", "Tarjeta Crédito"], 250000, 900000, 3.2, 0.9),
        ("Casa Distribuidora Mayorista", "Key Account Mayorista", 0.02, 1.00, "E31", "Semanal", ["Transferencia", "Crédito 30 Días", "Crédito 60 Días"], 900000, 2500000, 6.0, 1.0),
        ("Cadena de Supermercados", "Key Account Retail", 0.015, 1.00, "E31", "Semanal", ["Transferencia", "Crédito 60 Días"], 1500000, 4500000, 7.5, 0.7),
    ]

    prefijos_nombre = {
        "Colmado": ["Colmado", "Colmadón", "Súper Colmado", "Provisiones"],
        "Cafetería / Comedor": ["Cafetería", "Comedor", "Fritura & Café", "Panadería y Café"],
        "Minimarket / Bodega": ["Minimarket", "Bodega Express", "Market 24/7", "Súper Bodega"],
        "Supermercado Independiente": ["Supermercado", "Hipermercado", "Súper Tienda"],
        "Almacén de Provisiones": ["Almacén", "Almacenes Unidos", "Provisiones Mayoristas"],
        "Distribuidora": ["Distribuidora", "Comercializadora", "Suplidora"],
        "HORECA (Hotel / Restaurante)": ["Hotel", "Restaurante", "Resort & Lounge", "Catering"],
        "Casa Distribuidora Mayorista": ["Casa Distribuidora", "Grupo Mayorista", "Consorcio Comercial"],
        "Cadena de Supermercados": ["Cadena Súper", "Grupo Supermercados", "Hiper Centros"],
    }
    raices_rd = [
        "La Bendición", "El Progreso", "Quisqueya", "Ozama", "Cibao", "Duarte", "San José",
        "La Familia", "Del Valle", "Caribe", "Antillas", "La Altagracia", "El Sol", "Los Hermanos",
        "La Victoria", "Mi Pueblo", "El Económico", "La Confianza", "Nacional", "Del Este",
        "La Esquina", "San Miguel", "Santa Rosa", "El Paraíso", "Estrella", "Metropolitano",
        "Las Palmas", "El Buen Precio", "Real", "Universal", "Central", "La Unión",
        "Bella Vista", "Los Ángeles", "El Triunfo", "Colonial", "Merengue", "Trópico",
    ]
    nombres_pf = [
        "Juan", "María", "Carlos", "Ana", "José", "Laura", "Pedro", "Carmen", "Luis", "Sofía",
        "Miguel", "Paola", "Roberto", "Yolanda", "Rafael", "Kenia", "Ramón", "Patricia", "Diego", "Evelyn",
        "Víctor", "Mónica", "Héctor", "Claudia", "Francisco", "Lucía", "Andrés", "Rosa", "Manuel", "Génesis",
    ]
    apellidos_pf = [
        "Peña", "Rodríguez", "Pérez", "Martínez", "García", "Sánchez", "Ramírez", "Cruz", "Gómez", "Díaz",
        "Reyes", "Morales", "Castillo", "Jiménez", "Mejía", "Rosario", "Núñez", "Santana", "Vargas", "Batista",
        "Polanco", "Tavárez", "Marte", "Cordero", "Guzmán", "Bautista", "Méndez", "De la Cruz", "Mercedes", "Almonte",
    ]
    dias_rutero = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"]

    # Cuota de clientes por vendedor proporcional al peso comercial de su territorio (total = 5,000)
    pesos_ven = []
    for _, v in df_vendedores.iterrows():
        tf = v["Tipo_Fuerza"]
        if tf == "Motorizado SD":
            pesos_ven.append(118.0)   # Alta densidad de colmados/cafeterías en SD
        elif tf == "Vehículo Urbano SD":
            pesos_ven.append(88.0)    # B2B / Supermercados / Corporativos SD
        else:
            provs = v["_Provincias_Cubiertas"].split(",")
            peso_p = sum(PROV_MAP[p][7] for p in provs)
            # Dividir peso si varios vendedores comparten la misma provincia (ej. Santiago 4, La Vega 2)
            pesos_ven.append(max(45.0, peso_p * 14.0))

    pesos_ven = np.array(pesos_ven, dtype=float)
    cuotas = np.floor(pesos_ven / pesos_ven.sum() * 5000).astype(int)
    diff = 5000 - int(cuotas.sum())
    for i in range(diff):
        cuotas[i % len(cuotas)] += 1

    rncs_usados = set()
    ceds_usadas = set()
    clientes = []
    cli_id = 1

    pesos_tipo = np.array([t[2] for t in TIPOS_NEGOCIO], dtype=float)
    pesos_tipo /= pesos_tipo.sum()

    # Pesos ajustados por tipo de fuerza del vendedor (Motorizados atienden más colmados/cafeterías; Vehículos SD más Supermercados/Mayoristas)
    pesos_motor = np.array([0.48, 0.19, 0.16, 0.11, 0.03, 0.015, 0.005, 0.01, 0.00, 0.00])
    pesos_motor /= pesos_motor.sum()
    pesos_b2b_sd = np.array([0.16, 0.08, 0.10, 0.14, 0.15, 0.09, 0.08, 0.07, 0.07, 0.06])
    pesos_b2b_sd /= pesos_b2b_sd.sum()

    for v_i, (_, v) in enumerate(df_vendedores.iterrows()):
        n_cli_v = int(cuotas[v_i])
        provs_v = v["_Provincias_Cubiertas"].split(",")
        tf = v["Tipo_Fuerza"]
        p_t = pesos_motor if tf == "Motorizado SD" else (pesos_b2b_sd if tf == "Vehículo Urbano SD" else pesos_tipo)
        tipos_idx = np.random.choice(len(TIPOS_NEGOCIO), size=n_cli_v, p=p_t)

        for k in range(n_cli_v):
            t_info = TIPOS_NEGOCIO[tipos_idx[k]]
            tipo_neg, seg, _, prob_rnc, ecf_def, frec_v, metodos, lim_min, lim_max, peso_tk, riesgo_m = t_info

            # Seleccionar provincia dentro del corredor exclusivo del vendedor
            cod_prov = provs_v[k % len(provs_v)]
            p_info = PROV_MAP[cod_prov]

            # Coordenadas GPS exclusivas acotadas al territorio del vendedor (sin pisar otra ruta)
            if len(provs_v) == 1:
                lat_base, lon_base, rad = v["_Lat_Centro"], v["_Lon_Centro"], v["_Radio_Deg"]
            else:
                lat_base, lon_base, rad = p_info[4], p_info[5], 0.018

            ang = rng.uniform(0, 2 * math.pi)
            r_dist = rad * math.sqrt(rng.uniform(0.02, 1.0))
            lat_c = round(lat_base + r_dist * math.cos(ang), 6)
            lon_c = round(lon_base + r_dist * math.sin(ang), 6)

            # Nombre comercial realista
            if tipo_neg == "Persona Física / Consumidor Final":
                nombre_cli = f"{rng.choice(nombres_pf)} {rng.choice(apellidos_pf)} {rng.choice(apellidos_pf)}"
            else:
                pref = rng.choice(prefijos_nombre[tipo_neg])
                raiz = rng.choice(raices_rd)
                sufijo = rng.choice(["SRL", "SA", "EIRL", ""]) if prob_rnc >= 0.8 else ""
                num_suc = f" #{rng.randint(1, 18)}" if tipo_neg in ("Cadena de Supermercados", "Colmado") and rng.random() < 0.35 else ""
                nombre_cli = f"{pref} {raiz}{num_suc} {sufijo}".strip()

            # RNC (Módulo 11) o Cédula (Módulo 10 Luhn) matemáticamente válido DGII
            usa_rnc = rng.random() < prob_rnc
            if usa_rnc:
                doc_fiscal = generar_rnc_valido(rng, rncs_usados)
                tipo_doc = "RNC"
                # Pequeña fracción de regímenes especiales (Zonas Francas/Hoteles) o Gubernamental
                if tipo_neg == "HORECA (Hotel / Restaurante)" and rng.random() < 0.08:
                    ecf_tipo = "E44"
                elif tipo_neg == "Casa Distribuidora Mayorista" and rng.random() < 0.05:
                    ecf_tipo = "E45"
                else:
                    ecf_tipo = "E31"
            else:
                doc_fiscal = generar_cedula_valida(rng, p_info[6], ceds_usadas)
                tipo_doc = "Cédula"
                ecf_tipo = "E32"

            lim_cred = int(round(rng.uniform(lim_min, lim_max) / 5000.0) * 5000) if lim_max > 0 else 0
            f_alta = datetime(rng.randint(2020, 2023), rng.randint(1, 12), rng.randint(1, 28))

            clientes.append({
                "Codigo_Cliente": f"CLI-{cli_id:05d}",
                "Cliente": nombre_cli,
                "Tipo_Negocio": tipo_neg,
                "Segmento_Comercial": seg,
                "Tipo_Documento_DGII": tipo_doc,
                "RNC_Cedula": doc_fiscal,
                "Tipo_Comprobante_Default": ecf_tipo,
                "Codigo_Provincia": cod_prov,
                "Provincia": p_info[1],
                "Macro_Region": p_info[3],
                "Latitud": lat_c,
                "Longitud": lon_c,
                "Codigo_Vendedor": v["Codigo_Vendedor"],
                "Codigo_Ruta": v["Codigo_Ruta"],
                "Dia_Visita_Rutero": dias_rutero[k % len(dias_rutero)],
                "Frecuencia_Visita": frec_v,
                "Metodos_Pago_Habilitados": ", ".join(metodos),
                "Limite_Credito_RD": lim_cred,
                "Fecha_Alta_Cliente": f_alta,
                "_Peso_Ticket": peso_tk,
                "_Riesgo_Mora": riesgo_m,
            })
            cli_id += 1

    return pd.DataFrame(clientes)


def construir_campanas_marketing() -> pd.DataFrame:
    campanas = [
        ("CMP-001", "Arranque Escolar & Despensa 2024", "Trade Marketing Colmados", "2024-01-05", "2024-02-28", 420000, "Incrementar cobertura en colmados"),
        ("CMP-002", "Semana Santa Fresca 2024", "Activación Supermercados", "2024-03-01", "2024-04-15", 580000, "Impulsar bebidas, pescados/enlatados y perecederos"),
        ("CMP-003", "Madres & Hogar Dominicano 2024", "Digital Meta / Google Ads", "2024-05-01", "2024-06-15", 460000, "Tráfico B2C y combos familiares"),
        ("CMP-004", "Verano Refrescante RD 2024", "Material POP + Trade", "2024-07-01", "2024-08-31", 510000, "Rotación bebidas y snacks"),
        ("CMP-005", "Vuelta a Clases Lonchera 2024", "Combo Mayoristas & B2B", "2024-08-15", "2024-10-15", 490000, "Lácteos, panadería y embutidos"),
        ("CMP-006", "Black Friday & Navidad Masiva 2024", "Omnicanal Nacional", "2024-11-01", "2024-12-31", 980000, "Pico máximo anual cadenas y mayoristas"),
        ("CMP-007", "Cuesta de Enero Ahorro 2025", "Trade Marketing Colmados", "2025-01-05", "2025-02-28", 450000, "Retención canasta básica"),
        ("CMP-008", "Semana Santa Premium 2025", "Activación Supermercados", "2025-03-01", "2025-04-30", 640000, "Volumen en carnes, bebidas y granos"),
        ("CMP-009", "Mes de las Madres Combo 2025", "Digital Meta / Google Ads", "2025-05-01", "2025-06-30", 520000, "Captación nuevos negocios HORECA y retail"),
        ("CMP-010", "Verano & Turismo Este/Norte 2025", "Trade HORECA & Playas", "2025-07-01", "2025-08-31", 610000, "Expansión Punta Cana, Puerto Plata, Samaná"),
        ("CMP-011", "Fidelización Colmadones Quincena 2025", "Descuento Volumen Preventa", "2025-09-01", "2025-10-31", 540000, "Aumentar ticket promedio colmados"),
        ("CMP-012", "Mega Navidad & Año Nuevo 2025", "Omnicanal Nacional", "2025-11-01", "2025-12-31", 1150000, "Récord anual de facturación"),
        ("CMP-013", "Inicio Año Canasta Inteligente 2026", "Trade Marketing Colmados", "2026-01-05", "2026-02-28", 490000, "Sostener crecimiento Q1 2026"),
        ("CMP-014", "Semana Santa & Verano Temprano 2026", "Activación Supermercados", "2026-03-01", "2026-04-30", 690000, "Impulso perecederos y bebidas"),
        ("CMP-015", "Plan Quincena Digital & B2B 2026", "Digital + Televenta + Preventa", "2026-05-01", "2026-06-30", 580000, "Conversión de pedidos y upselling"),
        ("CMP-016", "Reactivación SKUs Rotación Lenta", "Liquidación Inteligente", "2024-09-01", "2025-02-28", 320000, "Acelerar inventario clase C"),
        ("CMP-017", "Expansión Cadenas Nacionales 2025", "Key Account Trade", "2025-02-01", "2025-11-30", 720000, "Acuerdos comerciales grandes superficies"),
        ("CMP-018", "Impulso Facturación Electrónica B2B", "CRM & Loyalty", "2026-01-15", "2026-06-30", 380000, "Formalización clientes RNC e-CF"),
        ("CMP-019", "Arranque Despensa & Colmados 2023", "Trade Marketing Colmados", "2023-01-05", "2023-02-28", 370000, "Incrementar cobertura en colmados"),
        ("CMP-020", "Semana Santa Tradicional 2023", "Activación Supermercados", "2023-03-01", "2023-04-15", 510000, "Impulsar bebidas, pescados/enlatados y perecederos"),
        ("CMP-021", "Mes de las Madres RD 2023", "Digital Meta / Google Ads", "2023-05-01", "2023-06-15", 410000, "Tráfico B2C y combos familiares"),
        ("CMP-022", "Verano Fresco & Bebidas 2023", "Material POP + Trade", "2023-07-01", "2023-08-31", 450000, "Rotación bebidas y snacks"),
        ("CMP-023", "Regreso a Clases Mayorista 2023", "Combo Mayoristas & B2B", "2023-08-15", "2023-10-15", 430000, "Lácteos, panadería y embutidos"),
        ("CMP-024", "Black Friday & Navidad 2023", "Omnicanal Nacional", "2023-11-01", "2023-12-31", 860000, "Pico máximo anual cadenas y mayoristas"),
    ]
    df = pd.DataFrame(
        campanas,
        columns=[
            "Codigo_Campana", "Nombre_Campana", "Canal_Marketing",
            "Fecha_Inicio", "Fecha_Fin", "Presupuesto_RD", "Objetivo_Comercial",
        ],
    )
    df["Fecha_Inicio"] = pd.to_datetime(df["Fecha_Inicio"])
    df["Fecha_Fin"] = pd.to_datetime(df["Fecha_Fin"])
    return df
