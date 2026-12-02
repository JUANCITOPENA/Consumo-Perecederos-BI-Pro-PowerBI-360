# -*- coding: utf-8 -*-
"""
Mejora Quirúrgica UX/UI & Storytelling:
  - Página 04 (Finanzas, ML & OKRs): Full-Bleed + tipografías grandes + barras
    enriquecidas en HTML_ML_Cluster_Pareto_SVG, HTML_OKR_PnL_Waterfall_SVG,
    HTML_KPI_Finanzas_ML_1x6 y HTML_Insight_Finanzas_ML.
  - Página 06 (Geo-Mapas & Cruces):
      * Nueva medida `% Participacion Ventas`.
      * Azure Maps (`p6_map_rd`): quitar etiquetas de nombre de provincia (cero ruido).
      * Radar SVG (`HTML_Geo_Mapa_SVG_Cruces`): mostrar `% Participación` en vez de nombre.
      * Cruce Logístico (`p6_scatter_geo`): reemplazar Scatter confuso de 32 puntos por
        gráfico combinado ejecutivo `lineClusteredColumnComboChart` (Macro-Región:
        Ventas Netas en Columnas vs % OTIF Entregas en Línea con etiquetas) para toma
        de decisiones en 3 segundos.
      * Tabla territorial (`p6_tbl_geo_cruces`): añadir `📊 Part.%` y `⛽ Flete%`.
"""

import os
import re
import sys
import json
import uuid
import hashlib

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR = r"C:\Users\User\Desktop\CARPETA DE TRABAJO DE ANTIGRAVITY CLI-JPV\Consumo_Perecederos_BI_Pro\PowerBI_Enterprise_360"
MEDIDAS_TMDL = os.path.join(BASE_DIR, "ERP_CRM_Consumo_RD_360.SemanticModel", "definition", "tables", "_Medidas.tmdl")
PAGES_DIR = os.path.join(BASE_DIR, "ERP_CRM_Consumo_RD_360.Report", "definition", "pages")
SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.12.0/schema.json"


def _lit(val: str) -> dict:
    return {"expr": {"Literal": {"Value": val}}}


def _color(hex_c: str) -> dict:
    return {"solid": {"color": _lit(f"'{hex_c}'")}}


def _fid(seed: str) -> str:
    return hashlib.md5(seed.encode("utf-8")).hexdigest()[:20]


def _col_proj(entity: str, prop: str, display_name: str = None) -> dict:
    p = {
        "field": {"Column": {"Expression": {"SourceRef": {"Entity": entity}}, "Property": prop}},
        "queryRef": f"{entity}.{prop}",
        "nativeQueryRef": prop,
        "active": True,
    }
    if display_name:
        p["displayName"] = display_name
    return p


def _meas_proj(prop: str, display_name: str = None) -> dict:
    p = {
        "field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Medidas"}}, "Property": prop}},
        "queryRef": f"_Medidas.{prop}",
        "nativeQueryRef": prop,
        "active": True,
    }
    if display_name:
        p["displayName"] = display_name
    return p


def _build_filter_config(visual_name: str, projections: list) -> dict:
    filters, seen = [], set()
    for pr in projections:
        qr = pr["queryRef"]
        if qr in seen:
            continue
        seen.add(qr)
        fld = pr["field"]
        filters.append({
            "name": _fid(f"{visual_name}:{qr}"),
            "field": fld,
            "type": "Categorical" if "Column" in fld else "Advanced",
        })
    return {"filters": filters}


def fmt_measure(name: str, expr: str, fmt: str = None, folder: str = "08. Visuales HTML y SVG", existing_lt: str = None) -> str:
    quoted = f"'{name}'" if any(c in name for c in " %()-+→/") else name
    lines = expr.strip("\n").splitlines()
    if len(lines) == 1:
        block = f"\tmeasure {quoted} = {lines[0].strip()}\n"
    else:
        body = "\n".join(f"\t\t\t{ln}" for ln in lines)
        block = f"\tmeasure {quoted} =\n{body}\n"
    if fmt:
        block += f"\t\tformatString: {fmt}\n"
    block += f"\t\tdisplayFolder: {folder}\n"
    block += f"\t\tlineageTag: {existing_lt or uuid.uuid4()}\n"
    return block


def replace_or_insert_measure(content: str, name: str, expr: str, fmt: str = None, folder: str = "08. Visuales HTML y SVG") -> str:
    q = re.escape(f"'{name}'")
    nq = re.escape(name)
    pat = re.compile(rf"(?m)^\tmeasure (?:{q}|{nq}) =.*?(?=^\t(?:measure |column |partition |annotation ))", re.S)
    m = pat.search(content)
    existing_lt = None
    if m:
        lt_m = re.search(r"lineageTag:\s*(\S+)", m.group(0))
        if lt_m:
            existing_lt = lt_m.group(1)
        new_block = fmt_measure(name, expr, fmt=fmt, folder=folder, existing_lt=existing_lt) + "\n"
        return content[:m.start()] + new_block + content[m.end():]
    else:
        new_block = fmt_measure(name, expr, fmt=fmt, folder=folder) + "\n"
        return content.replace("\tcolumn _Dummy", new_block + "\tcolumn _Dummy", 1)


