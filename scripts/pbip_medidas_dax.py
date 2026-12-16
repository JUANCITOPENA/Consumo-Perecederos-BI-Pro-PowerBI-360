# -*- coding: utf-8 -*-
"""
Módulo PBIP-2: Motor Maestro de 85+ Medidas DAX para _Medidas.tmdl
Cumple estrictamente:
- Estándar Formateo DAX JPV: SIEMPRE "RD$ " & FORMAT(valor, "#,##0") (prohibido "RD$ #,0" dentro de FORMAT).
- Protección contra (En blanco): COALESCE(..., 0) y DIVIDE(..., ..., 0).
- Gramática TMDL estricta: triple backtick ``` en medidas multilínea + lineageTag único por medida.
- Incluye: Inteligencia de Tiempo SPLY/YoY, 4 HTML KPI Boards 1x6, 4 Narrativas Storytelling,
  2 Paneles SVG de Machine Learning / Clustering / Pareto ABC / Waterfall P&L + OKR/ROI/ROE,
  4 Tooltips HD con fotos RandomUser API, y Perfil Institucional Autor JPV.
"""

import uuid


def _g() -> str:
    return str(uuid.uuid4())


def _measure(name: str, expr: str, folder: str, fmt: str = None) -> str:
    q_name = f"'{name}'" if any(ch in name for ch in " %-/()&.#") else name
    lines = []
    if "\n" in expr.strip():
        lines.append(f"\tmeasure {q_name} = ```")
        for ln in expr.strip().splitlines():
            lines.append(f"\t\t{ln}")
        lines.append("\t\t```")
    else:
        lines.append(f"\tmeasure {q_name} = {expr.strip()}")
    if fmt:
        lines.append(f"\t\tformatString: {fmt}")
    lines.append(f"\t\tdisplayFolder: {folder}")
    lines.append(f"\t\tlineageTag: {_g()}")
    lines.append("")
    return "\n".join(lines)