def update_measures():
    with open(MEDIDAS_TMDL, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Nueva medida % Participacion Ventas
    content = replace_or_insert_measure(
        content,
        "% Participacion Ventas",
        "DIVIDE([Ventas Netas], CALCULATE([Ventas Netas], ALLSELECTED(Dim_Geografia_RD)), 0)",
        fmt="0.0%",
        folder="09. Geo-Mapas, Clusters, Cuadrante y Narrativa",
    )

    # 2. Página 04: HTML_KPI_Finanzas_ML_1x6 (Full-Bleed + 24px bold)
    content = replace_or_insert_measure(
        content,
        "HTML_KPI_Finanzas_ML_1x6",
        """VAR _eb = [EBITDA Operativo]
VAR _ebpy = [EBITDA Operativo SPLY]
VAR _ebm = [% Margen EBITDA]
VAR _ebc = IF(_eb > 0, "#059669", "#DC2626")
VAR _ebb = IF(_eb > 0, "#DCFCE7", "#FEE2E2")
VAR _nom = [Costo Nomina Empresa]
VAR _nompct = DIVIDE(_nom, [Ventas Netas], 0)
VAR _nomc = IF(_nompct <= 0.16, "#059669", IF(_nompct <= 0.22, "#D97706", "#DC2626"))
VAR _nomb = IF(_nompct <= 0.16, "#DCFCE7", IF(_nompct <= 0.22, "#FEF3C7", "#FEE2E2"))
VAR _roi = [ROI Operativo %]
VAR _roipy = [ROI Operativo SPLY]
VAR _roic = IF(_roi >= 0.15, "#059669", IF(_roi >= 0.05, "#D97706", "#DC2626"))
VAR _roib = IF(_roi >= 0.15, "#DCFCE7", IF(_roi >= 0.05, "#FEF3C7", "#FEE2E2"))
VAR _roe = [ROE %]
VAR _roepy = [ROE SPLY]
VAR _roec = IF(_roe >= 0.15, "#059669", IF(_roe >= 0.05, "#D97706", "#DC2626"))
VAR _roeb = IF(_roe >= 0.15, "#DCFCE7", IF(_roe >= 0.05, "#FEF3C7", "#FEE2E2"))
VAR _roas = [ROAS Marketing]
VAR _okr = [OKR Score Global]
VAR _okrc = IF(_okr >= 0.95, "#059669", IF(_okr >= 0.85, "#D97706", "#DC2626"))
VAR _okrb = IF(_okr >= 0.95, "#DCFCE7", IF(_okr >= 0.85, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;'>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _ebc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>EBITDA Operativo</span><span style='font-size:17px;'>💎</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_eb, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>SPLY: <b>RD$ " & FORMAT(DIVIDE(_ebpy, 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _ebb & ";color:" & _ebc & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & FORMAT(_ebm, "0.0%") & " Vta</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _nomc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Nómina + TSS RD</span><span style='font-size:17px;'>👥</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_nom, 1000000, 0), "#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Com+HE: <b>RD$ " & FORMAT(DIVIDE([Total Comisiones]+[Total Horas Extras], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:" & _nomb & ";color:" & _nomc & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & FORMAT(_nompct, "0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _roic & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>ROI Operativo</span><span style='font-size:17px;'>📈</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_roi, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>SPLY: <b>" & FORMAT(_roipy, "0.0%") & "</b></span><span style='background:" & _roib & ";color:" & _roic & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & IF(_roi >= _roipy, "▲ ", "▼ ") & FORMAT((_roi - _roipy)*100, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _roec & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>ROE Patrimonio</span><span style='font-size:17px;'>🏛️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_roe, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>SPLY: <b>" & FORMAT(_roepy, "0.0%") & "</b></span><span style='background:" & _roeb & ";color:" & _roec & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & IF(_roe >= _roepy, "▲ ", "▼ ") & FORMAT((_roe - _roepy)*100, "+0.0;-0.0;0.0") & " pp</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #2563EB;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>ROAS Marketing</span><span style='font-size:17px;'>📣</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_roas, "0.0") & "x</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Inv: <b>RD$ " & FORMAT(DIVIDE([Inversion Marketing], 1000000, 0), "#,##0.0") & "M</b></span><span style='background:#DBEAFE;color:#1E40AF;font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>RD$ " & FORMAT(DIVIDE([Ventas Atribuidas Marketing], 1000000, 0), "#,##0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _okrc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>OKR Score Global</span><span style='font-size:17px;'>🏆</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_okr, "0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Meta OKR: <b>95%</b></span><span style='background:" & _okrb & ";color:" & _okrc & ";font-size:11px;font-weight:800;padding:2px 7px;border-radius:5px;'>" & IF(_okr >= 0.95, "🟢 Óptimo", IF(_okr >= 0.85, "🟡 Alerta", "🔴 Crítico")) & "</span></div>" &
  "</div>" &
"</div>" """,
        folder="08. Visuales HTML y SVG",
    )

    content = replace_or_insert_measure(
        content,
        "HTML_Insight_Finanzas_ML",
        """VAR _eb = [EBITDA Operativo]
VAR _okr = [OKR Score Global]
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-left:6px solid #7C3AED;border-radius:8px;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:#0F172A;'>" &
  "<div><b>🧠 INTELIGENCIA FINANCIERA, ML &amp; OKRs:</b> EBITDA Operativo de <b style='color:#059669;'>RD$ " & FORMAT(DIVIDE(_eb, 1000000, 0), "#,##0.0") & "M (" & FORMAT([% Margen EBITDA], "0.0%") & ")</b> · ROI: <b>" & FORMAT([ROI Operativo %], "0.0%") & "</b> · ROE: <b>" & FORMAT([ROE %], "0.0%") & "</b> · OKR Score: <b>" & FORMAT(_okr, "0.0%") & "</b> · Nómina + TSS: <b>" & FORMAT(DIVIDE([Costo Nomina Empresa], [Ventas Netas], 0), "0.0%") & "</b> s/ventas.</div>" &
  "<div style='font-size:11.5px;font-weight:800;background:#EDE9FE;color:#5B21B6;padding:4px 10px;border-radius:6px;white-space:nowrap;margin-left:12px;'>🤖 K-Means · Pareto 80/20 · P&amp;L</div>" &
"</div>" """,
        folder="08. Visuales HTML y SVG",
    )

    # 3. Página 04 — Panel Izquierdo Rediseñado: HTML_ML_Cluster_Pareto_SVG (FULL-BLEED, GRANDE, STORYTELLING)
    content = replace_or_insert_measure(
        content,
        "HTML_ML_Cluster_Pareto_SVG",
        """VAR _totV = MAX(1, [Ventas Netas])
VAR _tCli =
    ADDCOLUMNS(
        VALUES(Dim_Clientes[Codigo_Cliente]),
        "_v", [Ventas Netas],
        "_f", [Total Facturas],
        "_m", [% Margen]
    )
VAR _g1 = FILTER(_tCli, [_v] >= 1200000 && [_f] >= 4)
VAR _g2 = FILTER(_tCli, NOT([_v] >= 1200000 && [_f] >= 4) && ([_v] >= 450000 || [_f] >= 3))
VAR _g3 = FILTER(_tCli, [_v] > 0 && NOT([_v] >= 450000 || [_f] >= 3) && [_m] >= 0.27 && [_v] >= 120000)
VAR _g4 = FILTER(_tCli, [_v] > 0 && NOT([_v] >= 450000 || [_f] >= 3) && NOT([_m] >= 0.27 && [_v] >= 120000))

VAR _c1 = COUNTROWS(_g1) VAR _v1 = COALESCE(SUMX(_g1, [_v]), 0)
VAR _c2 = COUNTROWS(_g2) VAR _v2 = COALESCE(SUMX(_g2, [_v]), 0)
VAR _c3 = COUNTROWS(_g3) VAR _v3 = COALESCE(SUMX(_g3, [_v]), 0)
VAR _c4 = COUNTROWS(_g4) VAR _v4 = MAX(0, _totV - _v1 - _v2 - _v3)
VAR _cTot = MAX(1, _c1 + _c2 + _c3 + _c4)

VAR _p1 = ROUND(DIVIDE(_v1, _totV, 0) * 100, 1)
VAR _p2 = ROUND(DIVIDE(_v2, _totV, 0) * 100, 1)
VAR _p3 = ROUND(DIVIDE(_v3, _totV, 0) * 100, 1)
VAR _p4 = ROUND(DIVIDE(_v4, _totV, 0) * 100, 1)
VAR _topConc = ROUND(_p1 + _p2, 1)

VAR _pA = COUNTROWS(FILTER(VALUES(Dim_Productos[Codigo_Producto]), [% Acumulado Pareto Producto] <= 0.80 && [Ventas Netas] > 0))
VAR _pB = COUNTROWS(FILTER(VALUES(Dim_Productos[Codigo_Producto]), [% Acumulado Pareto Producto] > 0.80 && [% Acumulado Pareto Producto] <= 0.95))
VAR _pC = COUNTROWS(FILTER(VALUES(Dim_Productos[Codigo_Producto]), [% Acumulado Pareto Producto] > 0.95 && [Ventas Netas] > 0))
VAR _pTot = MAX(1, _pA + _pB + _pC)
VAR _wPA = INT(ROUND(DIVIDE(_pA, _pTot, 0) * 100, 0))
VAR _wPB = INT(ROUND(DIVIDE(_pB, _pTot, 0) * 100, 0))
VAR _wPC = MAX(0, 100 - _wPA - _wPB)

VAR _vA = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] >= 1.03))
VAR _vB = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] >= 0.94 && [% Cumplimiento Meta] < 1.03))
VAR _vC = COUNTROWS(FILTER(VALUES(Dim_Vendedores[Codigo_Vendedor]), [% Cumplimiento Meta] > 0 && [% Cumplimiento Meta] < 0.94))
VAR _vTot = MAX(1, _vA + _vB + _vC)
VAR _wVA = INT(ROUND(DIVIDE(_vA, _vTot, 0) * 100, 0))
VAR _wVB = INT(ROUND(DIVIDE(_vB, _vTot, 0) * 100, 0))
VAR _wVC = MAX(0, 100 - _wVA - _wVB)

RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:14px 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:12px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:8px;flex-shrink:0;'>" &
    "<div>" &
      "<div style='font-size:15px;font-weight:900;color:#0F172A;'>🤖 CLUSTERING ML (K-MEANS / RFM) &amp; PARETO ABC 80/20</div>" &
      "<div style='font-size:11px;color:#475569;font-weight:700;margin-top:2px;'>C1 + C2 concentran <b style='color:#1E3A8A;'>" & FORMAT(_topConc,"0.0") & "%</b> de los ingresos sobre <b>" & FORMAT(_cTot,"#,##0") & " clientes activos</b></div>" &
    "</div>" &
    "<span style='font-size:11.5px;font-weight:900;background:#EEF2FF;color:#3730A3;border:1.5px solid #C7D2FE;padding:4px 10px;border-radius:8px;'>" & FORMAT(_cTot, "#,##0") & " Clientes</span>" &
  "</div>" &

  "<div style='display:flex;flex-direction:column;justify-content:space-evenly;flex:1;padding:6px 0;'>" &
    "<div>" &
      "<div style='display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:4px;'><span><b style='color:#1E3A8A;'>💎 C1: VIP Estratégico</b> <span style='background:#DBEAFE;color:#1E40AF;font-size:11px;font-weight:800;padding:1px 7px;border-radius:4px;margin-left:4px;'>" & FORMAT(_c1,"#,##0") & " cli</span></span><span style='font-size:13.5px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v1,1000000,0),"#,##0.0") & "M <span style='color:#1E3A8A;'>(" & FORMAT(_p1,"0.0") & "%)</span></span></div>" &
      "<div style='background:#E2E8F0;height:14px;border-radius:7px;overflow:hidden;'><div style='background:linear-gradient(90deg,#1E3A8A,#3B82F6);width:" & INT(ROUND(MIN(100,_p1),0)) & "%;height:100%;border-radius:7px;'></div></div>" &
    "</div>" &
    "<div>" &
      "<div style='display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:4px;'><span><b style='color:#047857;'>🚀 C2: Alto Crecimiento</b> <span style='background:#DCFCE7;color:#065F46;font-size:11px;font-weight:800;padding:1px 7px;border-radius:4px;margin-left:4px;'>" & FORMAT(_c2,"#,##0") & " cli</span></span><span style='font-size:13.5px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v2,1000000,0),"#,##0.0") & "M <span style='color:#059669;'>(" & FORMAT(_p2,"0.0") & "%)</span></span></div>" &
      "<div style='background:#E2E8F0;height:14px;border-radius:7px;overflow:hidden;'><div style='background:linear-gradient(90deg,#059669,#34D399);width:" & INT(ROUND(MIN(100,_p2),0)) & "%;height:100%;border-radius:7px;'></div></div>" &
    "</div>" &
    "<div>" &
      "<div style='display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:4px;'><span><b style='color:#B45309;'>⚖️ C3: Rentable Estable</b> <span style='background:#FEF3C7;color:#92400E;font-size:11px;font-weight:800;padding:1px 7px;border-radius:4px;margin-left:4px;'>" & FORMAT(_c3,"#,##0") & " cli</span></span><span style='font-size:13.5px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v3,1000000,0),"#,##0.0") & "M <span style='color:#D97706;'>(" & FORMAT(_p3,"0.0") & "%)</span></span></div>" &
      "<div style='background:#E2E8F0;height:14px;border-radius:7px;overflow:hidden;'><div style='background:linear-gradient(90deg,#D97706,#FBBF24);width:" & INT(ROUND(MIN(100,_p3),0)) & "%;height:100%;border-radius:7px;'></div></div>" &
    "</div>" &
    "<div>" &
      "<div style='display:flex;justify-content:space-between;align-items:baseline;font-size:13px;margin-bottom:4px;'><span><b style='color:#B91C1C;'>⚠️ C4: Desarrollo / Riesgo</b> <span style='background:#FEE2E2;color:#991B1B;font-size:11px;font-weight:800;padding:1px 7px;border-radius:4px;margin-left:4px;'>" & FORMAT(_c4,"#,##0") & " cli</span></span><span style='font-size:13.5px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v4,1000000,0),"#,##0.0") & "M <span style='color:#DC2626;'>(" & FORMAT(_p4,"0.0") & "%)</span></span></div>" &
      "<div style='background:#E2E8F0;height:14px;border-radius:7px;overflow:hidden;'><div style='background:linear-gradient(90deg,#DC2626,#F87171);width:" & INT(ROUND(MIN(100,_p4),0)) & "%;height:100%;border-radius:7px;'></div></div>" &
    "</div>" &
  "</div>" &

  "<div style='display:grid;grid-template-columns:1fr 1fr;gap:12px;border-top:1.5px solid #E2E8F0;padding-top:10px;flex-shrink:0;'>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-radius:9px;padding:10px 12px;'>" &
      "<div style='font-size:11.5px;font-weight:900;color:#0F172A;margin-bottom:6px;'>📦 PARETO ABC PRODUCTOS (" & _pTot & " SKUs)</div>" &
      "<div style='display:flex;height:9px;border-radius:5px;overflow:hidden;margin-bottom:6px;'><div style='background:#10B981;width:" & _wPA & "%;'></div><div style='background:#F59E0B;width:" & _wPB & "%;'></div><div style='background:#EF4444;width:" & _wPC & "%;'></div></div>" &
      "<div style='display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;'><span style='color:#047857;'>🟢 A: " & _pA & "</span><span style='color:#B45309;'>🟡 B: " & _pB & "</span><span style='color:#B91C1C;'>🔴 C: " & _pC & "</span></div>" &
    "</div>" &
    "<div style='background:#F8FAFC;border:1.5px solid #CBD5E1;border-radius:9px;padding:10px 12px;'>" &
      "<div style='font-size:11.5px;font-weight:900;color:#0F172A;margin-bottom:6px;'>👥 MATRIZ ABC VENDEDORES (" & _vTot & " Ven)</div>" &
      "<div style='display:flex;height:9px;border-radius:5px;overflow:hidden;margin-bottom:6px;'><div style='background:#10B981;width:" & _wVA & "%;'></div><div style='background:#F59E0B;width:" & _wVB & "%;'></div><div style='background:#EF4444;width:" & _wVC & "%;'></div></div>" &
      "<div style='display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;'><span style='color:#047857;'>🟢 Top: " & _vA & "</span><span style='color:#B45309;'>🟡 Med: " & _vB & "</span><span style='color:#B91C1C;'>🔴 Mej: " & _vC & "</span></div>" &
    "</div>" &
  "</div>" &
"</div>" """,
        folder="08. Visuales HTML y SVG",
    )

    # 4. Página 04 — Panel Derecho Rediseñado: HTML_OKR_PnL_Waterfall_SVG (FULL-BLEED, CASCADA REAL + OKRS GRANDES)
    content = replace_or_insert_measure(
        content,
        "HTML_OKR_PnL_Waterfall_SVG",
        """VAR _vn = MAX(1, [Ventas Netas])
VAR _mb = [Margen Bruto]
VAR _mbSafe = MAX(1, _mb)
VAR _nom = [Costo Nomina Empresa]
VAR _log = [Costo Logistico Total]
VAR _mkt = [Inversion Marketing]
VAR _mer = [Costo Merma Vencimiento]
VAR _eb = [EBITDA Operativo]

VAR _wNom = INT(ROUND(MIN(100, MAX(4, DIVIDE(_nom, _mbSafe, 0) * 100)), 0))
VAR _wLog = INT(ROUND(MIN(100, MAX(4, DIVIDE(_log, _mbSafe, 0) * 100)), 0))
VAR _wMer = INT(ROUND(MIN(100, MAX(4, DIVIDE(_mer + _mkt, _mbSafe, 0) * 100)), 0))
VAR _wEB  = INT(ROUND(MIN(100, MAX(6, DIVIDE(ABS(_eb), _mbSafe, 0) * 100)), 0))
VAR _offNom = MAX(0, 100 - _wNom)
VAR _offLog = MAX(0, _offNom - _wLog)
VAR _offMer = MAX(0, _offLog - _wMer)

VAR _o1v = [% Cumplimiento Meta]
VAR _o2v = [% OTIF Entregas]
VAR _o3v = [% Visitas Presenciales GPS]
VAR _o4v = [% Recuperacion Cartera]
VAR _o1 = INT(ROUND(MIN(100, _o1v * 100), 0))
VAR _o2 = INT(ROUND(MIN(100, _o2v * 100), 0))
VAR _o3 = INT(ROUND(MIN(100, _o3v * 100), 0))
VAR _o4 = INT(ROUND(MIN(100, _o4v * 100), 0))
VAR _okr = [OKR Score Global]

VAR _ebCol = IF(_eb > 0, "#059669", "#DC2626")
VAR _ebBg  = IF(_eb > 0, "#DCFCE7", "#FEE2E2")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:14px 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:12px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:8px;flex-shrink:0;'>" &
    "<div>" &
      "<div style='font-size:15px;font-weight:900;color:#0F172A;'>🏛️ CASCADA P&amp;L EJECUTIVA &amp; TABLERO OKRs</div>" &
      "<div style='font-size:11px;color:#475569;font-weight:700;margin-top:2px;'>Puente real de <b>Margen Bruto (" & FORMAT([% Margen],"0.0%") & ")</b> hacia <b>EBITDA Operativo (" & FORMAT([% Margen EBITDA],"0.0%") & ")</b></div>" &
    "</div>" &
    "<span style='font-size:12px;font-weight:900;background:" & _ebBg & ";color:" & _ebCol & ";border:1.5px solid " & _ebCol & ";padding:4px 10px;border-radius:8px;'>EBITDA RD$ " & FORMAT(DIVIDE(_eb,1000000,0),"#,##0.0") & "M</span>" &
  "</div>" &

  "<div style='display:grid;grid-template-columns:1.12fr 0.88fr;gap:16px;flex:1;padding-top:10px;min-height:0;'>" &
    -- COLUMNA IZQUIERDA: CASCADA WATERFALL P&L
    "<div style='display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='font-size:11.5px;font-weight:900;color:#334155;text-transform:uppercase;letter-spacing:0.3px;'>📉 Estructura P&amp;L (Cascada sobre Margen)</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>💰 Margen Bruto</b> <span style='color:#64748B;font-size:11px;'>(" & FORMAT(DIVIDE(_mb,_vn,0),"0.0%") & " Vta)</span></span><b style='color:#1E3A8A;'>RD$ " & FORMAT(DIVIDE(_mb,1000000,0),"#,##0.0") & "M</b></div>" &
        "<div style='background:#E2E8F0;height:14px;border-radius:6px;overflow:hidden;'><div style='background:linear-gradient(90deg,#1E3A8A,#2563EB);width:100%;height:100%;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>👥 (-) Nómina &amp; TSS</b> <span style='color:#64748B;font-size:11px;'>(" & FORMAT(DIVIDE(_nom,_vn,0),"0.0%") & ")</span></span><b style='color:#DC2626;'>-RD$ " & FORMAT(DIVIDE(_nom,1000000,0),"#,##0.0") & "M</b></div>" &
        "<div style='background:#F1F5F9;height:14px;border-radius:6px;overflow:hidden;position:relative;'><div style='background:#EF4444;position:absolute;left:" & _offNom & "%;width:" & _wNom & "%;height:100%;border-radius:4px;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>🚛 (-) Logística &amp; Flete</b> <span style='color:#64748B;font-size:11px;'>(" & FORMAT(DIVIDE(_log,_vn,0),"0.0%") & ")</span></span><b style='color:#D97706;'>-RD$ " & FORMAT(DIVIDE(_log,1000000,0),"#,##0.0") & "M</b></div>" &
        "<div style='background:#F1F5F9;height:14px;border-radius:6px;overflow:hidden;position:relative;'><div style='background:#F59E0B;position:absolute;left:" & _offLog & "%;width:" & _wLog & "%;height:100%;border-radius:4px;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>⏳ (-) Merma + Marketing</b> <span style='color:#64748B;font-size:11px;'>(" & FORMAT(DIVIDE(_mer+_mkt,_vn,0),"0.0%") & ")</span></span><b style='color:#EA580C;'>-RD$ " & FORMAT(DIVIDE(_mer+_mkt,1000000,0),"#,##0.0") & "M</b></div>" &
        "<div style='background:#F1F5F9;height:14px;border-radius:6px;overflow:hidden;position:relative;'><div style='background:#FB923C;position:absolute;left:" & _offMer & "%;width:" & _wMer & "%;height:100%;border-radius:4px;'></div></div>" &
      "</div>" &
      "<div style='background:" & _ebBg & ";border:1.5px solid " & _ebCol & ";border-radius:8px;padding:7px 10px;'>" &
        "<div style='display:flex;justify-content:space-between;font-size:13.5px;margin-bottom:4px;'><b style='color:#0F172A;'>💎 (=) EBITDA Operativo</b><b style='color:" & _ebCol & ";'>RD$ " & FORMAT(DIVIDE(_eb,1000000,0),"#,##0.0") & "M (" & FORMAT([% Margen EBITDA],"0.0%") & ")</b></div>" &
        "<div style='background:#FFFFFF;height:12px;border-radius:6px;overflow:hidden;'><div style='background:" & _ebCol & ";width:" & _wEB & "%;height:100%;border-radius:6px;'></div></div>" &
      "</div>" &
    "</div>" &

    -- COLUMNA DERECHA: OKRs ESTRATÉGICOS CON SEMÁFORO VS META
    "<div style='border-left:2px solid #E2E8F0;padding-left:14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='font-size:11.5px;font-weight:900;color:#334155;text-transform:uppercase;letter-spacing:0.3px;'>🎯 Progreso OKRs vs Meta</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>OKR 1 · Meta Com.</b> <span style='font-size:10.5px;color:#64748B;'>(Obj 100%)</span></span><b style='color:" & IF(_o1v>=1,"#059669",IF(_o1v>=0.9,"#D97706","#DC2626")) & ";'>" & FORMAT(_o1v,"0.0%") & "</b></div>" &
        "<div style='background:#E2E8F0;height:13px;border-radius:6px;overflow:hidden;'><div style='background:" & IF(_o1v>=1,"#10B981",IF(_o1v>=0.9,"#F59E0B","#EF4444")) & ";width:" & _o1 & "%;height:100%;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>OKR 2 · OTIF Flota</b> <span style='font-size:10.5px;color:#64748B;'>(Obj 85%)</span></span><b style='color:" & IF(_o2v>=0.85,"#059669",IF(_o2v>=0.78,"#D97706","#DC2626")) & ";'>" & FORMAT(_o2v,"0.0%") & "</b></div>" &
        "<div style='background:#E2E8F0;height:13px;border-radius:6px;overflow:hidden;'><div style='background:#2563EB;width:" & _o2 & "%;height:100%;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>OKR 3 · GPS Campo</b> <span style='font-size:10.5px;color:#64748B;'>(Obj 75%)</span></span><b style='color:" & IF(_o3v>=0.75,"#059669",IF(_o3v>=0.65,"#D97706","#DC2626")) & ";'>" & FORMAT(_o3v,"0.0%") & "</b></div>" &
        "<div style='background:#E2E8F0;height:13px;border-radius:6px;overflow:hidden;'><div style='background:#F59E0B;width:" & _o3 & "%;height:100%;'></div></div>" &
      "</div>" &
      "<div>" &
        "<div style='display:flex;justify-content:space-between;font-size:12.5px;margin-bottom:3px;'><span><b>OKR 4 · Cobro CxC</b> <span style='font-size:10.5px;color:#64748B;'>(Obj 94%)</span></span><b style='color:" & IF(_o4v>=0.94,"#059669",IF(_o4v>=0.88,"#D97706","#DC2626")) & ";'>" & FORMAT(_o4v,"0.0%") & "</b></div>" &
        "<div style='background:#E2E8F0;height:13px;border-radius:6px;overflow:hidden;'><div style='background:#7C3AED;width:" & _o4 & "%;height:100%;'></div></div>" &
      "</div>" &
      "<div style='background:#0F172A;color:#FFF;border-radius:8px;padding:7px 10px;display:flex;justify-content:space-between;align-items:center;'>" &
        "<span style='font-size:11.5px;font-weight:800;'>🏆 OKR SCORE GLOBAL</span>" &
        "<span style='font-size:15px;font-weight:900;color:#FACC15;'>" & FORMAT(_okr,"0.0%") & "</span>" &
      "</div>" &
    "</div>" &
  "</div>" &
"</div>" """,
        folder="08. Visuales HTML y SVG",
    )

    # 5. Página 06: HTML_Geo_Mapa_SVG_Cruces — ETIQUETAS CON % PARTICIPACIÓN (NO NOMBRE DE PROVINCIA)
    content = replace_or_insert_measure(
        content,
        "HTML_Geo_Mapa_SVG_Cruces",
        """VAR _totV = MAX(1, [Ventas Netas])
VAR _maxProvV = MAX(1, MAXX(ALLSELECTED(Dim_Geografia_RD[Provincia]), [Ventas Netas]))
VAR _dots =
    CONCATENATEX(
        FILTER(
            ADDCOLUMNS(
                VALUES(Dim_Geografia_RD[Provincia]),
                "_v", [Ventas Netas],
                "_lat", COALESCE(CALCULATE(AVERAGE(Dim_Geografia_RD[Latitud_Centro])), 18.7),
                "_lon", COALESCE(CALCULATE(AVERAGE(Dim_Geografia_RD[Longitud_Centro])), -70.1),
                "_cp", [% Cumplimiento Meta]
            ),
            [_v] > 0
        ),
        VAR _cx = INT(ROUND(MAX(22, MIN(398, (([_lon] - (-72.05)) / 3.80) * 376 + 22)), 0))
        VAR _cy = INT(ROUND(MAX(22, MIN(244, ((20.05 - [_lat]) / 2.55) * 222 + 18)), 0))
        VAR _r = INT(ROUND(6 + SQRT(DIVIDE([_v], _maxProvV, 0)) * 18, 0))
        VAR _pct = DIVIDE([_v], _totV, 0)
        VAR _col = IF([_cp] >= 1.00, "#10B981", IF([_cp] >= 0.94, "#2563EB", IF([_cp] >= 0.88, "#F59E0B", "#EF4444")))
        VAR _showPct = _pct >= 0.025
        VAR _lblTxt = FORMAT(_pct, "0.0%")
        RETURN
            "<circle cx='" & _cx & "' cy='" & _cy & "' r='" & _r & "' fill='" & _col & "' fill-opacity='0.85' stroke='#0F172A' stroke-width='1.5'/>" &
            IF(_showPct,
                "<rect x='" & (_cx - 17) & "' y='" & (_cy - _r - 14) & "' width='34' height='13' rx='3' fill='#FFFFFF' fill-opacity='0.92' stroke='#0F172A' stroke-width='0.8'/>" &
                "<text x='" & _cx & "' y='" & (_cy - _r - 4) & "' text-anchor='middle' font-size='9' font-weight='900' fill='#0F172A'>" & _lblTxt & "</text>",
                ""
            ),
        ""
    )
VAR _top3 =
    CONCATENATEX(
        TOPN(3, FILTER(ADDCOLUMNS(VALUES(Dim_Geografia_RD[Provincia]), "_v", [Ventas Netas]), [_v] > 0), [_v], DESC),
        "<b>" & Dim_Geografia_RD[Provincia] & "</b> (" & FORMAT(DIVIDE([_v], _totV, 0), "0.0%") & ")",
        " &nbsp;·&nbsp; ",
        [_v], DESC
    )
VAR _regRows =
    CONCATENATEX(
        ADDCOLUMNS(
            VALUES(Dim_Geografia_RD[Macro_Region]),
            "_v", [Ventas Netas],
            "_mg", [% Margen],
            "_ot", [% OTIF Entregas],
            "_cp", [% Cumplimiento Meta]
        ),
        VAR _pct = DIVIDE([_v], _totV, 0) * 100
        VAR _c = IF([_cp] >= 1.00, "#059669", IF([_cp] >= 0.92, "#2563EB", "#D97706"))
        RETURN
        "<div style='padding:8px 10px;background:#F8FAFC;border:1.5px solid #E2E8F0;border-left:5px solid " & _c & ";border-radius:8px;flex:1;display:flex;flex-direction:column;justify-content:center;'>" &
          "<div style='display:flex;justify-content:space-between;font-size:12.5px;font-weight:900;color:#0F172A;'><span>🗺️ " & Dim_Geografia_RD[Macro_Region] & "</span><span>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M <span style='color:" & _c & ";'>(" & FORMAT(_pct,"0.0") & "%)</span></span></div>" &
          "<div style='background:#E2E8F0;height:8px;border-radius:5px;overflow:hidden;margin:5px 0;'><div style='background:" & _c & ";width:" & INT(ROUND(MIN(100,_pct),0)) & "%;height:100%;'></div></div>" &
          "<div style='display:flex;justify-content:space-between;font-size:11px;color:#334155;font-weight:800;'><span>🎯 Meta: " & FORMAT([_cp],"0.0%") & "</span><span>📊 Margen: " & FORMAT([_mg],"0.0%") & "</span><span>🚛 OTIF: " & FORMAT([_ot],"0.0%") & "</span></div>" &
        "</div>",
        "",
        [_v], DESC
    )
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px 14px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:6px;margin-bottom:8px;flex-shrink:0;'>" &
    "<span style='font-size:13.5px;font-weight:900;color:#0F172A;'>🧭 RADAR % PARTICIPACIÓN POR PROVINCIA RD &amp; CRUCE REGIONAL</span>" &
    "<span style='font-size:10.5px;font-weight:800;color:#334155;'>🟢 &ge;100% · 🔵 94-99% · 🟡 88-93% · 🔴 &lt;88%</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1.12fr 0.88fr;gap:12px;flex:1;min-height:0;'>" &
    "<div style='background:linear-gradient(180deg,#E0F2FE 0%,#F0F9FF 100%);border:1.5px solid #7DD3FC;border-radius:10px;padding:6px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<svg viewBox='0 0 420 264' preserveAspectRatio='xMidYMid meet' style='width:100%;flex:1;min-height:0;display:block;'>" &
        "<path d='M 45,148 L 62,102 L 105,64 L 185,48 L 265,62 L 325,88 L 386,125 L 395,152 L 352,175 L 285,172 L 222,192 L 170,224 L 138,246 L 116,222 L 96,184 L 48,170 Z' fill='#FFFFFF' stroke='#0284C7' stroke-width='2.2' stroke-linejoin='round'/>" &
        "<text x='210' y='15' text-anchor='middle' font-size='9.5' font-weight='900' fill='#0369A1'>ETIQUETAS = % PARTICIPACIÓN EN VENTAS · COLOR = META</text>" &
        _dots &
      "</svg>" &
      "<div style='font-size:10px;color:#0F172A;background:#FFFFFF;border:1px solid #BAE6FD;border-radius:6px;padding:4px 8px;text-align:center;'>🏆 Top 3: " & _top3 & "</div>" &
    "</div>" &
    "<div style='display:flex;flex-direction:column;gap:8px;height:100%;'>" &
      _regRows &
    "</div>" &
  "</div>" &
"</div>" """,
        folder="09. Geo-Mapas, Clusters, Cuadrante y Narrativa",
    )

    with open(MEDIDAS_TMDL, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print("[OK] Medidas DAX de Páginas 04 y 06 actualizadas.")


def update_page04_visual_padding():
    """Quita padding sobrante a los 4 visuales HTML de page_04_finanzas_ml sin alterar sus posiciones."""
    for vname in ["p4_kpi_board", "p4_insight", "p4_ml_cluster_svg", "p4_okr_pnl_svg"]:
        vpath = os.path.join(PAGES_DIR, "page_04_finanzas_ml", "visuals", vname, "visual.json")
        if not os.path.isfile(vpath):
            continue
        with open(vpath, "r", encoding="utf-8") as f:
            vj = json.load(f)
        vco = vj.setdefault("visual", {}).setdefault("visualContainerObjects", {})
        vco["padding"] = [{
            "properties": {
                "top": _lit("0D"),
                "bottom": _lit("0D"),
                "left": _lit("0D"),
                "right": _lit("0D"),
            }
        }]
        with open(vpath, "w", encoding="utf-8") as f:
            json.dump(vj, f, indent=2, ensure_ascii=False)
    print("[OK] Padding 0D aplicado en los 4 visuales HTML de page_04_finanzas_ml.")


def update_page06_visuals():
    # 1. Quirúrgico en p6_map_rd (Azure Maps): quitar etiquetas de nombre de provincia + usar % Participacion Ventas en tooltip/etiqueta limpia
    map_path = os.path.join(PAGES_DIR, "page_06_geomapas", "visuals", "p6_map_rd", "visual.json")
    with open(map_path, "r", encoding="utf-8") as f:
        mj = json.load(f)
    objs = mj.setdefault("visual", {}).setdefault("objects", {})
    objs["categoryLabels"] = [{"properties": {"show": _lit("false")}}]
    # Mostrar tamaño por % Participacion Ventas (equivalente proporcional a Ventas Netas pero expresado en %!)
    qs = mj["visual"]["query"]["queryState"]
    qs["Size"] = {"projections": [_meas_proj("% Participacion Ventas", "% Participación")]}
    # Actualizar filterConfig para incluir % Participacion Ventas
    projs_all = []
    for role_data in qs.values():
        projs_all.extend(role_data.get("projections", []))
    mj["filterConfig"] = _build_filter_config("p6_map_rd", projs_all)
    vco = mj["visual"]["visualContainerObjects"]
    vco["title"][0]["properties"]["text"] = _lit("'🗺️ Mapa RD: % Participación en Ventas por Provincia (32 GPS)'")
    vco["subTitle"][0]["properties"]["text"] = _lit("'Burbuja proporcional al % de participación · Clic filtra todo · Hover → Briefing 360°'")
    with open(map_path, "w", encoding="utf-8") as f:
        json.dump(mj, f, indent=2, ensure_ascii=False)
    print("[OK] p6_map_rd actualizado (sin etiquetas de nombre, Size = % Participacion Ventas).")

    # 2. Reemplazar p6_scatter_geo por Gráfico Combinado Ejecutivo (Columnas Ventas + Línea % OTIF por Macro-Región)
    combo_path = os.path.join(PAGES_DIR, "page_06_geomapas", "visuals", "p6_scatter_geo", "visual.json")
    with open(combo_path, "r", encoding="utf-8") as f:
        old_pos = json.load(f)["position"]

    cat_p = _col_proj("Dim_Geografia_RD", "Macro_Region", "🗺️ Macro-Región")
    col_p = _meas_proj("Ventas Netas", "💰 Ventas Netas")
    lin_p = _meas_proj("% OTIF Entregas", "🚛 % OTIF Entregas")

    combo_visual = {
        "$schema": SCHEMA_VISUAL,
        "name": "p6_scatter_geo",
        "position": old_pos,
        "visual": {
            "visualType": "lineClusteredColumnComboChart",
            "query": {
                "queryState": {
                    "Category": {"projections": [cat_p]},
                    "Y": {"projections": [col_p]},
                    "Y2": {"projections": [lin_p]},
                }
            },
            "objects": {
                "legend": [{
                    "properties": {
                        "show": _lit("true"),
                        "position": _lit("'Top'"),
                        "fontSize": _lit("9.5D"),
                        "showTitle": _lit("false"),
                    }
                }],
                "labels": [{
                    "properties": {
                        "show": _lit("true"),
                        "fontSize": _lit("9.5D"),
                        "bold": _lit("true"),
                        "color": _color("#0F172A"),
                        "enableBackground": _lit("false"),
                    }
                }],
                "lineStyles": [{
                    "properties": {
                        "strokeWidth": _lit("3.5D"),
                        "showMarker": _lit("true"),
                        "markerSize": _lit("6D"),
                    }
                }],
                "categoryAxis": [{
                    "properties": {
                        "showAxisTitle": _lit("false"),
                        "fontSize": _lit("9.5D"),
                        "bold": _lit("true"),
                        "labelColor": _color("#0F172A"),
                    }
                }],
                "valueAxis": [{
                    "properties": {
                        "showAxisTitle": _lit("true"),
                        "titleText": _lit("'Ventas Netas (RD$)'"),
                        "fontSize": _lit("9D"),
                        "labelColor": _color("#475569"),
                        "gridlineShow": _lit("true"),
                        "gridlineColor": _color("#F1F5F9"),
                    }
                }],
                "y2Axis": [{
                    "properties": {
                        "show": _lit("true"),
                        "showAxisTitle": _lit("true"),
                        "titleText": _lit("'% OTIF Entregas'"),
                        "fontSize": _lit("9D"),
                        "labelColor": _color("#059669"),
                    }
                }],
            },
            "visualContainerObjects": {
                "title": [{
                    "properties": {
                        "show": _lit("true"),
                        "text": _lit("'🚛 Decisión Logística: Ventas (Barras) vs % OTIF (Línea) por Región'"),
                        "fontSize": _lit("11.5D"),
                        "bold": _lit("true"),
                        "fontColor": _color("#0F172A"),
                    }
                }],
                "subTitle": [{
                    "properties": {
                        "show": _lit("true"),
                        "text": _lit("'Detecta en 3s regiones de alto volumen con brecha OTIF · Clic filtra Mapa & Matriz'"),
                        "fontSize": _lit("8.5D"),
                        "fontColor": _color("#475569"),
                    }
                }],
                "padding": [{
                    "properties": {
                        "top": _lit("8D"), "bottom": _lit("8D"), "left": _lit("10D"), "right": _lit("10D"),
                    }
                }],
                "background": [{"properties": {"show": _lit("true"), "color": _color("#FFFFFF"), "transparency": _lit("0D")}}],
                "border": [{"properties": {"show": _lit("true"), "color": _color("#CBD5E1"), "radius": _lit("10D")}}],
                "dropShadow": [{
                    "properties": {
                        "show": _lit("true"), "color": _color("#0F172A"), "transparency": _lit("92D"),
                        "position": _lit("'Outer'"), "preset": _lit("'BottomRight'"),
                    }
                }],
                "visualTooltip": [{
                    "properties": {
                        "show": _lit("true"), "type": _lit("'ReportPage'"), "section": _lit("'tooltip_resumen_ejecutivo'"),
                    }
                }],
            },
        },
        "filterConfig": _build_filter_config("p6_scatter_geo", [cat_p, col_p, lin_p]),
    }
    with open(combo_path, "w", encoding="utf-8") as f:
        json.dump(combo_visual, f, indent=2, ensure_ascii=False)
    print("[OK] p6_scatter_geo reemplazado por Combo Ejecutivo (Barras Ventas + Línea % OTIF por Región).")

    # 3. Enriquecer p6_tbl_geo_cruces con % Participacion Ventas y % Costo Logistico s/Venta
    tbl_path = os.path.join(PAGES_DIR, "page_06_geomapas", "visuals", "p6_tbl_geo_cruces", "visual.json")
    with open(tbl_path, "r", encoding="utf-8") as f:
        tj = json.load(f)
    new_projs = [
        _col_proj("Dim_Geografia_RD", "Provincia", "📍 Provincia"),
        _col_proj("Dim_Geografia_RD", "Macro_Region", "🗺️ Región"),
        _meas_proj("% Participacion Ventas", "📊 Part.%"),
        _meas_proj("Ventas Netas", "💰 Ventas"),
        _meas_proj("% Cumplimiento Meta", "🎯 Meta %"),
        _meas_proj("% OTIF Entregas", "✅ OTIF"),
        _meas_proj("% Costo Logistico s/Venta", "⛽ Flete%"),
        _meas_proj("Semaforo Meta", "🚦 Estado"),
    ]
    tj["visual"]["query"]["queryState"]["Values"]["projections"] = new_projs
    tj["filterConfig"] = _build_filter_config("p6_tbl_geo_cruces", new_projs)
    with open(tbl_path, "w", encoding="utf-8") as f:
        json.dump(tj, f, indent=2, ensure_ascii=False)
    print("[OK] p6_tbl_geo_cruces enriquecida con % Participación y % Flete.")


if __name__ == "__main__":
    update_measures()
    update_page04_visual_padding()
    update_page06_visuals()