def construir_medidas_tmdl() -> tuple:
    """Retorna (texto_tmdl_completo, lista_de_nombres_de_medidas)."""
    m_list = []

    def add(name: str, expr: str, folder: str, fmt: str = None):
        m_list.append((name, _measure(name, expr, folder, fmt)))

    # ==========================================================================
    # 01. VENTAS, COSTOS, MARGEN E INTELIGENCIA DE TIEMPO (SPLY / YoY)
    # ==========================================================================
    f1 = "01. Ventas y Rentabilidad"
    add("Ventas Netas", "COALESCE(SUM(Fact_Ventas[Subtotal_Neto]), 0)", f1, "#,##0")
    add("Ventas Netas SPLY", "COALESCE(CALCULATE([Ventas Netas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f1, "#,##0")
    add("Var % Ventas YoY", "DIVIDE([Ventas Netas] - [Ventas Netas SPLY], [Ventas Netas SPLY], 0)", f1, "+0.0%;-0.0%;0.0%")
    add("Total Facturado c/ITBIS", "COALESCE(SUM(Fact_Ventas[Total_Neto]), 0)", f1, "#,##0")
    add("ITBIS Recaudado", "COALESCE(SUM(Fact_Ventas[ITBIS_Neto]), 0)", f1, "#,##0")
    add("Descuentos Comerciales", "COALESCE(SUM(Fact_Ventas[Descuento_Monto]), 0)", f1, "#,##0")
    add("Costo Ventas", "COALESCE(SUM(Fact_Ventas[Costo_Neto]), 0)", f1, "#,##0")
    add("Costo Ventas SPLY", "COALESCE(CALCULATE([Costo Ventas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f1, "#,##0")
    add("Var % Costos YoY", "DIVIDE([Costo Ventas] - [Costo Ventas SPLY], [Costo Ventas SPLY], 0)", f1, "+0.0%;-0.0%;0.0%")
    add("Margen Bruto", "COALESCE(SUM(Fact_Ventas[Margen_Neto]), 0)", f1, "#,##0")
    add("Margen Bruto SPLY", "COALESCE(CALCULATE([Margen Bruto], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f1, "#,##0")
    add("Var % Margen YoY", "DIVIDE([Margen Bruto] - [Margen Bruto SPLY], [Margen Bruto SPLY], 0)", f1, "+0.0%;-0.0%;0.0%")
    add("% Margen", "DIVIDE([Margen Bruto], [Ventas Netas], 0)", f1, "0.0%")
    add("% Margen SPLY", "COALESCE(CALCULATE([% Margen], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f1, "0.0%")
    add("Unidades Vendidas", "COALESCE(SUM(Fact_Ventas[Cantidad]), 0)", f1, "#,##0")
    add("Unidades Vendidas SPLY", "COALESCE(CALCULATE([Unidades Vendidas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f1, "#,##0")
    add("Total Facturas", "COALESCE(DISTINCTCOUNT(Fact_Ventas[ID_Venta]), 0)", f1, "#,##0")
    add("Ticket Promedio", "DIVIDE([Ventas Netas], [Total Facturas], 0)", f1, "#,##0")

    # ==========================================================================
    # 02. METAS, OKRs Y CUMPLIMIENTO PEDIDOS -> FACTURACIÓN (85%-110%)
    # ==========================================================================
    f2 = "02. Metas, Pedidos y OKRs"
    add("Meta Comercial", "COALESCE(SUM(Fact_Metas_Comerciales[Meta_Venta_Neta]), 0)", f2, "#,##0")
    add("Meta Comercial SPLY", "COALESCE(CALCULATE([Meta Comercial], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f2, "#,##0")
    add("% Cumplimiento Meta", "DIVIDE([Ventas Netas], [Meta Comercial], 0)", f2, "0.0%")
    add("% Cumplimiento Meta SPLY", "COALESCE(CALCULATE([% Cumplimiento Meta], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f2, "0.0%")
    add("Unidades Pedidas", "COALESCE(SUM(Fact_Pedidos[Cantidad_Pedida]), 0)", f2, "#,##0")
    add("Unidades Facturadas Pedido", "COALESCE(SUM(Fact_Pedidos[Cantidad_Facturada]), 0)", f2, "#,##0")
    add("% Cumplimiento Pedido-Factura", "DIVIDE([Unidades Facturadas Pedido], [Unidades Pedidas], 0)", f2, "0.0%")
    add("% Cumplimiento Pedido-Factura SPLY", "COALESCE(CALCULATE([% Cumplimiento Pedido-Factura], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f2, "0.0%")
    add("Unidades Quiebre", "COALESCE(CALCULATE(SUMX(Fact_Pedidos, MAX(0, Fact_Pedidos[Cantidad_Pedida] - Fact_Pedidos[Cantidad_Facturada]))), 0)", f2, "#,##0")
    add("Unidades Upselling", "COALESCE(CALCULATE(SUMX(Fact_Pedidos, MAX(0, Fact_Pedidos[Cantidad_Facturada] - Fact_Pedidos[Cantidad_Pedida]))), 0)", f2, "#,##0")
    add("Fill Rate Estricto", "DIVIDE([Unidades Pedidas] - [Unidades Quiebre], [Unidades Pedidas], 0)", f2, "0.0%")

    # ==========================================================================
    # 03. CRM PREVENTA & AUDITORÍA GPS VENDEDORES
    # ==========================================================================
    f3 = "03. CRM Preventa y GPS"
    add("Total Visitas", "COALESCE(COUNTROWS(Fact_Visitas_Preventa), 0)", f3, "#,##0")
    add("Total Visitas SPLY", "COALESCE(CALCULATE([Total Visitas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f3, "#,##0")
    add("Visitas con Pedido", 'COALESCE(CALCULATE(COUNTROWS(Fact_Visitas_Preventa), Fact_Visitas_Preventa[Genero_Pedido] = "Sí"), 0)', f3, "#,##0")
    add("% Efectividad Visitas", "DIVIDE([Visitas con Pedido], [Total Visitas], 0)", f3, "0.0%")
    add("% Efectividad Visitas SPLY", "COALESCE(CALCULATE([% Efectividad Visitas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f3, "0.0%")
    add("Visitas Presenciales GPS", 'COALESCE(CALCULATE(COUNTROWS(Fact_Visitas_Preventa), Fact_Visitas_Preventa[Canal_Gestion] = "Visita Presencial Verificada"), 0)', f3, "#,##0")
    add("% Visitas Presenciales GPS", "DIVIDE([Visitas Presenciales GPS], [Total Visitas], 0)", f3, "0.0%")
    add("% Visitas Presenciales GPS SPLY", "COALESCE(CALCULATE([% Visitas Presenciales GPS], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f3, "0.0%")
    add("Visitas Remotas Alerta", 'COALESCE(CALCULATE(COUNTROWS(Fact_Visitas_Preventa), Fact_Visitas_Preventa[Canal_Gestion] = "Gestión Remota / Llamada"), 0)', f3, "#,##0")
    add("Distancia GPS Prom Visita (m)", "COALESCE(AVERAGE(Fact_Visitas_Preventa[Distancia_GPS_Metros]), 0)", f3, "#,##0.0")
    add("Ventas por Visita", "DIVIDE([Ventas Netas], [Total Visitas], 0)", f3, "#,##0")

    # ==========================================================================
    # 04. LOGÍSTICA, FLOTA & ENTREGAS GPS (CHOFERES)
    # ==========================================================================
    f4 = "04. Logística y Flota GPS"
    add("Total Despachos", "COALESCE(COUNTROWS(Fact_Entregas_Logistica), 0)", f4, "#,##0")
    add("Despachos Evaluados", 'COALESCE(CALCULATE(COUNTROWS(Fact_Entregas_Logistica), Fact_Entregas_Logistica[OTIF] IN {"Sí", "No"}), 0)', f4, "#,##0")
    add("Entregas OTIF", 'COALESCE(CALCULATE(COUNTROWS(Fact_Entregas_Logistica), Fact_Entregas_Logistica[OTIF] = "Sí"), 0)', f4, "#,##0")
    add("% OTIF Entregas", "DIVIDE([Entregas OTIF], [Despachos Evaluados], 0)", f4, "0.0%")
    add("% OTIF Entregas SPLY", "COALESCE(CALCULATE([% OTIF Entregas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f4, "0.0%")
    add("Entregas GPS Verificadas", 'COALESCE(CALCULATE(COUNTROWS(Fact_Entregas_Logistica), Fact_Entregas_Logistica[Verificacion_GPS_Entrega] = "Entrega Presencial Verificada"), 0)', f4, "#,##0")
    add("% Entregas GPS Verificadas", "DIVIDE([Entregas GPS Verificadas], [Total Despachos], 0)", f4, "0.0%")
    add("% Entregas GPS Verificadas SPLY", "COALESCE(CALCULATE([% Entregas GPS Verificadas], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f4, "0.0%")
    add("Desviacion GPS Entrega (m)", "COALESCE(AVERAGE(Fact_Entregas_Logistica[Desviacion_GPS_Metros]), 0)", f4, "#,##0.0")
    add("Costo Logistico Total", "COALESCE(SUM(Fact_Entregas_Logistica[Costo_Flete_Total_RD]), 0)", f4, "#,##0")
    add("Costo Logistico SPLY", "COALESCE(CALCULATE([Costo Logistico Total], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f4, "#,##0")
    add("% Costo Logistico s/Venta", "DIVIDE([Costo Logistico Total], [Ventas Netas], 0)", f4, "0.0%")
    add("Km Recorridos CEDIS", "COALESCE(SUM(Fact_Entregas_Logistica[Distancia_CEDIS_Km]), 0)", f4, "#,##0")
    add("Peso Despachado Ton", "DIVIDE(COALESCE(SUM(Fact_Entregas_Logistica[Peso_Despachado_Kg]), 0), 1000, 0)", f4, "#,##0.0")

    # ==========================================================================
    # 05. PRODUCCIÓN, ALMACÉN FEFO & CARTERA CxC
    # ==========================================================================
    f5 = "05. Producción, FEFO y CxC"
    add("Unidades Planificadas Prod", "COALESCE(SUM(Fact_Produccion[Cantidad_Planificada]), 0)", f5, "#,##0")
    add("Unidades Producidas", "COALESCE(SUM(Fact_Produccion[Cantidad_Producida]), 0)", f5, "#,##0")
    add("% Cumplimiento Produccion", "DIVIDE([Unidades Producidas], [Unidades Planificadas Prod], 0)", f5, "0.0%")
    add("% Cumplimiento Produccion SPLY", "COALESCE(CALCULATE([% Cumplimiento Produccion], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f5, "0.0%")
    add("Horas Parada Planta", "COALESCE(SUM(Fact_Produccion[Horas_Parada_Maquina]), 0)", f5, "#,##0.0")
    add("Stock Final Unidades", "COALESCE(SUM(Agg_Resumen_Inventario[Inventario_Final]), 0)", f5, "#,##0")
    add("Valor Inventario Costo", "COALESCE(SUM(Agg_Resumen_Inventario[Costo_Inventario_Final]), 0)", f5, "#,##0")
    add("Costo Merma Vencimiento", 'COALESCE(CALCULATE(SUM(Fact_Gestion_Almacen[Costo_Movimiento]), Fact_Gestion_Almacen[Tipo_Movimiento] = "Baja por Vencimiento"), 0)', f5, "#,##0")
    add("Costo Merma SPLY", "COALESCE(CALCULATE([Costo Merma Vencimiento], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f5, "#,##0")
    add("Unidades Merma", 'COALESCE(CALCULATE(SUM(Fact_Gestion_Almacen[Cantidad_Salida]), Fact_Gestion_Almacen[Tipo_Movimiento] = "Baja por Vencimiento"), 0)', f5, "#,##0")
    add("Unidades Entradas Almacen", "COALESCE(SUM(Fact_Gestion_Almacen[Cantidad_Entrada]), 0)", f5, "#,##0")
    add("% Tasa Merma", "DIVIDE([Unidades Merma], [Unidades Entradas Almacen], 0)", f5, "0.00%")
    add("% Tasa Merma SPLY", "COALESCE(CALCULATE([% Tasa Merma], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f5, "0.00%")
    add("SKUs Criticos o Agotados", 'COALESCE(CALCULATE(COUNTROWS(Agg_Resumen_Inventario), Agg_Resumen_Inventario[Status_Stock_Cierre] IN {"Agotado", "Stock Crítico / Reorden"}), 0)', f5, "#,##0")
    add("Cartera Pendiente CxC", "COALESCE(SUM(Fact_Gestion_Cobros[Saldo_Pendiente]), 0)", f5, "#,##0")
    add("Cartera Pendiente SPLY", "COALESCE(CALCULATE([Cartera Pendiente CxC], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f5, "#,##0")
    add("Cartera en Mora", "COALESCE(CALCULATE(SUM(Fact_Gestion_Cobros[Saldo_Pendiente]), Fact_Gestion_Cobros[Dias_Mora] > 0), 0)", f5, "#,##0")
    add("Monto Cobrado CxC", "COALESCE(SUM(Fact_Gestion_Cobros[Monto_Cobrado]), 0)", f5, "#,##0")
    add("% Morosidad Cartera", "DIVIDE([Cartera en Mora], [Cartera Pendiente CxC], 0)", f5, "0.0%")
    add("% Recuperacion Cartera", "DIVIDE([Monto Cobrado CxC], COALESCE(SUM(Fact_Gestion_Cobros[Total_Neto_Facturado]), 0), 0)", f5, "0.0%")
    add("Documentos CxC Periodo", "COALESCE(COUNTROWS(Fact_Gestion_Cobros), 0)", f5, "#,##0")

    # ==========================================================================
    # 06. FINANZAS, RRHH, MARKETING, EBITDA, ROI, ROE & OKR SCORE
    # ==========================================================================
    f6 = "06. Finanzas, RRHH, ROI y OKRs"
    add("Costo Nomina Empresa", "COALESCE(SUM(Fact_Nomina_RRHH[Costo_Total_Empresa_RD]), 0)", f6, "#,##0")
    add("Costo Nomina SPLY", "COALESCE(CALCULATE([Costo Nomina Empresa], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f6, "#,##0")
    add("Total Comisiones", "COALESCE(SUM(Fact_Nomina_RRHH[Comisiones_RD]), 0)", f6, "#,##0")
    add("Total Horas Extras", "COALESCE(SUM(Fact_Nomina_RRHH[Monto_Horas_Extras_RD]), 0)", f6, "#,##0")
    add("Total Incentivos", "COALESCE(SUM(Fact_Nomina_RRHH[Incentivos_Bonos_RD]), 0)", f6, "#,##0")
    add("Inversion Marketing", "COALESCE(SUM(Fact_Marketing_Inversion[Inversion_Real_RD]), 0)", f6, "#,##0")
    add("Inversion Marketing SPLY", "COALESCE(CALCULATE([Inversion Marketing], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f6, "#,##0")
    add("Ventas Atribuidas Marketing", 'COALESCE(CALCULATE([Ventas Netas], Fact_Ventas[Codigo_Campana] <> "SIN-CAMPANA"), 0)', f6, "#,##0")
    add("ROAS Marketing", "DIVIDE([Ventas Atribuidas Marketing], [Inversion Marketing], 0)", f6, "0.0x")
    add("EBITDA Operativo", "[Margen Bruto] - [Costo Nomina Empresa] - [Costo Logistico Total] - [Inversion Marketing] - [Costo Merma Vencimiento]", f6, "#,##0")
    add("EBITDA Operativo SPLY", "COALESCE(CALCULATE([EBITDA Operativo], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f6, "#,##0")
    add("% Margen EBITDA", "DIVIDE([EBITDA Operativo], [Ventas Netas], 0)", f6, "0.0%")
    add("% Margen EBITDA SPLY", "COALESCE(CALCULATE([% Margen EBITDA], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f6, "0.0%")
    # Capital Operativo = Inventario + Cartera Pendiente + Base Activos Flota (82 veh x RD$ 1.8M = RD$ 147.6M)
    add("ROI Operativo %", "DIVIDE([EBITDA Operativo], [Valor Inventario Costo] + [Cartera Pendiente CxC] + 147600000, 0)", f6, "0.0%")
    add("ROI Operativo SPLY", "COALESCE(CALCULATE([ROI Operativo %], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f6, "0.0%")
    # Patrimonio estimado empresa distribuidora RD = RD$ 245M
    add("ROE %", "DIVIDE([EBITDA Operativo], 245000000, 0)", f6, "0.0%")
    add("ROE SPLY", "COALESCE(CALCULATE([ROE %], SAMEPERIODLASTYEAR(Dim_Calendario[Fecha])), 0)", f6, "0.0%")
    add("OKR Score Global", """
VAR _okr1 = MIN(1.15, DIVIDE([% Cumplimiento Meta], 1.00, 0))
VAR _okr2 = MIN(1.15, DIVIDE([% OTIF Entregas], 0.85, 0))
VAR _okr3 = MIN(1.15, DIVIDE([% Visitas Presenciales GPS], 0.75, 0))
VAR _okr4 = MIN(1.15, DIVIDE(0.05, MAX(0.01, [% Tasa Merma]), 0))
RETURN (_okr1 * 0.35 + _okr2 * 0.25 + _okr3 * 0.20 + _okr4 * 0.20)
""", f6, "0.0%")

    # ==========================================================================
    # 07. SEGMENTACIÓN ABC, PARETO 80/20, CLUSTERING ML Y SEMÁFOROS
    # ==========================================================================
    f7 = "07. ABC, Pareto, ML y Semáforos"
    add("% Acumulado Pareto Producto", """
VAR _vActual = [Ventas Netas]
VAR _vTotal = CALCULATE([Ventas Netas], ALLSELECTED(Dim_Productos))
VAR _vAcum =
    SUMX(
        FILTER(ALLSELECTED(Dim_Productos), [Ventas Netas] >= _vActual),
        [Ventas Netas]
    )
RETURN DIVIDE(_vAcum, _vTotal, 0)
""", f7, "0.0%")

    add("Clase ABC Producto", """
VAR _p = [% Acumulado Pareto Producto]
RETURN
SWITCH(
    TRUE(),
    [Ventas Netas] = 0, "⚪ Sin Ventas",
    _p <= 0.80, "🟢 A - Crítico (80%)",
    _p <= 0.95, "🟡 B - Medio (15%)",
    "🔴 C - Cola Larga (5%)"
)
""", f7)

    add("% Acumulado Pareto Cliente", """
VAR _vActual = [Ventas Netas]
VAR _vTotal = CALCULATE([Ventas Netas], ALLSELECTED(Dim_Clientes))
VAR _vAcum =
    SUMX(
        FILTER(ALLSELECTED(Dim_Clientes), [Ventas Netas] >= _vActual),
        [Ventas Netas]
    )
RETURN DIVIDE(_vAcum, _vTotal, 0)
""", f7, "0.0%")

    add("Clase ABC Cliente", """
VAR _p = [% Acumulado Pareto Cliente]
RETURN
SWITCH(
    TRUE(),
    [Ventas Netas] = 0, "⚪ Inactivo",
    _p <= 0.80, "🟢 Clase A (Top 80%)",
    _p <= 0.95, "🟡 Clase B (15%)",
    "🔴 Clase C (5%)"
)
""", f7)

    add("Cluster ML Cliente", """
VAR _v = [Ventas Netas]
VAR _f = [Total Facturas]
VAR _m = [% Margen]
RETURN
SWITCH(
    TRUE(),
    _v = 0, "⚪ Sin Actividad",
    _v >= 1200000 && _f >= 4, "💎 Cluster 1: VIP Estratégico",
    _v >= 450000 || _f >= 3, "🚀 Cluster 2: Alto Crecimiento",
    _m >= 0.27 && _v >= 120000, "⚖️ Cluster 3: Rentable Estable",
    "⚠️ Cluster 4: Desarrollo / Riesgo"
)
""", f7)

    add("Clase ABC Vendedor", """
VAR _c = [% Cumplimiento Meta]
RETURN
SWITCH(
    TRUE(),
    [Ventas Netas] = 0, "⚪ Sin Datos",
    _c >= 1.03, "🟢 A - Top Performer",
    _c >= 0.94, "🟡 B - Consistente",
    "🔴 C - Plan Mejora"
)
""", f7)

    add("Semaforo Meta", """
SWITCH(
    TRUE(),
    [% Cumplimiento Meta] >= 1.00, "🟢 Meta Superada",
    [% Cumplimiento Meta] >= 0.90, "🟡 En Seguimiento",
    "🔴 Alerta Bajo Meta"
)
""", f7)

    add("Semaforo GPS", """
SWITCH(
    TRUE(),
    [% Visitas Presenciales GPS] >= 0.78, "🟢 GPS Confiable",
    [% Visitas Presenciales GPS] >= 0.65, "🟡 Revisión Ruta",
    "🔴 Alerta Remoto"
)
""", f7)

    add("Semaforo OTIF", """
SWITCH(
    TRUE(),
    [% OTIF Entregas] >= 0.85, "🟢 OTIF Óptimo",
    [% OTIF Entregas] >= 0.75, "🟡 Mejorable",
    "🔴 Crítico"
)
""", f7)

    add("Semaforo Stock", """
VAR _st = MINX(VALUES(Agg_Resumen_Inventario[Status_Stock_Cierre]), Agg_Resumen_Inventario[Status_Stock_Cierre])
RETURN
SWITCH(
    _st,
    "Stock Óptimo", "🟢 Stock Óptimo",
    "Stock Bajo", "🟡 Stock Bajo",
    "Stock Crítico / Reorden", "🟠 Crítico / Reorden",
    "Agotado", "🔴 Agotado",
    "⚪ " & COALESCE(_st, "N/D")
)
""", f7)

    add("Color Semaforo Meta", 'IF([% Cumplimiento Meta] >= 1.00, "#10B981", IF([% Cumplimiento Meta] >= 0.90, "#F59E0B", "#EF4444"))', f7)

    # --- MEDIDAS TOP 10 DINÁMICAS (EVITAN GRÁFICOS ENCIMADOS CON 32/50 BARRAS) ---
    add("Ventas Top 10 Provincias", """
VAR _rk = RANKX(ALLSELECTED(Dim_Geografia_RD[Provincia]), [Ventas Netas], , DESC, Dense)
RETURN IF(_rk <= 10 && [Ventas Netas] > 0, [Ventas Netas], BLANK())
""", f7, "#,##0")

    add("Ventas Top 10 Vendedores", """
VAR _rk = RANKX(ALLSELECTED(Dim_Vendedores[Vendedor]), [Ventas Netas], , DESC, Dense)
RETURN IF(_rk <= 10 && [Ventas Netas] > 0, [Ventas Netas], BLANK())
""", f7, "#,##0")

    add("Meta Top 10 Vendedores", """
VAR _rk = RANKX(ALLSELECTED(Dim_Vendedores[Vendedor]), [Ventas Netas], , DESC, Dense)
RETURN IF(_rk <= 10 && [Ventas Netas] > 0, [Meta Comercial], BLANK())
""", f7, "#,##0")

    add("OTIF Top 10 Choferes", """
VAR _rk = RANKX(ALLSELECTED(Dim_Choferes[Chofer]), [% OTIF Entregas], , DESC, Dense)
RETURN IF(_rk <= 10 && [Total Despachos] > 0, [% OTIF Entregas], BLANK())
""", f7, "0.0%")

    # ==========================================================================
    # 08. VISUALES HTML CONTENT: 4 KPI BOARDS 1x6 + 4 INSIGHTS + 2 ML/SVG + 4 TOOLTIPS + AUTOR
    # ==========================================================================
    f8 = "08. Visuales HTML y SVG"

    # --- KPI BOARD 1: COMERCIAL & VENTAS (1x6 con YoY SPLY y flechitas) ---
    add("HTML_KPI_Comercial_1x6", """
VAR _v = [Ventas Netas]
VAR _vpy = [Ventas Netas SPLY]
VAR _vd = DIVIDE(_v - _vpy, _vpy, 0)
VAR _vi = IF(_vd < 0, "▼", "▲")
VAR _vc = IF(_vd < 0, "#EF4444", "#10B981")
VAR _vb = IF(_vd < 0, "#FEE2E2", "#DCFCE7")

VAR _c = [Costo Ventas]
VAR _cpy = [Costo Ventas SPLY]
VAR _cd = DIVIDE(_c - _cpy, _cpy, 0)
VAR _ci = IF(_cd < 0, "▼", "▲")
VAR _cc = IF(_cd > 0.05, "#EF4444", IF(_cd > 0, "#F59E0B", "#10B981"))
VAR _cb = IF(_cd > 0.05, "#FEE2E2", IF(_cd > 0, "#FEF3C7", "#DCFCE7"))

VAR _m = [Margen Bruto]
VAR _mpy = [Margen Bruto SPLY]
VAR _md = DIVIDE(_m - _mpy, _mpy, 0)
VAR _mi = IF(_md < 0, "▼", "▲")
VAR _mc = IF(_md < 0, "#EF4444", "#10B981")
VAR _mb = IF(_md < 0, "#FEE2E2", "#DCFCE7")

VAR _pm = [% Margen]
VAR _pmpy = [% Margen SPLY]
VAR _pmd = (_pm - _pmpy) * 100
VAR _pmi = IF(_pmd < 0, "▼", "▲")
VAR _pmc = IF(_pm >= 0.26, "#10B981", IF(_pm >= 0.22, "#F59E0B", "#EF4444"))
VAR _pmb = IF(_pm >= 0.26, "#DCFCE7", IF(_pm >= 0.22, "#FEF3C7", "#FEE2E2"))

VAR _mt = [Meta Comercial]
VAR _cp = [% Cumplimiento Meta]
VAR _cppy = [% Cumplimiento Meta SPLY]
VAR _cpd = (_cp - _cppy) * 100
VAR _cpi = IF(_cpd < 0, "▼", "▲")
VAR _cpc = IF(_cp >= 1.00, "#10B981", IF(_cp >= 0.90, "#F59E0B", "#EF4444"))
VAR _cpb = IF(_cp >= 1.00, "#DCFCE7", IF(_cp >= 0.90, "#FEF3C7", "#FEE2E2"))

VAR _u = [Unidades Vendidas]
VAR _upy = [Unidades Vendidas SPLY]
VAR _ud = DIVIDE(_u - _upy, _upy, 0)
VAR _pf = [% Cumplimiento Pedido-Factura]
VAR _pfc = IF(_pf >= 0.95, "#10B981", IF(_pf >= 0.88, "#F59E0B", "#EF4444"))
VAR _pfb = IF(_pf >= 0.95, "#DCFCE7", IF(_pf >= 0.88, "#FEF3C7", "#FEE2E2"))

RETURN
"<div style='font-family:Segoe UI,system-ui,sans-serif;width:100%;box-sizing:border-box;padding:2px 4px;'>" &
"<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:14px;width:100%;'>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _vc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Ventas Netas</span><span style='font-size:15px;'>💰</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>RD$ " & FORMAT(DIVIDE(_v, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_vpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _vb & ";color:" & _vc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _vi & " " & FORMAT(_vd, "+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _cc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Costo Ventas</span><span style='font-size:15px;'>📦</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>RD$ " & FORMAT(DIVIDE(_c, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_cpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _cb & ";color:" & _cc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _ci & " " & FORMAT(_cd, "+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _mc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Margen Bruto</span><span style='font-size:15px;'>📈</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>RD$ " & FORMAT(DIVIDE(_m, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_mpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _mb & ";color:" & _mc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _mi & " " & FORMAT(_md, "+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _pmc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>% Margen Neto</span><span style='font-size:15px;'>📊</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>" & FORMAT(_pm, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_pmpy, "0.0%") & "</b></span><span style='background:" & _pmb & ";color:" & _pmc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _pmi & " " & FORMAT(_pmd, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _cpc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Meta &amp; Logro</span><span style='font-size:15px;'>🎯</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>" & FORMAT(_cp, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>Meta: <b>RD$ " & FORMAT(DIVIDE(_mt, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _cpb & ";color:" & _cpc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & _cpi & " " & FORMAT(_cpd, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _pfc & ";border-radius:10px;padding:12px 14px;box-shadow:0 2px 4px rgba(15,23,42,0.06);'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:0.3px;'>Unidades / Ped→Fac</span><span style='font-size:15px;'>🚀</span></div>" &
    "<div style='font-size:20px;font-weight:800;color:#0F172A;margin:6px 0;'>" & FORMAT(DIVIDE(_u, 1000000, 0), "#,##0.00") & "M uds</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:6px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:10px;color:#64748B;'>YoY: <b>" & FORMAT(_ud, "+0.0%;-0.0%;0.0%") & "</b></span><span style='background:" & _pfb & ";color:" & _pfc & ";font-size:10px;font-weight:800;padding:2px 7px;border-radius:5px;'>Ped→Fac " & FORMAT(_pf, "0.0%") & "</span></div>" &
  "</div>" &
"</div></div>"
""", f8)

    # --- KPI BOARD 2: CRM PREVENTA & LOGÍSTICA GPS (1x6) ---
    add("HTML_KPI_CRM_Logistica_1x6", """
VAR _vis = [Total Visitas]
VAR _vispy = [Total Visitas SPLY]
VAR _visd = DIVIDE(_vis - _vispy, _vispy, 0)
VAR _ef = [% Efectividad Visitas]
VAR _efpy = [% Efectividad Visitas SPLY]
VAR _efc = IF(_ef >= 0.35, "#10B981", IF(_ef >= 0.28, "#F59E0B", "#EF4444"))
VAR _efb = IF(_ef >= 0.35, "#DCFCE7", IF(_ef >= 0.28, "#FEF3C7", "#FEE2E2"))
VAR _gps = [% Visitas Presenciales GPS]
VAR _gpspy = [% Visitas Presenciales GPS SPLY]
VAR _gpsc = IF(_gps >= 0.75, "#10B981", IF(_gps >= 0.65, "#F59E0B", "#EF4444"))
VAR _gpsb = IF(_gps >= 0.75, "#DCFCE7", IF(_gps >= 0.65, "#FEF3C7", "#FEE2E2"))
VAR _otif = [% OTIF Entregas]
VAR _otifpy = [% OTIF Entregas SPLY]
VAR _otifc = IF(_otif >= 0.85, "#10B981", IF(_otif >= 0.78, "#F59E0B", "#EF4444"))
VAR _otifb = IF(_otif >= 0.85, "#DCFCE7", IF(_otif >= 0.78, "#FEF3C7", "#FEE2E2"))
VAR _egps = [% Entregas GPS Verificadas]
VAR _egpsc = IF(_egps >= 0.84, "#10B981", IF(_egps >= 0.75, "#F59E0B", "#EF4444"))
VAR _egpsb = IF(_egps >= 0.84, "#DCFCE7", IF(_egps >= 0.75, "#FEF3C7", "#FEE2E2"))
VAR _cl = [Costo Logistico Total]
VAR _clpct = [% Costo Logistico s/Venta]
VAR _clc = IF(_clpct <= 0.04, "#10B981", IF(_clpct <= 0.06, "#F59E0B", "#EF4444"))
VAR _clb = IF(_clpct <= 0.04, "#DCFCE7", IF(_clpct <= 0.06, "#FEF3C7", "#FEE2E2"))

RETURN
"<div style='font-family:Segoe UI,system-ui,sans-serif;width:100%;box-sizing:border-box;padding:2px;'>" &
"<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:10px;width:100%;'>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid #2563EB;border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Visitas Rutero</span><span>📍</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_vis, "#,##0") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_vispy, "#,##0") & "</b></span><span style='background:#DBEAFE;color:#1E40AF;font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & IF(_visd < 0, "▼ ", "▲ ") & FORMAT(_visd, "+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _efc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Efectividad Pedido</span><span>🤝</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_ef, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_efpy, "0.0%") & "</b></span><span style='background:" & _efb & ";color:" & _efc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT([Visitas con Pedido], "#,##0") & " ped</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _gpsc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Presencial GPS Ven</span><span>🛰️</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_gps, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Remotas: <b>" & FORMAT([Visitas Remotas Alerta], "#,##0") & "</b></span><span style='background:" & _gpsb & ";color:" & _gpsc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>SPLY " & FORMAT(_gpspy, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _otifc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>OTIF Choferes</span><span>🚛</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_otif, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_otifpy, "0.0%") & "</b></span><span style='background:" & _otifb & ";color:" & _otifc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT([Total Despachos], "#,##0") & " env</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _egpsc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Entrega GPS OK</span><span>✅</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_egps, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Desv Prom: <b>" & FORMAT([Desviacion GPS Entrega (m)], "#,##0") & "m</b></span><span style='background:" & _egpsb & ";color:" & _egpsc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT([Km Recorridos CEDIS], "#,##0") & " km</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _clc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Costo Logístico</span><span>⛽</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>RD$ " & FORMAT(DIVIDE(_cl, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Carga: <b>" & FORMAT([Peso Despachado Ton], "#,##0") & "T</b></span><span style='background:" & _clb & ";color:" & _clc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT(_clpct, "0.0%") & " s/Vta</span></div>" &
  "</div>" &
"</div></div>"
""", f8)

    # --- KPI BOARD 3: SUPPLY CHAIN, PRODUCCIÓN, FEFO & CARTERA CxC (1x6) ---
    add("HTML_KPI_Supply_CxC_1x6", """
VAR _pr = [% Cumplimiento Produccion]
VAR _prpy = [% Cumplimiento Produccion SPLY]
VAR _prc = IF(_pr >= 0.96, "#10B981", IF(_pr >= 0.90, "#F59E0B", "#EF4444"))
VAR _prb = IF(_pr >= 0.96, "#DCFCE7", IF(_pr >= 0.90, "#FEF3C7", "#FEE2E2"))
VAR _inv = [Valor Inventario Costo]
VAR _mer = [% Tasa Merma]
VAR _merpy = [% Tasa Merma SPLY]
VAR _merc = IF(_mer <= 0.035, "#10B981", IF(_mer <= 0.055, "#F59E0B", "#EF4444"))
VAR _merb = IF(_mer <= 0.035, "#DCFCE7", IF(_mer <= 0.055, "#FEF3C7", "#FEE2E2"))
VAR _sku = [SKUs Criticos o Agotados]
VAR _skuc = IF(_sku <= 5, "#10B981", IF(_sku <= 12, "#F59E0B", "#EF4444"))
VAR _skub = IF(_sku <= 5, "#DCFCE7", IF(_sku <= 12, "#FEF3C7", "#FEE2E2"))
VAR _cxc = [Cartera Pendiente CxC]
VAR _mor = [% Morosidad Cartera]
VAR _morc = IF(_mor <= 0.25, "#10B981", IF(_mor <= 0.45, "#F59E0B", "#EF4444"))
VAR _morb = IF(_mor <= 0.25, "#DCFCE7", IF(_mor <= 0.45, "#FEF3C7", "#FEE2E2"))
VAR _rec = [% Recuperacion Cartera]
VAR _recc = IF(_rec >= 0.95, "#10B981", IF(_rec >= 0.90, "#F59E0B", "#EF4444"))
VAR _recb = IF(_rec >= 0.95, "#DCFCE7", IF(_rec >= 0.90, "#FEF3C7", "#FEE2E2"))

RETURN
"<div style='font-family:Segoe UI,system-ui,sans-serif;width:100%;box-sizing:border-box;padding:2px;'>" &
"<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:10px;width:100%;'>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _prc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Cumpl. Producción</span><span>🏭</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_pr, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Paradas: <b>" & FORMAT([Horas Parada Planta], "#,##0") & "h</b></span><span style='background:" & _prb & ";color:" & _prc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>SPLY " & FORMAT(_prpy, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid #2563EB;border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Inventario Costo</span><span>📦</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>RD$ " & FORMAT(DIVIDE(_inv, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Stock Cierre:</span><span style='background:#DBEAFE;color:#1E40AF;font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT([Stock Final Unidades], "#,##0") & " uds</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _merc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Tasa Merma FEFO</span><span>⏳</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_mer, "0.00%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Costo: <b>RD$ " & FORMAT(DIVIDE([Costo Merma Vencimiento], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _merb & ";color:" & _merc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>SPLY " & FORMAT(_merpy, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _skuc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>SKUs Alerta Stock</span><span>🚨</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_sku, "#,##0") & " / 50</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Críticos + Agot.</span><span style='background:" & _skub & ";color:" & _skuc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>Reorden Urg.</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _morc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Cartera CxC & Mora</span><span>💳</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>RD$ " & FORMAT(DIVIDE(_cxc, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Mora: <b>RD$ " & FORMAT(DIVIDE([Cartera en Mora], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _morb & ";color:" & _morc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT(_mor, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _recc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Recuperación CxC</span><span>🏦</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_rec, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Cobrado:</span><span style='background:" & _recb & ";color:" & _recc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>RD$ " & FORMAT(DIVIDE([Monto Cobrado CxC], 1000000, 0), "#,##0.0") & "M</span></div>" &
  "</div>" &
"</div></div>"
""", f8)

    # --- KPI BOARD 4: FINANZAS, RRHH, ROI, ROE, ROAS & OKR SCORE (1x6) ---
    add("HTML_KPI_Finanzas_ML_1x6", """
VAR _eb = [EBITDA Operativo]
VAR _ebpy = [EBITDA Operativo SPLY]
VAR _ebm = [% Margen EBITDA]
VAR _ebc = IF(_eb > 0, "#10B981", "#EF4444")
VAR _ebb = IF(_eb > 0, "#DCFCE7", "#FEE2E2")
VAR _nom = [Costo Nomina Empresa]
VAR _nompct = DIVIDE(_nom, [Ventas Netas], 0)
VAR _nomc = IF(_nompct <= 0.16, "#10B981", IF(_nompct <= 0.22, "#F59E0B", "#EF4444"))
VAR _nomb = IF(_nompct <= 0.16, "#DCFCE7", IF(_nompct <= 0.22, "#FEF3C7", "#FEE2E2"))
VAR _roi = [ROI Operativo %]
VAR _roipy = [ROI Operativo SPLY]
VAR _roic = IF(_roi >= 0.15, "#10B981", IF(_roi >= 0.05, "#F59E0B", "#EF4444"))
VAR _roib = IF(_roi >= 0.15, "#DCFCE7", IF(_roi >= 0.05, "#FEF3C7", "#FEE2E2"))
VAR _roe = [ROE %]
VAR _roepy = [ROE SPLY]
VAR _roec = IF(_roe >= 0.15, "#10B981", IF(_roe >= 0.05, "#F59E0B", "#EF4444"))
VAR _roeb = IF(_roe >= 0.15, "#DCFCE7", IF(_roe >= 0.05, "#FEF3C7", "#FEE2E2"))
VAR _roas = [ROAS Marketing]
VAR _okr = [OKR Score Global]
VAR _okrc = IF(_okr >= 0.95, "#10B981", IF(_okr >= 0.85, "#F59E0B", "#EF4444"))
VAR _okrb = IF(_okr >= 0.95, "#DCFCE7", IF(_okr >= 0.85, "#FEF3C7", "#FEE2E2"))

RETURN
"<div style='font-family:Segoe UI,system-ui,sans-serif;width:100%;box-sizing:border-box;padding:2px;'>" &
"<div style='display:grid;grid-template-columns:repeat(6,1fr);gap:10px;width:100%;'>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _ebc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>EBITDA Operativo</span><span>💎</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>RD$ " & FORMAT(DIVIDE(_eb, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_ebpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _ebb & ";color:" & _ebc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT(_ebm, "0.0%") & " Vta</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _nomc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>Nómina + TSS RD</span><span>👥</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>RD$ " & FORMAT(DIVIDE(_nom, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Com+HE: <b>RD$ " & FORMAT(DIVIDE([Total Comisiones]+[Total Horas Extras], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _nomb & ";color:" & _nomc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & FORMAT(_nompct, "0.0%") & " s/Vta</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _roic & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>ROI Operativo</span><span>📈</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_roi, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_roipy, "0.0%") & "</b></span><span style='background:" & _roib & ";color:" & _roic & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & IF(_roi >= _roipy, "▲ ", "▼ ") & FORMAT((_roi - _roipy)*100, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _roec & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>ROE Patrimonio</span><span>🏛️</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_roe, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>SPLY: <b>" & FORMAT(_roepy, "0.0%") & "</b></span><span style='background:" & _roeb & ";color:" & _roec & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & IF(_roe >= _roepy, "▲ ", "▼ ") & FORMAT((_roe - _roepy)*100, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid #2563EB;border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>ROAS Marketing</span><span>📣</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_roas, "0.0") & "x</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Inv: <b>RD$ " & FORMAT(DIVIDE([Inversion Marketing], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:#DBEAFE;color:#1E40AF;font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>RD$ " & FORMAT(DIVIDE([Ventas Atribuidas Marketing], 1000000, 0), "#,##0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1px solid #E2E8F0;border-left:5px solid " & _okrc & ";border-radius:10px;padding:10px 12px;'>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;font-weight:700;color:#475569;text-transform:uppercase;'>OKR Score Global</span><span>🏆</span></div>" &
    "<div style='font-size:19px;font-weight:800;color:#0F172A;margin:4px 0;'>" & FORMAT(_okr, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #F1F5F9;margin:5px 0;'></div>" &
    "<div style='display:flex;justify-content:space-between;'><span style='font-size:10px;color:#64748B;'>Meta OKR: 95%</span><span style='background:" & _okrb & ";color:" & _okrc & ";font-size:10px;font-weight:800;padding:2px 6px;border-radius:5px;'>" & IF(_okr >= 0.95, "🟢 Óptimo", IF(_okr >= 0.85, "🟡 Alerta", "🔴 Crítico")) & "</span></div>" &
  "</div>" &
"</div></div>"
""", f8)

    # --- 4 BANNERS DE INSIGHT & STORYTELLING DINÁMICO ---
    add("HTML_Insight_Comercial", """
VAR _topProv = COALESCE(MAXX(TOPN(1, VALUES(Dim_Geografia_RD[Provincia]), [Ventas Netas], DESC), Dim_Geografia_RD[Provincia]), "N/D")
VAR _topCat = COALESCE(MAXX(TOPN(1, VALUES(Dim_Productos[Categoria]), [Ventas Netas], DESC), Dim_Productos[Categoria]), "N/D")
VAR _cp = [% Cumplimiento Meta]
VAR _pf = [% Cumplimiento Pedido-Factura]
VAR _st = IF(_cp >= 1.0, "🟢 Desempeño Comercial Sólido", IF(_cp >= 0.90, "🟡 Ritmo Moderado vs Meta", "🔴 Brecha Crítica vs Meta"))
RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-left:6px solid #1E3A8A;border-radius:8px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;font-size:12px;color:#0F172A;'>" &
  "<div><b>💡 INSIGHT EJECUTIVO:</b> " & _st & " · Cumplimiento vs Meta en <b>" & FORMAT(_cp, "0.0%") & "</b> con Margen Bruto de <b>" & FORMAT([% Margen], "0.0%") & "</b>. " &
  "Territorio líder: <b>📍 " & _topProv & "</b> · Categoría motor: <b>🏷️ " & _topCat & "</b> · Cumplimiento Pedidos→Facturación: <b>" & FORMAT(_pf, "0.0%") & "</b> (Upselling: +" & FORMAT([Unidades Upselling], "#,##0") & " uds | Quiebre: -" & FORMAT([Unidades Quiebre], "#,##0") & " uds).</div>" &
  "<div style='font-size:11px;font-weight:700;color:#1E3A8A;white-space:nowrap;margin-left:10px;'>🇩🇴 DGII e-CF Activo</div>" &
"</div>"
""", f8)

    add("HTML_Insight_CRM_Logistica", """
VAR _topVen = COALESCE(MAXX(TOPN(1, VALUES(Dim_Vendedores[Vendedor]), [Ventas Netas], DESC), Dim_Vendedores[Vendedor]), "N/D")
VAR _gps = [% Visitas Presenciales GPS]
VAR _otif = [% OTIF Entregas]
RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-left:6px solid #059669;border-radius:8px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;font-size:12px;color:#0F172A;'>" &
  "<div><b>🛰️ AUDITORÍA CRM & LOGÍSTICA GPS:</b> Tasa de visitas presenciales verificadas (&le;150m): <b>" & FORMAT(_gps, "0.0%") & "</b> (" & FORMAT([Visitas Remotas Alerta], "#,##0") & " gestiones remotas/llamadas). " &
  "Líder de preventa: <b>🏆 " & _topVen & "</b> · Entregas <b>OTIF Flota CEDIS: " & FORMAT(_otif, "0.0%") & "</b> con verificación GPS chofer en <b>" & FORMAT([% Entregas GPS Verificadas], "0.0%") & "</b>.</div>" &
  "<div style='font-size:11px;font-weight:700;color:#065F46;white-space:nowrap;margin-left:10px;'>🚛 82 Vehículos Activos</div>" &
"</div>"
""", f8)

    add("HTML_Insight_Supply_CxC", """
VAR _mer = [% Tasa Merma]
VAR _mor = [% Morosidad Cartera]
VAR _sku = [SKUs Criticos o Agotados]
RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-left:6px solid #D97706;border-radius:8px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;font-size:12px;color:#0F172A;'>" &
  "<div><b>🏭 DIAGNÓSTICO SUPPLY CHAIN & CARTERA:</b> Cumplimiento de Planta en <b>" & FORMAT([% Cumplimiento Produccion], "0.0%") & "</b> (" & FORMAT([Horas Parada Planta], "#,##0") & " hrs de parada). " &
  "Merma FEFO controlada en <b>" & FORMAT(_mer, "0.00%") & "</b> · Atención inmediata en <b>🚨 " & FORMAT(_sku, "#,##0") & " SKUs críticos/agotados</b> · Cartera vencida en mora: <b>RD$ " & FORMAT(DIVIDE([Cartera en Mora], 1000000, 0), "#,##0.0") & "M (" & FORMAT(_mor, "0.0%") & ")</b>.</div>" &
  "<div style='font-size:11px;font-weight:700;color:#B45309;white-space:nowrap;margin-left:10px;'>⚡ FEFO + Aging CxC</div>" &
"</div>"
""", f8)

    add("HTML_Insight_Finanzas_ML", """
VAR _eb = [EBITDA Operativo]
VAR _okr = [OKR Score Global]
RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-left:6px solid #7C3AED;border-radius:8px;padding:8px 14px;display:flex;align-items:center;justify-content:space-between;font-size:12px;color:#0F172A;'>" &
  "<div><b>🧠 INTELIGENCIA FINANCIERA, ML & OKRs:</b> EBITDA Operativo de <b>RD$ " & FORMAT(DIVIDE(_eb, 1000000, 0), "#,##0.0") & "M (" & FORMAT([% Margen EBITDA], "0.0%") & ")</b> con ROI Operativo de <b>" & FORMAT([ROI Operativo %], "0.0%") & "</b> y ROE de <b>" & FORMAT([ROE %], "0.0%") & "</b>. " &
  "OKR Score Corporativo: <b>" & FORMAT(_okr, "0.0%") & "</b> · Nómina + TSS representa <b>" & FORMAT(DIVIDE([Costo Nomina Empresa], [Ventas Netas], 0), "0.0%") & "</b> de ventas netas.</div>" &
  "<div style='font-size:11px;font-weight:700;color:#6D28D9;white-space:nowrap;margin-left:10px;'>🤖 Clustering K-Means & Pareto</div>" &
"</div>"
""", f8)

    # --- GRÁFICO HTML/SVG 1: MACHINE LEARNING CLUSTERING + PARETO 80/20 + ABC MULTI-DIMENSIÓN ---
    add("HTML_ML_Cluster_Pareto_SVG", """
VAR _totV = [Ventas Netas]
-- Conteo dinámico de Clientes por Cluster ML (RFM/K-Means)
VAR _c1 = COUNTROWS(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] >= 1200000 && [Total Facturas] >= 4))
VAR _c2 = COUNTROWS(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), NOT([Ventas Netas] >= 1200000 && [Total Facturas] >= 4) && ([Ventas Netas] >= 450000 || [Total Facturas] >= 3)))
VAR _c3 = COUNTROWS(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] > 0 && NOT([Ventas Netas] >= 450000 || [Total Facturas] >= 3) && [% Margen] >= 0.27 && [Ventas Netas] >= 120000))
VAR _c4 = COUNTROWS(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] > 0 && NOT([Ventas Netas] >= 450000 || [Total Facturas] >= 3) && NOT([% Margen] >= 0.27 && [Ventas Netas] >= 120000)))
VAR _cTot = MAX(1, _c1 + _c2 + _c3 + _c4)

VAR _v1 = SUMX(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] >= 1200000 && [Total Facturas] >= 4), [Ventas Netas])
VAR _v2 = SUMX(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), NOT([Ventas Netas] >= 1200000 && [Total Facturas] >= 4) && ([Ventas Netas] >= 450000 || [Total Facturas] >= 3)), [Ventas Netas])
VAR _v3 = SUMX(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] > 0 && NOT([Ventas Netas] >= 450000 || [Total Facturas] >= 3) && [% Margen] >= 0.27 && [Ventas Netas] >= 120000), [Ventas Netas])
VAR _v4 = MAX(0, _totV - _v1 - _v2 - _v3)

VAR _p1 = ROUND(DIVIDE(_v1, _totV, 0) * 100, 1)
VAR _p2 = ROUND(DIVIDE(_v2, _totV, 0) * 100, 1)
VAR _p3 = ROUND(DIVIDE(_v3, _totV, 0) * 100, 1)
VAR _p4 = ROUND(DIVIDE(_v4, _totV, 0) * 100, 1)

-- ABC Productos & Vendedores
VAR _pA = COUNTROWS(FILTER(VALUES(Dim_Productos[Codigo_Producto]), [% Acumulado Pareto Producto] <= 0.80 && [Ventas Netas] > 0))
VAR _pB = COUNTROWS(FILTER(VALUES(Dim_Productos[Codigo_Producto]), [% Acumulado Pareto Producto] > 0.80 && [% Acumulado Pareto Producto] <= 0.95))
VAR _pC = COUNTROWS(FILTER(VALUES(Dim_Productos[Codigo_Producto]), [% Acumulado Pareto Producto] > 0.95 && [Ventas Netas] > 0))

VAR _vA = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] >= 1.03))
VAR _vB = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] >= 0.94 && [% Cumplimiento Meta] < 1.03))
VAR _vC = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] > 0 && [% Cumplimiento Meta] < 0.94))

RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #E2E8F0;border-radius:10px;padding:12px 14px;height:100%;box-sizing:border-box;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #F1F5F9;padding-bottom:6px;margin-bottom:8px;'>" &
    "<span style='font-size:13px;font-weight:800;color:#0F172A;'>🤖 CLUSTERING ML (K-MEANS / RFM) &amp; PARETO ABC 80/20</span>" &
    "<span style='font-size:10px;font-weight:700;background:#EEF2FF;color:#4338CA;padding:2px 8px;border-radius:12px;'>" & FORMAT(_cTot, "#,##0") & " Clientes Activos</span>" &
  "</div>" &
  "<div style='font-size:11px;font-weight:700;color:#475569;margin-bottom:6px;'>SEGMENTACIÓN DE CLUSTERS POR VALOR E INGRESOS (% PARETO):</div>" &

  -- Cluster 1
  "<div style='margin-bottom:7px;'>" &
    "<div style='display:flex;justify-content:space-between;font-size:11px;'><span><b>💎 C1: VIP Estratégico</b> (" & FORMAT(_c1, "#,##0") & " cli)</span><span><b>RD$ " & FORMAT(DIVIDE(_v1,1000000,0), "#,##0.0") & "M (" & FORMAT(_p1, "0.0") & "%)</b></span></div>" &
    "<div style='background:#F1F5F9;height:10px;border-radius:6px;overflow:hidden;margin-top:2px;'><div style='background:#1E3A8A;width:" & FORMAT(MIN(100,_p1),"0") & "%;height:100%;'></div></div>" &
  "</div>" &
  -- Cluster 2
  "<div style='margin-bottom:7px;'>" &
    "<div style='display:flex;justify-content:space-between;font-size:11px;'><span><b>🚀 C2: Alto Crecimiento</b> (" & FORMAT(_c2, "#,##0") & " cli)</span><span><b>RD$ " & FORMAT(DIVIDE(_v2,1000000,0), "#,##0.0") & "M (" & FORMAT(_p2, "0.0") & "%)</b></span></div>" &
    "<div style='background:#F1F5F9;height:10px;border-radius:6px;overflow:hidden;margin-top:2px;'><div style='background:#10B981;width:" & FORMAT(MIN(100,_p2),"0") & "%;height:100%;'></div></div>" &
  "</div>" &
  -- Cluster 3
  "<div style='margin-bottom:7px;'>" &
    "<div style='display:flex;justify-content:space-between;font-size:11px;'><span><b>⚖️ C3: Rentable Estable</b> (" & FORMAT(_c3, "#,##0") & " cli)</span><span><b>RD$ " & FORMAT(DIVIDE(_v3,1000000,0), "#,##0.0") & "M (" & FORMAT(_p3, "0.0") & "%)</b></span></div>" &
    "<div style='background:#F1F5F9;height:10px;border-radius:6px;overflow:hidden;margin-top:2px;'><div style='background:#F59E0B;width:" & FORMAT(MIN(100,_p3),"0") & "%;height:100%;'></div></div>" &
  "</div>" &
  -- Cluster 4
  "<div style='margin-bottom:10px;'>" &
    "<div style='display:flex;justify-content:space-between;font-size:11px;'><span><b>⚠️ C4: Desarrollo / Riesgo</b> (" & FORMAT(_c4, "#,##0") & " cli)</span><span><b>RD$ " & FORMAT(DIVIDE(_v4,1000000,0), "#,##0.0") & "M (" & FORMAT(_p4, "0.0") & "%)</b></span></div>" &
    "<div style='background:#F1F5F9;height:10px;border-radius:6px;overflow:hidden;margin-top:2px;'><div style='background:#EF4444;width:" & FORMAT(MIN(100,_p4),"0") & "%;height:100%;'></div></div>" &
  "</div>" &

  -- Matriz Resumen ABC Productos & Vendedores
  "<div style='display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:8px;border-top:1px solid #E2E8F0;padding-top:8px;'>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'>" &
      "<div style='font-size:10px;font-weight:800;color:#334155;margin-bottom:4px;'>📦 PARETO ABC PRODUCTOS</div>" &
      "<div style='font-size:11px;display:flex;justify-content:space-between;'><span>🟢 Clase A (80%):</span><b>" & _pA & " SKUs</b></div>" &
      "<div style='font-size:11px;display:flex;justify-content:space-between;'><span>🟡 Clase B (15%):</span><b>" & _pB & " SKUs</b></div>" &
      "<div style='font-size:11px;display:flex;justify-content:space-between;'><span>🔴 Clase C (5%):</span><b>" & _pC & " SKUs</b></div>" &
    "</div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'>" &
      "<div style='font-size:10px;font-weight:800;color:#334155;margin-bottom:4px;'>👥 MATRIZ ABC VENDEDORES</div>" &
      "<div style='font-size:11px;display:flex;justify-content:space-between;'><span>🟢 Top (&ge;103%):</span><b>" & _vA & " ven</b></div>" &
      "<div style='font-size:11px;display:flex;justify-content:space-between;'><span>🟡 Medio (94-103%):</span><b>" & _vB & " ven</b></div>" &
      "<div style='font-size:11px;display:flex;justify-content:space-between;'><span>🔴 Mejora (&lt;94%):</span><b>" & _vC & " ven</b></div>" &
    "</div>" &
  "</div>" &
"</div>"
""", f8)

    # --- GRÁFICO HTML/SVG 2: CASCADA P&L + TERMÓMETROS OKR / ROI / ROE ---
    add("HTML_OKR_PnL_Waterfall_SVG", """
VAR _vn = [Ventas Netas]
VAR _mb = [Margen Bruto]
VAR _nom = [Costo Nomina Empresa]
VAR _log = [Costo Logistico Total]
VAR _mkt = [Inversion Marketing]
VAR _mer = [Costo Merma Vencimiento]
VAR _eb = [EBITDA Operativo]

VAR _wMB = ROUND(MIN(100, DIVIDE(_mb, _vn, 0) * 100), 0)
VAR _wNom = ROUND(MIN(100, DIVIDE(_nom, _mb, 0) * 100), 0)
VAR _wLog = ROUND(MIN(100, DIVIDE(_log, _mb, 0) * 100), 0)
VAR _wMer = ROUND(MIN(100, DIVIDE(_mer + _mkt, _mb, 0) * 100), 0)
VAR _wEB = ROUND(MIN(100, MAX(5, DIVIDE(_eb, _mb, 0) * 100)), 0)

VAR _o1 = ROUND(MIN(100, [% Cumplimiento Meta] * 100), 0)
VAR _o2 = ROUND(MIN(100, [% OTIF Entregas] * 100), 0)
VAR _o3 = ROUND(MIN(100, [% Visitas Presenciales GPS] * 100), 0)
VAR _o4 = ROUND(MIN(100, [% Recuperacion Cartera] * 100), 0)

RETURN
"<div style='font-family:Segoe UI,sans-serif;background:#FFFFFF;border:1px solid #E2E8F0;border-radius:10px;padding:12px 14px;height:100%;box-sizing:border-box;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #F1F5F9;padding-bottom:6px;margin-bottom:8px;'>" &
    "<span style='font-size:13px;font-weight:800;color:#0F172A;'>🏛️ CASCADA P&amp;L EJECUTIVA &amp; TABLERO OKRs ESTRATÉGICOS</span>" &
    "<span style='font-size:10px;font-weight:700;background:#DCFCE7;color:#065F46;padding:2px 8px;border-radius:12px;'>EBITDA: RD$ " & FORMAT(DIVIDE(_eb,1000000,0),"#,##0.0") & "M</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1.1fr 0.9fr;gap:14px;'>" &
    "<div>" &
      "<div style='font-size:10px;font-weight:800;color:#475569;margin-bottom:5px;'>ESTRUCTURA P&amp;L (DE MARGEN BRUTO A EBITDA)</div>" &
      "<div style='margin-bottom:5px;'><div style='display:flex;justify-content:space-between;font-size:11px;'><span>💰 Margen Bruto (" & FORMAT([% Margen],"0.0%") & ")</span><b>RD$ " & FORMAT(DIVIDE(_mb,1000000,0),"#,##0.0") & "M</b></div><div style='background:#F1F5F9;height:9px;border-radius:5px;'><div style='background:#1E3A8A;width:100%;height:100%;border-radius:5px;'></div></div></div>" &
      "<div style='margin-bottom:5px;'><div style='display:flex;justify-content:space-between;font-size:11px;'><span>👥 (-) Nómina &amp; TSS</span><b style='color:#DC2626;'>-RD$ " & FORMAT(DIVIDE(_nom,1000000,0),"#,##0.0") & "M</b></div><div style='background:#F1F5F9;height:9px;border-radius:5px;'><div style='background:#EF4444;width:" & _wNom & "%;height:100%;border-radius:5px;'></div></div></div>" &
      "<div style='margin-bottom:5px;'><div style='display:flex;justify-content:space-between;font-size:11px;'><span>🚛 (-) Logística &amp; Flete</span><b style='color:#D97706;'>-RD$ " & FORMAT(DIVIDE(_log,1000000,0),"#,##0.0") & "M</b></div><div style='background:#F1F5F9;height:9px;border-radius:5px;'><div style='background:#F59E0B;width:" & _wLog & "%;height:100%;border-radius:5px;'></div></div></div>" &
      "<div style='margin-bottom:5px;'><div style='display:flex;justify-content:space-between;font-size:11px;'><span>⏳ (-) Merma FEFO + Marketing</span><b style='color:#D97706;'>-RD$ " & FORMAT(DIVIDE(_mer+_mkt,1000000,0),"#,##0.0") & "M</b></div><div style='background:#F1F5F9;height:9px;border-radius:5px;'><div style='background:#FB923C;width:" & _wMer & "%;height:100%;border-radius:5px;'></div></div></div>" &
      "<div><div style='display:flex;justify-content:space-between;font-size:11px;'><span>💎 (=) EBITDA Operativo</span><b style='color:" & IF(_eb>0,"#059669","#DC2626") & ";'>RD$ " & FORMAT(DIVIDE(_eb,1000000,0),"#,##0.0") & "M</b></div><div style='background:#F1F5F9;height:11px;border-radius:5px;'><div style='background:" & IF(_eb>0,"#10B981","#EF4444") & ";width:" & _wEB & "%;height:100%;border-radius:5px;'></div></div></div>" &
    "</div>" &
    "<div style='border-left:1px solid #E2E8F0;padding-left:12px;'>" &
      "<div style='font-size:10px;font-weight:800;color:#475569;margin-bottom:5px;'>🎯 PROGRESO OKRs CORPORATIVOS</div>" &
      "<div style='margin-bottom:7px;'><div style='display:flex;justify-content:space-between;font-size:11px;'><span>OKR 1: Meta Comercial</span><b>" & FORMAT([% Cumplimiento Meta],"0.0%") & "</b></div><div style='background:#F1F5F9;height:9px;border-radius:5px;'><div style='background:#10B981;width:" & _o1 & "%;height:100%;border-radius:5px;'></div></div></div>" &
      "<div style='margin-bottom:7px;'><div style='display:flex;justify-content:space-between;font-size:11px;'><span>OKR 2: OTIF Entregas</span><b>" & FORMAT([% OTIF Entregas],"0.0%") & "</b></div><div style='background:#F1F5F9;height:9px;border-radius:5px;'><div style='background:#2563EB;width:" & _o2 & "%;height:100%;border-radius:5px;'></div></div></div>" &
      "<div style='margin-bottom:7px;'><div style='display:flex;justify-content:space-between;font-size:11px;'><span>OKR 3: Disciplina GPS</span><b>" & FORMAT([% Visitas Presenciales GPS],"0.0%") & "</b></div><div style='background:#F1F5F9;height:9px;border-radius:5px;'><div style='background:#F59E0B;width:" & _o3 & "%;height:100%;border-radius:5px;'></div></div></div>" &
      "<div><div style='display:flex;justify-content:space-between;font-size:11px;'><span>OKR 4: Cobranza CxC</span><b>" & FORMAT([% Recuperacion Cartera],"0.0%") & "</b></div><div style='background:#F1F5F9;height:9px;border-radius:5px;'><div style='background:#7C3AED;width:" & _o4 & "%;height:100%;border-radius:5px;'></div></div></div>" &
    "</div>" &
  "</div>" &
"</div>"
""", f8)

    # --- 4 TOOLTIPS HD INTERACTIVOS (520x340 CON FOTOS RANDOMUSER API) ---
    add("HTML_Tooltip_Vendedor_HD", """
VAR _nom = COALESCE(MINX(VALUES(Dim_Vendedores[Vendedor]), Dim_Vendedores[Vendedor]), "Vendedor")
VAR _foto = COALESCE(MINX(VALUES(Dim_Vendedores[Foto_URL]), Dim_Vendedores[Foto_URL]), "https://randomuser.me/api/portraits/men/75.jpg")
VAR _zona = COALESCE(MINX(VALUES(Dim_Vendedores[Micro_Zona_Exclusiva]), Dim_Vendedores[Micro_Zona_Exclusiva]), "Territorio RD")
VAR _ruta = COALESCE(MINX(VALUES(Dim_Vendedores[Codigo_Ruta]), Dim_Vendedores[Codigo_Ruta]), "RUT")
VAR _fuerza = COALESCE(MINX(VALUES(Dim_Vendedores[Tipo_Fuerza]), Dim_Vendedores[Tipo_Fuerza]), "Comercial")
VAR _cp = [% Cumplimiento Meta]
VAR _col = IF(_cp >= 1.0, "#10B981", IF(_cp >= 0.90, "#F59E0B", "#EF4444"))
RETURN
"<div style='font-family:Segoe UI,sans-serif;width:100%;height:100%;background:#FFF;border:2px solid #0F172A;border-top:6px solid " & _col & ";border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;'>" &
  "<div style='display:flex;gap:12px;align-items:center;border-bottom:1px solid #E2E8F0;padding-bottom:10px;margin-bottom:10px;'>" &
    "<img src='" & _foto & "' style='width:68px;height:68px;border-radius:50%;border:2.5px solid #0F172A;object-fit:cover;'/>" &
    "<div><div style='font-size:16px;font-weight:800;color:#0F172A;'>" & _nom & "</div>" &
    "<div style='font-size:11px;color:#475569;'>🛣️ " & _ruta & " · " & _fuerza & "</div>" &
    "<div style='font-size:11px;color:#1E3A8A;font-weight:700;'>📍 " & _zona & "</div></div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;'>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>VENTAS NETAS</div><div style='font-size:14px;font-weight:800;'>RD$ " & FORMAT(DIVIDE([Ventas Netas],1000000,0),"#,##0.0") & "M</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>CUMPL. META</div><div style='font-size:14px;font-weight:800;color:" & _col & ";'>" & FORMAT(_cp,"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>% MARGEN</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Margen],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>EFECTIVIDAD VIS.</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Efectividad Visitas],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>PRESENCIAL GPS</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Visitas Presenciales GPS],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>DIST. GPS PROM</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([Distancia GPS Prom Visita (m)],"#,##0") & " m</div></div>" &
  "</div>" &
  "<div style='margin-top:10px;font-size:11px;font-weight:700;color:#334155;display:flex;justify-content:space-between;'><span>" & [Semaforo Meta] & "</span><span>" & [Semaforo GPS] & "</span></div>" &
"</div>"
""", f8)

    add("HTML_Tooltip_Chofer_HD", """
VAR _nom = COALESCE(MINX(VALUES(Dim_Choferes[Chofer]), Dim_Choferes[Chofer]), "Chofer")
VAR _foto = COALESCE(MINX(VALUES(Dim_Choferes[Foto_URL]), Dim_Choferes[Foto_URL]), "https://randomuser.me/api/portraits/men/45.jpg")
VAR _lic = COALESCE(MINX(VALUES(Dim_Choferes[Licencia_Tipo]), Dim_Choferes[Licencia_Tipo]), "Cat. 4")
VAR _ruta = COALESCE(MINX(VALUES(Dim_Choferes[Tipo_Ruta_Logistica]), Dim_Choferes[Tipo_Ruta_Logistica]), "CEDIS")
VAR _otif = [% OTIF Entregas]
VAR _col = IF(_otif >= 0.85, "#10B981", IF(_otif >= 0.78, "#F59E0B", "#EF4444"))
RETURN
"<div style='font-family:Segoe UI,sans-serif;width:100%;height:100%;background:#FFF;border:2px solid #0F172A;border-top:6px solid " & _col & ";border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;'>" &
  "<div style='display:flex;gap:12px;align-items:center;border-bottom:1px solid #E2E8F0;padding-bottom:10px;margin-bottom:10px;'>" &
    "<img src='" & _foto & "' style='width:68px;height:68px;border-radius:50%;border:2.5px solid #0F172A;object-fit:cover;'/>" &
    "<div><div style='font-size:16px;font-weight:800;color:#0F172A;'>🚛 " & _nom & "</div>" &
    "<div style='font-size:11px;color:#475569;'>🪪 Licencia: " & _lic & " · Base: CEDIS SD</div>" &
    "<div style='font-size:11px;color:#1E3A8A;font-weight:700;'>🛣️ " & _ruta & "</div></div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;'>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>DESPACHOS</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([Total Despachos],"#,##0") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>OTIF REAL</div><div style='font-size:14px;font-weight:800;color:" & _col & ";'>" & FORMAT(_otif,"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>GPS ENTREGA OK</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Entregas GPS Verificadas],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>KM RECORRIDOS</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([Km Recorridos CEDIS],"#,##0") & " km</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>CARGA MOVIDA</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([Peso Despachado Ton],"#,##0.0") & " T</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>COSTO FLETE</div><div style='font-size:14px;font-weight:800;'>RD$ " & FORMAT(DIVIDE([Costo Logistico Total],1000000,0),"#,##0.0") & "M</div></div>" &
  "</div>" &
  "<div style='margin-top:10px;font-size:11px;font-weight:700;color:#334155;'>" & [Semaforo OTIF] & " · Desviación GPS promedio: " & FORMAT([Desviacion GPS Entrega (m)],"#,##0") & " metros</div>" &
"</div>"
""", f8)

    add("HTML_Tooltip_Producto_HD", """
VAR _nom = COALESCE(MINX(VALUES(Dim_Productos[Producto]), Dim_Productos[Producto]), "Producto")
VAR _cat = COALESCE(MINX(VALUES(Dim_Productos[Categoria]), Dim_Productos[Categoria]), "Categoría")
VAR _dgii = COALESCE(MINX(VALUES(Dim_Productos[Categoria_Fiscal_DGII]), Dim_Productos[Categoria_Fiscal_DGII]), "ITBIS")
VAR _rot = COALESCE(MINX(VALUES(Dim_Productos[Rotacion_ABC]), Dim_Productos[Rotacion_ABC]), "ABC")
VAR _vida = COALESCE(MINX(VALUES(Dim_Productos[Vida_Util_Dias]), Dim_Productos[Vida_Util_Dias]), 0)
RETURN
"<div style='font-family:Segoe UI,sans-serif;width:100%;height:100%;background:#FFF;border:2px solid #0F172A;border-top:6px solid #1E3A8A;border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;'>" &
  "<div style='border-bottom:1px solid #E2E8F0;padding-bottom:8px;margin-bottom:10px;'>" &
    "<div style='font-size:15px;font-weight:800;color:#0F172A;'>📦 " & _nom & "</div>" &
    "<div style='font-size:11px;color:#475569;'>🏷️ " & _cat & " · 🇩🇴 " & _dgii & " · ⏳ Vida Útil: " & _vida & " días (" & _rot & ")</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;'>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>VENTAS NETAS</div><div style='font-size:14px;font-weight:800;'>RD$ " & FORMAT(DIVIDE([Ventas Netas],1000000,0),"#,##0.0") & "M</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>% MARGEN</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Margen],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>PED→FACT</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Cumplimiento Pedido-Factura],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>STOCK CIERRE</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([Stock Final Unidades],"#,##0") & " uds</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>TASA MERMA</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Tasa Merma],"0.00%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>PARETO ACUM.</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Acumulado Pareto Producto],"0.0%") & "</div></div>" &
  "</div>" &
  "<div style='margin-top:10px;font-size:11px;font-weight:700;display:flex;justify-content:space-between;'><span>" & [Clase ABC Producto] & "</span><span>" & [Semaforo Stock] & "</span></div>" &
"</div>"
""", f8)

    add("HTML_Tooltip_Cliente_HD", """
VAR _nom = COALESCE(MINX(VALUES(Dim_Clientes[Cliente]), Dim_Clientes[Cliente]), "Cliente")
VAR _tip = COALESCE(MINX(VALUES(Dim_Clientes[Tipo_Negocio]), Dim_Clientes[Tipo_Negocio]), "Negocio")
VAR _doc = COALESCE(MINX(VALUES(Dim_Clientes[RNC_Cedula]), Dim_Clientes[RNC_Cedula]), "RNC")
VAR _ecf = COALESCE(MINX(VALUES(Dim_Clientes[Tipo_Comprobante_Default]), Dim_Clientes[Tipo_Comprobante_Default]), "E31")
VAR _prv = COALESCE(MINX(VALUES(Dim_Clientes[Provincia]), Dim_Clientes[Provincia]), "RD")
RETURN
"<div style='font-family:Segoe UI,sans-serif;width:100%;height:100%;background:#FFF;border:2px solid #0F172A;border-top:6px solid #7C3AED;border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;'>" &
  "<div style='border-bottom:1px solid #E2E8F0;padding-bottom:8px;margin-bottom:10px;'>" &
    "<div style='font-size:15px;font-weight:800;color:#0F172A;'>🏢 " & _nom & "</div>" &
    "<div style='font-size:11px;color:#475569;'>🏪 " & _tip & " · 📍 " & _prv & " · 🇩🇴 Doc: " & _doc & " (" & _ecf & ")</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;'>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>VENTAS NETAS</div><div style='font-size:14px;font-weight:800;'>RD$ " & FORMAT(DIVIDE([Ventas Netas],1000000,0),"#,##0.00") & "M</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>FACTURAS</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([Total Facturas],"#,##0") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>% MARGEN</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([% Margen],"0.0%") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>CARTERA PEND.</div><div style='font-size:14px;font-weight:800;'>RD$ " & FORMAT([Cartera Pendiente CxC],"#,##0") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>SALDO EN MORA</div><div style='font-size:14px;font-weight:800;color:#DC2626;'>RD$ " & FORMAT([Cartera en Mora],"#,##0") & "</div></div>" &
    "<div style='background:#F8FAFC;border:1px solid #E2E8F0;border-radius:8px;padding:8px;'><div style='font-size:9px;color:#64748B;font-weight:700;'>VISITAS CRM</div><div style='font-size:14px;font-weight:800;'>" & FORMAT([Total Visitas],"#,##0") & "</div></div>" &
  "</div>" &
  "<div style='margin-top:10px;font-size:11px;font-weight:700;display:flex;justify-content:space-between;'><span>" & [Cluster ML Cliente] & "</span><span>" & [Clase ABC Cliente] & "</span></div>" &
"</div>"
""", f8)

    # --- PERFIL INSTITUCIONAL AUTOR (Estándar Canónico autor-footer-oficial-jpv) ---
    add("HTML_Perfil_Autor_JPV", """
"<div style='font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:3px solid #000000;box-shadow:6px 6px 0 #000000;border-radius:12px;padding:28px;max-width:1180px;margin:0 auto;color:#0F172A;'>" &
  "<div style='display:flex;gap:24px;align-items:center;border-bottom:3px solid #000;padding-bottom:20px;margin-bottom:20px;'>" &
    "<img src='https://avatars.githubusercontent.com/u/38921558?v=4' style='width:120px;height:120px;border-radius:50%;border:3px solid #000;box-shadow:4px 4px 0 #000;'/>" &
    "<div>" &
      "<h1 style='margin:0;font-size:28px;font-weight:900;color:#000;'>Ing. Juancito Peña Vizcaíno</h1>" &
      "<p style='margin:4px 0 12px 0;font-size:14px;color:#334155;font-weight:600;'>Arquitecto de Datos, Business Intelligence, Full Stack &amp; Líder I+D+i · DataIADev · Docente Universitario (Sistemas O&amp;M, 15+ años)</p>" &
      "<div style='display:flex;gap:8px;flex-wrap:wrap;'>" &
        "<span style='background:#000;color:#FFF;padding:4px 12px;font-size:11px;font-weight:800;border:2px solid #000;'>Data Analyst &amp; BI Architect</span>" &
        "<span style='background:#DA291C;color:#FFF;padding:4px 12px;font-size:11px;font-weight:800;border:2px solid #000;'>Full Stack Dev</span>" &
        "<span style='background:#1D4ED8;color:#FFF;padding:4px 12px;font-size:11px;font-weight:800;border:2px solid #000;'>AI, RAG &amp; API Expert</span>" &
        "<span style='background:#FACC15;color:#000;padding:4px 12px;font-size:11px;font-weight:800;border:2px solid #000;'>Líder I+D+i</span>" &
      "</div>" &
    "</div>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1.2fr 0.8fr;gap:20px;'>" &
    "<div>" &
      "<h3 style='margin:0 0 8px 0;font-size:15px;font-weight:800;color:#000;'>🏛️ Arquitectura de Esta Solución Enterprise ERP + CRM + BI (RD)</h3>" &
      "<p style='font-size:13px;line-height:1.6;color:#334155;'>Proyecto modular PBIP/PBIR + TMDL conectado directamente a <b>SQL Server (ERP_CRM_CONSUMO_RD_PRO)</b> bajo esquema en estrella Kimball puro (<b>21 tablas · 40 relaciones activas sin ambigüedad · 166,756 registros</b>): cubre las 32 demarcaciones de República Dominicana, 50 vendedores con ruteros exclusivos sin solapamiento, 5,000 clientes con RNC/Cédula DGII válidos, Facturación Electrónica e-CF (Ley 32-23), auditoría GPS Haversine para preventa y choferes, cumplimiento Pedidos→Facturación (85%–110%), inventario FEFO, nómina RD (TSS/ISR/HE/Comisiones), Marketing ROAS, Clustering ML, Pareto 80/20 y OKRs ejecutivos.</p>" &
    "</div>" &
    "<div style='background:#F8FAFC;border:2px solid #000;padding:16px;border-radius:8px;'>" &
      "<h3 style='margin:0 0 10px 0;font-size:14px;font-weight:800;'>🌐 Canales Oficiales &amp; Stack</h3>" &
      "<div style='font-size:12px;line-height:1.9;font-weight:700;'>" &
        "<div>📺 YouTube: <b>@JuancitoDevV</b></div>" &
        "<div>💻 GitHub: <b>github.com/JUANCITOPENA</b></div>" &
        "<div>💼 LinkedIn: <b>Juancito Peña Vizcaíno</b></div>" &
        "<div>🐦 X / Twitter: <b>@JuancitoPenaV</b></div>" &
        "<div style='margin-top:8px;padding-top:8px;border-top:2px solid #000;font-size:11px;color:#475569;'>Stack: SQL Server · Power BI PBIP/PBIR/TMDL · DAX · Python · .NET · Flutter · IA Generativa</div>" &
      "</div>" &
    "</div>" &
  "</div>" &
"</div>"
""", f8)

    # --- BRANDING SIDEBAR VERTICAL (HTML compacto para la cabecera del menú izquierdo) ---
    add("HTML_Sidebar_Brand", """
"<div style='font-family:Segoe UI,sans-serif;background:#0F172A;color:#FFFFFF;border-radius:10px;padding:12px;text-align:center;border-bottom:4px solid #DA291C;'>" &
  "<div style='font-size:20px;margin-bottom:2px;'>🇩🇴</div>" &
  "<div style='font-size:13px;font-weight:900;letter-spacing:0.5px;'>ERP · CRM · BI 360°</div>" &
  "<div style='font-size:10px;color:#94A3B8;margin-top:2px;'>Consumo &amp; Perecederos RD</div>" &
  "<div style='font-size:9px;color:#38BDF8;font-weight:700;margin-top:6px;'>SQL Server · 32 Provincias</div>" &
"</div>"
""", f8)

    header = (
        "table _Medidas\n"
        f"\tlineageTag: {_g()}\n\n"
    )
    body = "\n".join(txt for _, txt in m_list)
    partition = (
        "\tcolumn _Dummy\n"
        "\t\tdataType: string\n"
        "\t\tisHidden\n"
        f"\t\tlineageTag: {_g()}\n"
        "\t\tsummarizeBy: none\n"
        "\t\tsourceColumn: _Dummy\n\n"
        "\tpartition _Medidas = m\n"
        "\t\tmode: import\n"
        "\t\tsource =\n"
        "\t\t\tlet\n"
        '\t\t\t    Origen = #table({"_Dummy"}, {{""}})\n'
        "\t\t\tin\n"
        "\t\t\t    Origen\n\n"
        "\tannotation PBI_ResultType = Table\n"
    )

    return header + body + partition, [name for name, _ in m_list]
