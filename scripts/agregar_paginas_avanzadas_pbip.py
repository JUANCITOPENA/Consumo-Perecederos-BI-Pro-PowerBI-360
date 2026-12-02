# -*- coding: utf-8 -*-
"""
===============================================================================
INYECCIÓN QUIRÚRGICA v2.0 (FULL-BLEED UX + FIX MAPA + TOOLTIPS HD GRANDES)
===============================================================================
Preserva al 100% las 5 páginas existentes (page_01..page_05) y sus ajustes
manuales.

Mejoras v2.0:
  1. Fix definitivo Mapa RD (p6_map_rd): usa Category(Provincia) +
     Y(Avg Latitud_Centro) + X(Avg Longitud_Centro) + Size(Ventas Netas)
     SIN Series -> erradica DataViewMappingError_LocationAndLatLongGroup.
  2. HTML Content 100% Full-Bleed (position:fixed;inset:0;width:100%;height:100%)
     eliminando por completo márgenes/vacíos del iframe interno de Power BI.
  3. Tipografías y valores ampliados (+25% a +35%) para lectura inmediata en
     1920x1080 en KPIs, Insights, Radar Geo-GPS SVG, Heatmap, Clusters,
     Cuadrante 4 Partes de Vendedores (fotos 38px + barras de meta) y Tooltips.
  4. UX Interactiva mejorada: barras horizontales de botones clicables (Tile
     Slicers) directo sobre el lienzo en Páginas 06, 07 y 08 para filtrar en
     vivo con 1 clic todos los paneles HTML y gráficos nativos.
  5. Upgrade visual Full-Bleed en el Tooltip Resumen Ejecutivo (780x560) y en
     los 4 Tooltips HD existentes (Vendedor, Chofer, Producto, Cliente).
===============================================================================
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
MODEL_DIR = os.path.join(BASE_DIR, "ERP_CRM_Consumo_RD_360.SemanticModel", "definition")
MEDIDAS_TMDL = os.path.join(MODEL_DIR, "tables", "_Medidas.tmdl")
PAGES_DIR = os.path.join(BASE_DIR, "ERP_CRM_Consumo_RD_360.Report", "definition", "pages")
PAGES_JSON = os.path.join(PAGES_DIR, "pages.json")

SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.12.0/schema.json"
SCHEMA_PAGE = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json"
SCHEMA_PAGES = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.1.0/schema.json"
HTML_VISUAL_TYPE = "htmlContent443BE3AD55E043BF878BED274D3A6855"

FOLDER_ADV = "09. Geo-Mapas, Clusters, Cuadrante y Narrativa"
ADV_MEASURE_NAMES = [
    "Provincias Activas", "Clientes Activos", "Distancia Media CEDIS (Km)",
    "Dias Mora Promedio", "Cluster Pago-Venta Cliente", "Cuadrante Vendedor",
    "HTML_Sidebar_Tooltip_Card", "HTML_KPI_GeoMapas_1x6", "HTML_Insight_GeoMapas",
    "HTML_Geo_Mapa_SVG_Cruces", "HTML_KPI_Analitica_Avanzada_1x6", "HTML_Insight_Analitica_Clusters",
    "HTML_Heatmap_Region_Categoria", "HTML_Clusters_Ventas_Pagos", "HTML_KPI_Cuadrante_Vendedores_1x6",
    "HTML_Insight_Cuadrante_Vendedores", "HTML_Cuadrante_Vendedores_4Partes", "HTML_Tooltip_Resumen_Ejecutivo",
]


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


def _agg_proj(entity: str, prop: str, func: int = 1, display_name: str = None) -> dict:
    """Proyección con agregación estándar PBIR (Function: 0=Sum, 1=Average, 3=Min, 4=Max)."""
    fname = {0: "Sum", 1: "Avg", 3: "Min", 4: "Max"}.get(func, "Avg")
    p = {
        "field": {
            "Aggregation": {
                "Expression": {
                    "Column": {
                        "Expression": {"SourceRef": {"Entity": entity}},
                        "Property": prop,
                    }
                },
                "Function": func,
            }
        },
        "queryRef": f"{fname}({entity}.{prop})",
        "nativeQueryRef": f"Promedio de {prop}" if func == 1 else prop,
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
    filters = []
    seen = set()
    for pr in projections:
        qr = pr["queryRef"]
        if qr in seen:
            continue
        seen.add(qr)
        fld = pr["field"]
        ftype = "Categorical" if "Column" in fld else "Advanced"
        filters.append({
            "name": _fid(f"{visual_name}:{qr}"),
            "field": fld,
            "type": ftype,
        })
    return {"filters": filters}


def _card_container(title: str = None, subtitle: str = None, tooltip_page: str = None, border: bool = True) -> dict:
    vco = {}
    if title:
        vco["title"] = [{
            "properties": {
                "show": _lit("true"),
                "text": _lit(f"'{title}'"),
                "fontSize": _lit("11.5D"),
                "bold": _lit("true"),
                "fontColor": _color("#0F172A"),
            }
        }]
    else:
        vco["title"] = [{"properties": {"show": _lit("false")}}]

    if subtitle:
        vco["subTitle"] = [{
            "properties": {
                "show": _lit("true"),
                "text": _lit(f"'{subtitle}'"),
                "fontSize": _lit("8.5D"),
                "fontColor": _color("#475569"),
            }
        }]

    vco["padding"] = [{
        "properties": {
            "top": _lit("8D"),
            "bottom": _lit("8D"),
            "left": _lit("10D"),
            "right": _lit("10D"),
        }
    }]
    vco["background"] = [{"properties": {"show": _lit("true"), "color": _color("#FFFFFF"), "transparency": _lit("0D")}}]
    if border:
        vco["border"] = [{"properties": {"show": _lit("true"), "color": _color("#CBD5E1"), "radius": _lit("10D")}}]
        vco["dropShadow"] = [{
            "properties": {
                "show": _lit("true"),
                "color": _color("#0F172A"),
                "transparency": _lit("92D"),
                "position": _lit("'Outer'"),
                "preset": _lit("'BottomRight'"),
            }
        }]
    else:
        vco["border"] = [{"properties": {"show": _lit("false")}}]

    if tooltip_page:
        vco["visualTooltip"] = [{
            "properties": {
                "show": _lit("true"),
                "type": _lit("'ReportPage'"),
                "section": _lit(f"'{tooltip_page}'"),
            }
        }]
    return vco


def make_html_visual(name: str, x: float, y: float, w: float, h: float, z: int, measure_name: str,
                     transparent: bool = True, tooltip_page: str = None) -> dict:
    vco = {
        "title": [{"properties": {"show": _lit("false")}}],
        "background": [{"properties": {"show": _lit("false" if transparent else "true")}}],
        "border": [{"properties": {"show": _lit("false")}}],
        "padding": [{
            "properties": {
                "top": _lit("0D"),
                "bottom": _lit("0D"),
                "left": _lit("0D"),
                "right": _lit("0D"),
            }
        }],
    }
    if tooltip_page:
        vco["visualTooltip"] = [{
            "properties": {
                "show": _lit("true"),
                "type": _lit("'ReportPage'"),
                "section": _lit(f"'{tooltip_page}'"),
            }
        }]
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": HTML_VISUAL_TYPE,
            "query": {"queryState": {"content": {"projections": [_meas_proj(measure_name)]}}},
            "objects": {"compatibility": [{"properties": {"legacyRendering": _lit("false")}}]},
            "visualContainerObjects": vco,
        },
    }


def make_nav_vertical_8(name: str, x: float, y: float, w: float, h: float, z: int) -> dict:
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": "pageNavigator",
            "objects": {
                "pages": [{"properties": {"showHiddenPages": _lit("false"), "showTooltipPages": _lit("false")}}],
                "layout": [{"properties": {"orientation": _lit("1D"), "cellPadding": _lit("5D")}}],
                "shape": [{"properties": {"tileShape": _lit("'roundedRectangle'"), "roundEdge": _lit("8D")}}],
                "text": [
                    {
                        "properties": {
                            "fontColor": _color("#0F172A"),
                            "fontSize": _lit("9.5D"),
                            "bold": _lit("true"),
                            "horizontalAlignment": _lit("'left'"),
                            "leftMargin": _lit("8D"),
                        },
                        "selector": {"id": "default"},
                    },
                    {
                        "properties": {
                            "fontColor": _color("#FFFFFF"),
                            "fontSize": _lit("9.5D"),
                            "bold": _lit("true"),
                            "horizontalAlignment": _lit("'left'"),
                            "leftMargin": _lit("8D"),
                        },
                        "selector": {"id": "selected"},
                    },
                ],
                "fill": [
                    {"properties": {"fillColor": _color("#F8FAFC"), "transparency": _lit("0D")}, "selector": {"id": "default"}},
                    {"properties": {"fillColor": _color("#EFF6FF"), "transparency": _lit("0D")}, "selector": {"id": "hover"}},
                    {"properties": {"fillColor": _color("#1E3A8A"), "transparency": _lit("0D")}, "selector": {"id": "selected"}},
                ],
                "outline": [
                    {"properties": {"lineColor": _color("#E2E8F0"), "weight": _lit("1D")}, "selector": {"id": "default"}},
                    {"properties": {"lineColor": _color("#1E3A8A"), "weight": _lit("2D")}, "selector": {"id": "selected"}},
                ],
            },
            "visualContainerObjects": {
                "title": [{"properties": {"show": _lit("true"), "text": _lit("'🧭 NAVEGACIÓN (8 PÁGS)'"), "fontSize": _lit("9.5D"), "bold": _lit("true"), "fontColor": _color("#334155")}}],
                "padding": [{"properties": {"top": _lit("8D"), "bottom": _lit("8D"), "left": _lit("8D"), "right": _lit("8D")}}],
                "background": [{"properties": {"show": _lit("true"), "color": _color("#FFFFFF")}}],
                "border": [{"properties": {"show": _lit("true"), "color": _color("#CBD5E1"), "radius": _lit("10D")}}],
                "dropShadow": [{"properties": {"show": _lit("true"), "color": _color("#0F172A"), "transparency": _lit("92D")}}],
            },
        },
    }


def make_slicer_dropdown(name: str, x: float, y: float, w: float, h: float, z: int, entity: str, col: str, label: str) -> dict:
    pr = _col_proj(entity, col)
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": "slicer",
            "query": {"queryState": {"Values": {"projections": [pr]}}},
            "objects": {
                "data": [{"properties": {"mode": _lit("'Dropdown'")}}],
                "header": [{
                    "properties": {
                        "show": _lit("true"),
                        "text": _lit(f"'{label}'"),
                        "fontColor": _color("#1E293B"),
                        "textSize": _lit("9.5D"),
                        "bold": _lit("true"),
                    }
                }],
                "items": [{"properties": {"fontColor": _color("#0F172A"), "textSize": _lit("10D")}}],
            },
            "visualContainerObjects": {
                "title": [{"properties": {"show": _lit("false")}}],
                "padding": [{"properties": {"top": _lit("5D"), "bottom": _lit("5D"), "left": _lit("9D"), "right": _lit("9D")}}],
                "background": [{"properties": {"show": _lit("true"), "color": _color("#FFFFFF")}}],
                "border": [{"properties": {"show": _lit("true"), "color": _color("#CBD5E1"), "radius": _lit("10D")}}],
            },
        },
        "filterConfig": _build_filter_config(name, [pr]),
    }


def make_slicer_tiles(name: str, x: float, y: float, w: float, h: float, z: int, entity: str, col: str) -> dict:
    """Barra de botones interactivos horizontales (1 clic) sobre el lienzo para UX rápida."""
    pr = _col_proj(entity, col)
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": "slicer",
            "query": {"queryState": {"Values": {"projections": [pr]}}},
            "objects": {
                "data": [{"properties": {"mode": _lit("'Basic'")}}],
                "general": [{"properties": {"orientation": _lit("1D")}}],
                "header": [{"properties": {"show": _lit("false")}}],
                "items": [{
                    "properties": {
                        "fontColor": _color("#0F172A"),
                        "background": _color("#F8FAFC"),
                        "textSize": _lit("9.5D"),
                        "bold": _lit("true"),
                        "outline": _lit("'Frame'"),
                        "outlineColor": _color("#CBD5E1"),
                        "outlineWeight": _lit("1D"),
                        "padding": _lit("3D"),
                    }
                }],
            },
            "visualContainerObjects": {
                "title": [{"properties": {"show": _lit("false")}}],
                "padding": [{"properties": {"top": _lit("2D"), "bottom": _lit("2D"), "left": _lit("6D"), "right": _lit("6D")}}],
                "background": [{"properties": {"show": _lit("true"), "color": _color("#FFFFFF"), "transparency": _lit("0D")}}],
                "border": [{"properties": {"show": _lit("true"), "color": _color("#CBD5E1"), "radius": _lit("8D")}}],
            },
        },
        "filterConfig": _build_filter_config(name, [pr]),
    }


def make_sidebar_8(slicers_spec: list) -> list:
    vis = [
        make_html_visual("sb_brand", 12, 12, 228, 102, 500, "HTML_Sidebar_Brand", transparent=True),
        make_nav_vertical_8("sb_nav_vertical", 12, 122, 228, 434, 501),
    ]
    y_cur = 564
    for idx, (s_id, ent, col, lbl) in enumerate(slicers_spec[:4]):
        vis.append(make_slicer_dropdown(s_id, 12, y_cur, 228, 66, 510 + idx, ent, col, lbl))
        y_cur += 74
    vis.append(
        make_html_visual("sb_tt_trigger", 12, 868, 228, 200, 520, "HTML_Sidebar_Tooltip_Card",
                         transparent=True, tooltip_page="tooltip_resumen_ejecutivo")
    )
    return vis


def make_map_visual(name: str, x: float, y: float, w: float, h: float, z: int,
                    cat_entity: str, cat_col: str, lat_col: str, lon_col: str, size_measure: str,
                    title: str, subtitle: str = None, tooltip_page: str = None) -> dict:
    """
    Mapa nativo Power BI 100% libre de DataViewMappingError_LocationAndLatLongGroup:
    Usa Category (Provincia) + Y (Avg Latitud) + X (Avg Longitud) + Size (Ventas), SIN Series.
    """
    c_proj = _col_proj(cat_entity, cat_col)
    lat_proj = _agg_proj(cat_entity, lat_col, func=1)
    lon_proj = _agg_proj(cat_entity, lon_col, func=1)
    sz_proj = _meas_proj(size_measure)
    qs = {
        "Category": {"projections": [c_proj]},
        "Y": {"projections": [lat_proj]},
        "X": {"projections": [lon_proj]},
        "Size": {"projections": [sz_proj]},
    }
    objs = {
        "mapControls": [{"properties": {"autoZoom": _lit("true"), "showZoomButtons": _lit("true")}}],
        "bubbles": [{"properties": {"bubbleSize": _lit("14D")}}],
        "dataPoint": [{"properties": {"fill": _color("#1E3A8A")}}],
        "categoryLabels": [{"properties": {"show": _lit("true"), "fontSize": _lit("9D"), "color": _color("#0F172A")}}],
    }
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": "map",
            "query": {"queryState": qs},
            "objects": objs,
            "visualContainerObjects": _card_container(title=title, subtitle=subtitle, tooltip_page=tooltip_page),
        },
        "filterConfig": _build_filter_config(name, [c_proj, lat_proj, lon_proj, sz_proj]),
    }


def make_scatter_visual(name: str, x: float, y: float, w: float, h: float, z: int,
                        cat_entity: str, cat_col: str, series_entity: str, series_col: str,
                        x_measure: str, y_measure: str, size_measure: str,
                        title: str, subtitle: str = None, tooltip_page: str = None) -> dict:
    c_proj = _col_proj(cat_entity, cat_col)
    s_proj = _col_proj(series_entity, series_col)
    x_proj = _meas_proj(x_measure)
    y_proj = _meas_proj(y_measure)
    sz_proj = _meas_proj(size_measure)
    qs = {
        "Category": {"projections": [c_proj]},
        "Series": {"projections": [s_proj]},
        "X": {"projections": [x_proj]},
        "Y": {"projections": [y_proj]},
        "Size": {"projections": [sz_proj]},
    }
    objs = {
        "legend": [{"properties": {"show": _lit("true"), "position": _lit("'Top'"), "fontSize": _lit("9D"), "showTitle": _lit("false")}}],
        "categoryLabels": [{"properties": {"show": _lit("true"), "fontSize": _lit("8.5D"), "color": _color("#0F172A")}}],
        "categoryAxis": [{"properties": {"showAxisTitle": _lit("true"), "fontSize": _lit("9D"), "labelColor": _color("#334155")}}],
        "valueAxis": [{"properties": {"showAxisTitle": _lit("true"), "fontSize": _lit("9D"), "labelColor": _color("#334155"), "gridlineShow": _lit("true"), "gridlineColor": _color("#F1F5F9")}}],
    }
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": "scatterChart",
            "query": {"queryState": qs},
            "objects": objs,
            "visualContainerObjects": _card_container(title=title, subtitle=subtitle, tooltip_page=tooltip_page),
        },
        "filterConfig": _build_filter_config(name, [c_proj, s_proj, x_proj, y_proj, sz_proj]),
    }


def make_chart(name: str, vtype: str, x: float, y: float, w: float, h: float, z: int,
               cat_entity: str, cat_col: str, measures: list, title: str,
               subtitle: str = None, tooltip_page: str = None,
               show_labels: bool = True, legend_show: bool = True) -> dict:
    c_proj = _col_proj(cat_entity, cat_col)
    y_projs = [_meas_proj(m) for m in measures]
    qs = {"Category": {"projections": [c_proj]}, "Y": {"projections": y_projs}}
    objs = {
        "labels": [{"properties": {"show": _lit("true" if show_labels else "false"), "fontSize": _lit("9D"), "color": _color("#0F172A"), "enableBackground": _lit("false")}}],
        "legend": [{"properties": {"show": _lit("true" if (legend_show and len(measures) > 1) else "false"), "position": _lit("'Top'"), "fontSize": _lit("9D"), "showTitle": _lit("false")}}],
        "categoryAxis": [{"properties": {"showAxisTitle": _lit("false"), "fontSize": _lit("9D"), "labelColor": _color("#334155")}}],
        "valueAxis": [{"properties": {"showAxisTitle": _lit("false"), "fontSize": _lit("9D"), "labelColor": _color("#475569"), "gridlineShow": _lit("true"), "gridlineColor": _color("#F1F5F9")}}],
    }
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": vtype,
            "query": {"queryState": qs},
            "objects": objs,
            "visualContainerObjects": _card_container(title=title, subtitle=subtitle, tooltip_page=tooltip_page),
        },
        "filterConfig": _build_filter_config(name, [c_proj] + y_projs),
    }


def make_table(name: str, x: float, y: float, w: float, h: float, z: int,
               projections: list, title: str, subtitle: str = None, tooltip_page: str = None) -> dict:
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": "tableEx",
            "query": {"queryState": {"Values": {"projections": projections}}},
            "objects": {
                "columnHeaders": [{
                    "properties": {
                        "fontColor": _color("#FFFFFF"),
                        "backColor": _color("#0F172A"),
                        "fontSize": _lit("9.5D"),
                        "bold": _lit("true"),
                        "wordWrap": _lit("true"),
                        "autoSizeColumnWidth": _lit("true"),
                    }
                }],
                "values": [{
                    "properties": {
                        "fontColorPrimary": _color("#0F172A"),
                        "backColorPrimary": _color("#FFFFFF"),
                        "fontColorSecondary": _color("#0F172A"),
                        "backColorSecondary": _color("#F8FAFC"),
                        "fontSize": _lit("9.5D"),
                        "wordWrap": _lit("false"),
                    }
                }],
                "total": [{
                    "properties": {
                        "totals": _lit("true"),
                        "fontColor": _color("#0F172A"),
                        "backColor": _color("#EFF6FF"),
                        "fontSize": _lit("9.5D"),
                        "bold": _lit("true"),
                    }
                }],
                "grid": [{
                    "properties": {
                        "gridHorizontal": _lit("true"),
                        "gridHorizontalColor": _color("#E2E8F0"),
                        "gridHorizontalWeight": _lit("1D"),
                        "gridVertical": _lit("false"),
                        "outlineColor": _color("#CBD5E1"),
                        "outlineWeight": _lit("1D"),
                        "rowPadding": _lit("7D"),
                        "imageHeight": _lit("32D"),
                    }
                }],
            },
            "visualContainerObjects": _card_container(title=title, subtitle=subtitle, tooltip_page=tooltip_page),
        },
        "filterConfig": _build_filter_config(name, projections),
    }


def fmt_measure(name: str, expr: str, fmt: str = None, folder: str = FOLDER_ADV) -> str:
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
    block += f"\t\tlineageTag: {uuid.uuid4()}\n"
    return block


def build_new_dax_measures() -> str:
    """Construye todas las nuevas medidas DAX en modo FULL-BLEED (position:fixed;inset:0) + Tipografía Grande."""
    blocks = []

    # ---------- 1. MEDIDAS ESCALARES NUEVAS ----------
    blocks.append(fmt_measure(
        "Provincias Activas",
        "COALESCE(CALCULATE(DISTINCTCOUNT(Dim_Geografia_RD[Codigo_Provincia]), Fact_Ventas), 0)",
        "#,##0"
    ))
    blocks.append(fmt_measure(
        "Clientes Activos",
        "COALESCE(DISTINCTCOUNT(Fact_Ventas[Codigo_Cliente]), 0)",
        "#,##0"
    ))
    blocks.append(fmt_measure(
        "Distancia Media CEDIS (Km)",
        "COALESCE(AVERAGE(Dim_Geografia_RD[Distancia_CEDIS_Km]), 0)",
        "#,##0.0"
    ))
    blocks.append(fmt_measure(
        "Dias Mora Promedio",
        "COALESCE(AVERAGE(Fact_Gestion_Cobros[Dias_Mora]), 0)",
        "#,##0.0"
    ))
    blocks.append(fmt_measure(
        "Cluster Pago-Venta Cliente",
        """VAR _v = [Ventas Netas]
VAR _rec = [% Recuperacion Cartera]
VAR _mor = [Cartera en Mora]
RETURN
SWITCH(
    TRUE(),
    _v = 0, "⚪ Sin Ventas",
    _v >= 650000 && _rec >= 0.92 && _mor = 0, "🏆 C1: VIP Pago Puntual",
    _v >= 450000 && _rec >= 0.80, "💎 C2: Alto Volumen Crédito",
    _mor > 0 || _rec < 0.80, "⚠️ C3: Riesgo Mora / Pago Lento",
    "🌱 C4: Crecimiento / Oportunidad"
)"""
    ))
    blocks.append(fmt_measure(
        "Cuadrante Vendedor",
        """VAR _cp = [% Cumplimiento Meta]
VAR _mg = [% Margen]
VAR _mgRef = COALESCE(CALCULATE([% Margen], ALLSELECTED(Dim_Vendedores)), 0.27)
RETURN
SWITCH(
    TRUE(),
    [Ventas Netas] = 0, "⚪ Sin Actividad",
    _cp >= 1.00 && _mg >= _mgRef, "🟢 Élite (Meta+ & Margen+)",
    _cp < 1.00 && _mg >= _mgRef, "🟣 Potencial (Margen+ / Meta-)",
    _cp >= 1.00 && _mg < _mgRef, "🟡 Volumen (Meta+ / Margen-)",
    "🔴 Alerta (Meta- & Margen-)"
)"""
    ))

    # ---------- 2. TARJETA GATILLO SIDEBAR (FULL-BLEED, TEXTO GRANDE) ----------
    blocks.append(fmt_measure(
        "HTML_Sidebar_Tooltip_Card",
        """VAR _v = [Ventas Netas]
VAR _cp = [% Cumplimiento Meta]
VAR _col = IF(_cp >= 1.00, "#34D399", IF(_cp >= 0.90, "#FBBF24", "#F87171"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px 14px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:linear-gradient(135deg,#0F172A 0%,#1E3A8A 100%);color:#FFF;border-radius:12px;border:2px solid #000;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'>" &
      "<span style='font-size:11px;font-weight:900;background:#FACC15;color:#0F172A;padding:3px 8px;border-radius:5px;'>📋 BRIEFING 360°</span>" &
      "<span style='font-size:16px;'>✨</span>" &
    "</div>" &
    "<div style='font-size:14px;font-weight:900;margin-top:8px;line-height:1.25;'>Resumen Ejecutivo Narrativo</div>" &
    "<div style='font-size:11px;color:#E2E8F0;margin-top:5px;line-height:1.35;'>Pasa el cursor aquí para ver <b>Top 5 Clientes, Vendedores y Productos</b> en vivo.</div>" &
  "</div>" &
  "<div style='border-top:1px solid rgba(255,255,255,0.25);padding-top:8px;'>" &
    "<div style='display:flex;justify-content:space-between;font-size:12px;'><span>Ventas:</span><b>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</b></div>" &
    "<div style='display:flex;justify-content:space-between;font-size:12px;margin-top:3px;'><span>Meta:</span><b style='color:" & _col & ";'>" & FORMAT(_cp,"0.0%") & "</b></div>" &
  "</div>" &
"</div>" """
    ))

    # ---------- 3. PÁGINA 6: GEO-MAPAS & CRUCES RD (FULL-BLEED + TIPOGRAFÍA GRANDE) ----------
    blocks.append(fmt_measure(
        "HTML_KPI_GeoMapas_1x6",
        """VAR _prov = [Provincias Activas]
VAR _cli = [Clientes Activos]
VAR _v = [Ventas Netas]
VAR _vd = [Var % Ventas YoY]
VAR _vc = IF(_vd >= 0, "#059669", "#DC2626")
VAR _vb = IF(_vd >= 0, "#DCFCE7", "#FEE2E2")
VAR _otif = [% OTIF Entregas]
VAR _otc = IF(_otif >= 0.85, "#059669", IF(_otif >= 0.78, "#D97706", "#DC2626"))
VAR _otb = IF(_otif >= 0.85, "#DCFCE7", IF(_otif >= 0.78, "#FEF3C7", "#FEE2E2"))
VAR _gps = [% Visitas Presenciales GPS]
VAR _gpc = IF(_gps >= 0.75, "#059669", IF(_gps >= 0.65, "#D97706", "#DC2626"))
VAR _gpb = IF(_gps >= 0.75, "#DCFCE7", IF(_gps >= 0.65, "#FEF3C7", "#FEE2E2"))
VAR _km = [Distancia Media CEDIS (Km)]
VAR _fl = [% Costo Logistico s/Venta]
VAR _flc = IF(_fl <= 0.04, "#059669", IF(_fl <= 0.06, "#D97706", "#DC2626"))
VAR _flb = IF(_fl <= 0.04, "#DCFCE7", IF(_fl <= 0.06, "#FEF3C7", "#FEE2E2"))
VAR _rec = [% Recuperacion Cartera]
VAR _rc = IF(_rec >= 0.94, "#059669", IF(_rec >= 0.88, "#D97706", "#DC2626"))
VAR _rb = IF(_rec >= 0.94, "#DCFCE7", IF(_rec >= 0.88, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;'>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #1E3A8A;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Cobertura RD</span><span style='font-size:17px;'>🗺️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_prov,"#,##0") & " / 32 <span style='font-size:13px;font-weight:700;color:#475569;'>Prov</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;font-weight:600;'>Clientes Activos</span><span style='background:#DBEAFE;color:#1E40AF;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_cli,"#,##0") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _vc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Ventas Territorio</span><span style='font-size:17px;'>💰</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Meta: <b>" & FORMAT([% Cumplimiento Meta],"0.0%") & "</b></span><span style='background:" & _vb & ";color:" & _vc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & IF(_vd<0,"▼ ","▲ ") & FORMAT(_vd,"+0.0%;-0.0%;0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _otc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>OTIF Logístico</span><span style='font-size:17px;'>🚛</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_otif,"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Envíos: <b>" & FORMAT([Total Despachos],"#,##0") & "</b></span><span style='background:" & _otb & ";color:" & _otc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>Meta 85%</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _gpc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Presencial GPS</span><span style='font-size:17px;'>🛰️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_gps,"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Desvío Ent.:</span><span style='background:" & _gpb & ";color:" & _gpc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT([Desviacion GPS Entrega (m)],"#,##0") & " m</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _flc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Dist. &amp; Flete CEDIS</span><span style='font-size:17px;'>⛽</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_km,"#,##0") & " <span style='font-size:13px;font-weight:700;color:#475569;'>km prom</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Flete s/Venta:</span><span style='background:" & _flb & ";color:" & _flc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_fl,"0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _rc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Cobro Territorial</span><span style='font-size:17px;'>🏦</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;line-height:1.1;'>" & FORMAT(_rec,"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Mora: <b>" & FORMAT([% Morosidad Cartera],"0.0%") & "</b></span><span style='background:" & _rb & ";color:" & _rc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>Diff 0.00</span></div>" &
  "</div>" &
"</div>" """
    ))

    blocks.append(fmt_measure(
        "HTML_Insight_GeoMapas",
        """VAR _topProv = COALESCE(MAXX(TOPN(1, VALUES(Dim_Geografia_RD[Provincia]), [Ventas Netas], DESC), Dim_Geografia_RD[Provincia]), "N/D")
VAR _topReg = COALESCE(MAXX(TOPN(1, VALUES(Dim_Geografia_RD[Macro_Region]), [Ventas Netas], DESC), Dim_Geografia_RD[Macro_Region]), "N/D")
VAR _bestOtif = COALESCE(MAXX(TOPN(1, FILTER(VALUES(Dim_Geografia_RD[Provincia]), [Total Despachos] > 0), [% OTIF Entregas], DESC), Dim_Geografia_RD[Provincia]), "N/D")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-left:6px solid #0284C7;border-radius:8px;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:#0F172A;'>" &
  "<div><b>🗺️ INTELIGENCIA GEO-TERRITORIAL RD:</b> Región motor: <b style='color:#1E3A8A;'>" & _topReg & "</b> · Plaza #1: <b>📍 " & _topProv & "</b> · Mejor OTIF: <b style='color:#059669;'>🚛 " & _bestOtif & "</b> · Cobertura sobre <b>" & FORMAT([Provincias Activas],"#,##0") & " provincias</b> y <b>" & FORMAT([Clientes Activos],"#,##0") & " clientes GPS</b>.</div>" &
  "<div style='font-size:11.5px;font-weight:800;background:#E0F2FE;color:#0369A1;padding:4px 10px;border-radius:6px;white-space:nowrap;margin-left:12px;'>👆 Clic en Mapa/Botones filtra todo · Hover → Briefing 360°</div>" &
"</div>" """
    ))

    blocks.append(fmt_measure(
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
                "_cp", [% Cumplimiento Meta],
                "_ot", [% OTIF Entregas]
            ),
            [_v] > 0
        ),
        VAR _cx = INT(ROUND(MAX(18, MIN(402, (([_lon] - (-72.05)) / 3.80) * 380 + 18)), 0))
        VAR _cy = INT(ROUND(MAX(20, MIN(246, ((20.05 - [_lat]) / 2.55) * 224 + 16)), 0))
        VAR _r = INT(ROUND(6 + SQRT(DIVIDE([_v], _maxProvV, 0)) * 18, 0))
        VAR _col = IF([_cp] >= 1.00, "#10B981", IF([_cp] >= 0.94, "#2563EB", IF([_cp] >= 0.88, "#F59E0B", "#EF4444")))
        VAR _showLbl = [_v] >= _maxProvV * 0.14
        RETURN
            "<circle cx='" & _cx & "' cy='" & _cy & "' r='" & _r & "' fill='" & _col & "' fill-opacity='0.82' stroke='#0F172A' stroke-width='1.5'/>" &
            IF(_showLbl, "<text x='" & _cx & "' y='" & (_cy - _r - 4) & "' text-anchor='middle' font-size='10' font-weight='900' fill='#0F172A'>" & Dim_Geografia_RD[Provincia] & "</text>", ""),
        ""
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
          "<div style='background:#E2E8F0;height:8px;border-radius:5px;overflow:hidden;margin:5px 0;'><div style='background:" & _c & ";width:" & FORMAT(MIN(100,_pct),"0") & "%;height:100%;'></div></div>" &
          "<div style='display:flex;justify-content:space-between;font-size:11px;color:#334155;font-weight:800;'><span>🎯 Meta: " & FORMAT([_cp],"0.0%") & "</span><span>📊 Margen: " & FORMAT([_mg],"0.0%") & "</span><span>🚛 OTIF: " & FORMAT([_ot],"0.0%") & "</span></div>" &
        "</div>",
        "",
        [_v], DESC
    )
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px 14px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:6px;margin-bottom:10px;flex-shrink:0;'>" &
    "<span style='font-size:14px;font-weight:900;color:#0F172A;'>🧭 RADAR GEO-GPS 32 PROVINCIAS RD &amp; CRUCE POR MACRO-REGIÓN</span>" &
    "<span style='font-size:10.5px;font-weight:800;color:#334155;'>🟢 &ge;100% · 🔵 94-99% · 🟡 88-93% · 🔴 &lt;88%</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1.12fr 0.88fr;gap:12px;flex:1;min-height:0;'>" &
    "<div style='background:linear-gradient(180deg,#E0F2FE 0%,#F0F9FF 100%);border:1.5px solid #7DD3FC;border-radius:10px;padding:6px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<svg viewBox='0 0 420 264' preserveAspectRatio='xMidYMid meet' style='width:100%;flex:1;min-height:0;display:block;'>" &
        "<path d='M 45,148 L 62,102 L 105,64 L 185,48 L 265,62 L 325,88 L 386,125 L 395,152 L 352,175 L 285,172 L 222,192 L 170,224 L 138,246 L 116,222 L 96,184 L 48,170 Z' fill='#FFFFFF' stroke='#0284C7' stroke-width='2.2' stroke-linejoin='round'/>" &
        "<text x='210' y='16' text-anchor='middle' font-size='10' font-weight='900' fill='#0369A1'>OCÉANO ATLÁNTICO · COORDENADAS GPS REALES RD</text>" &
        "<text x='210' y='258' text-anchor='middle' font-size='10' font-weight='900' fill='#0369A1'>MAR CARIBE · TAMAÑO = VENTAS NETAS</text>" &
        _dots &
      "</svg>" &
      "<div style='font-size:10.5px;color:#0369A1;font-weight:800;text-align:center;padding-top:3px;'>🛰️ Proyección Lat/Lon real · Reactivo al instante con el mapa y botones</div>" &
    "</div>" &
    "<div style='display:flex;flex-direction:column;gap:8px;height:100%;'>" &
      _regRows &
    "</div>" &
  "</div>" &
"</div>" """
    ))

    # ---------- 4. PÁGINA 7: ANALÍTICA AVANZADA, HEATMAP & CLUSTERS (FULL-BLEED + GRANDE) ----------
    blocks.append(fmt_measure(
        "HTML_KPI_Analitica_Avanzada_1x6",
        """VAR _cli = [Clientes Activos]
VAR _tkt = [Ticket Promedio]
VAR _c1 = COUNTROWS(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] >= 650000 && [% Recuperacion Cartera] >= 0.92 && [Cartera en Mora] = 0))
VAR _c3 = COUNTROWS(FILTER(VALUES(Dim_Clientes[Codigo_Cliente]), [Ventas Netas] > 0 && ([Cartera en Mora] > 0 || [% Recuperacion Cartera] < 0.80)))
VAR _dm = [Dias Mora Promedio]
VAR _dmc = IF(_dm <= 8, "#059669", IF(_dm <= 18, "#D97706", "#DC2626"))
VAR _dmb = IF(_dm <= 8, "#DCFCE7", IF(_dm <= 18, "#FEF3C7", "#FEE2E2"))
VAR _rec = [% Recuperacion Cartera]
VAR _rc = IF(_rec >= 0.94, "#059669", IF(_rec >= 0.88, "#D97706", "#DC2626"))
VAR _rb = IF(_rec >= 0.94, "#DCFCE7", IF(_rec >= 0.88, "#FEF3C7", "#FEE2E2"))
VAR _mor = [Cartera en Mora]
VAR _mc = IF([% Morosidad Cartera] <= 0.25, "#059669", IF([% Morosidad Cartera] <= 0.45, "#D97706", "#DC2626"))
VAR _mb = IF([% Morosidad Cartera] <= 0.25, "#DCFCE7", IF([% Morosidad Cartera] <= 0.45, "#FEF3C7", "#FEE2E2"))
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;'>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #1E3A8A;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Clientes Activos</span><span style='font-size:17px;'>🏢</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_cli,"#,##0") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Ticket Prom:</span><span style='background:#DBEAFE;color:#1E40AF;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>RD$ " & FORMAT(_tkt,"#,##0") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #059669;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>VIP Pago Puntual</span><span style='font-size:17px;'>🏆</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#065F46;'>" & FORMAT(_c1,"#,##0") & " <span style='font-size:13px;'>cli</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Alto Monto · 0 Mora</span><span style='background:#DCFCE7;color:#065F46;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>C1 Élite</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _mc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Riesgo Mora</span><span style='font-size:17px;'>⚠️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#991B1B;'>" & FORMAT(_c3,"#,##0") & " <span style='font-size:13px;'>cli</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'><b>RD$ " & FORMAT(DIVIDE(_mor,1000000,0),"#,##0.0") & "M</b></span><span style='background:" & _mb & ";color:" & _mc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT([% Morosidad Cartera],"0.0%") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _dmc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Días Mora Prom.</span><span style='font-size:17px;'>⏳</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_dm,"#,##0.0") & " <span style='font-size:13px;color:#475569;'>días</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Control Crédito</span><span style='background:" & _dmb & ";color:" & _dmc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>Aging CxC</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid " & _rc & ";border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Tasa Cobranza</span><span style='font-size:17px;'>🏦</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_rec,"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Cobrado:</span><span style='background:" & _rb & ";color:" & _rc & ";font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>RD$ " & FORMAT(DIVIDE([Monto Cobrado CxC],1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #7C3AED;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Margen &amp; e-CF</span><span style='font-size:17px;'>💎</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT([% Margen],"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:6px;display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11px;color:#475569;'>Facturas e-CF:</span><span style='background:#EDE9FE;color:#5B21B6;font-size:11.5px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT([Total Facturas],"#,##0") & "</span></div>" &
  "</div>" &
"</div>" """
    ))

    blocks.append(fmt_measure(
        "HTML_Insight_Analitica_Clusters",
        """VAR _topNeg = COALESCE(MAXX(TOPN(1, VALUES(Dim_Clientes[Tipo_Negocio]), [Ventas Netas], DESC), Dim_Clientes[Tipo_Negocio]), "N/D")
VAR _topCat = COALESCE(MAXX(TOPN(1, VALUES(Dim_Productos[Categoria]), [Ventas Netas], DESC), Dim_Productos[Categoria]), "N/D")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-left:6px solid #7C3AED;border-radius:8px;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:#0F172A;'>" &
  "<div><b>🔬 ANALÍTICA AVANZADA &amp; CLUSTERS:</b> Canal motor: <b style='color:#1E3A8A;'>🏪 " & _topNeg & "</b> · Categoría más caliente: <b style='color:#7C3AED;'>🔥 " & _topCat & "</b> · Cobranza en <b>" & FORMAT([% Recuperacion Cartera],"0.0%") & "</b> con saldo pendiente de <b>RD$ " & FORMAT(DIVIDE([Cartera Pendiente CxC],1000000,0),"#,##0.0") & "M</b>.</div>" &
  "<div style='font-size:11.5px;font-weight:800;background:#EDE9FE;color:#5B21B6;padding:4px 10px;border-radius:6px;white-space:nowrap;margin-left:12px;'>👆 Usa botones superiores o Scatter para filtrar Heatmap &amp; Clusters</div>" &
"</div>" """
    ))

    blocks.append(fmt_measure(
        "HTML_Heatmap_Region_Categoria",
        """VAR _cats = VALUES(Dim_Productos[Categoria])
VAR _regs = VALUES(Dim_Geografia_RD[Macro_Region])
VAR _maxCell = MAX(1, MAXX(CROSSJOIN(_regs, _cats), CALCULATE([Ventas Netas])))
VAR _hdrCols =
    CONCATENATEX(
        _cats,
        "<th style='padding:8px 5px;background:#0F172A;color:#FFFFFF;font-size:11px;font-weight:800;text-align:center;border:1px solid #334155;'>" & Dim_Productos[Categoria] & "</th>",
        "",
        Dim_Productos[Categoria], ASC
    )
VAR _bodyRows =
    CONCATENATEX(
        _regs,
        VAR _rName = Dim_Geografia_RD[Macro_Region]
        VAR _rTot = CALCULATE([Ventas Netas])
        VAR _cells =
            CONCATENATEX(
                _cats,
                VAR _val = CALCULATE([Ventas Netas])
                VAR _mg = CALCULATE([% Margen])
                VAR _ratio = DIVIDE(_val, _maxCell, 0)
                VAR _bg =
                    SWITCH(
                        TRUE(),
                        _val = 0, "#F8FAFC",
                        _ratio >= 0.78, "#1E3A8A",
                        _ratio >= 0.55, "#2563EB",
                        _ratio >= 0.32, "#60A5FA",
                        _ratio >= 0.14, "#BFDBFE",
                        "#EFF6FF"
                    )
                VAR _fg = IF(_ratio >= 0.55, "#FFFFFF", "#0F172A")
                VAR _subFg = IF(_ratio >= 0.55, "#DBEAFE", "#334155")
                RETURN
                "<td style='background:" & _bg & ";color:" & _fg & ";padding:8px 4px;text-align:center;border:1px solid #CBD5E1;'>" &
                  "<div style='font-size:13px;font-weight:900;'>RD$ " & FORMAT(DIVIDE(_val,1000000,0),"#,##0.0") & "M</div>" &
                  "<div style='font-size:10.5px;font-weight:700;color:" & _subFg & ";margin-top:2px;'>Mg " & FORMAT(_mg,"0.0%") & "</div>" &
                "</td>",
                "",
                Dim_Productos[Categoria], ASC
            )
        RETURN
        "<tr>" &
          "<td style='padding:8px 10px;background:#F1F5F9;color:#0F172A;font-size:11.5px;font-weight:900;border:1px solid #CBD5E1;white-space:nowrap;'>🗺️ " & _rName & "</td>" &
          _cells &
          "<td style='padding:8px 8px;background:#0F172A;color:#FACC15;font-size:12px;font-weight:900;text-align:right;border:1px solid #334155;white-space:nowrap;'>RD$ " & FORMAT(DIVIDE(_rTot,1000000,0),"#,##0.0") & "M</td>" &
        "</tr>",
        "",
        [Ventas Netas], DESC
    )
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px 14px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:6px;margin-bottom:8px;flex-shrink:0;'>" &
    "<span style='font-size:14px;font-weight:900;color:#0F172A;'>🔥 MAPA DE CALOR (HEATMAP): MACRO-REGIÓN × CATEGORÍA</span>" &
    "<span style='font-size:10.5px;font-weight:800;color:#334155;'>Escala: <span style='background:#EFF6FF;padding:2px 6px;border:1px solid #CBD5E1;'>Bajo</span> → <span style='background:#60A5FA;color:#0F172A;padding:2px 6px;'>Medio</span> → <span style='background:#1E3A8A;color:#FFF;padding:2px 6px;'>Máximo</span></span>" &
  "</div>" &
  "<div style='flex:1;min-height:0;display:flex;align-items:stretch;'>" &
    "<table style='width:100%;height:100%;border-collapse:collapse;table-layout:fixed;'>" &
      "<thead><tr>" &
        "<th style='padding:8px 10px;background:#0F172A;color:#FFF;font-size:11px;font-weight:800;text-align:left;border:1px solid #334155;width:155px;'>Macro-Región</th>" &
        _hdrCols &
        "<th style='padding:8px 8px;background:#1E3A8A;color:#FFF;font-size:11px;font-weight:800;text-align:right;border:1px solid #334155;width:96px;'>Total RD$</th>" &
      "</tr></thead>" &
      "<tbody>" & _bodyRows & "</tbody>" &
    "</table>" &
  "</div>" &
  "<div style='margin-top:8px;font-size:11px;color:#334155;font-weight:700;flex-shrink:0;'>💡 Cada celda cruza <b>Ventas Netas (RD$ M)</b> + <b>% Margen</b> para identificar focos calientes de alta rentabilidad por territorio.</div>" &
"</div>" """
    ))

    blocks.append(fmt_measure(
        "HTML_Clusters_Ventas_Pagos",
        """VAR _totV = MAX(1, [Ventas Netas])
VAR _tCli =
    ADDCOLUMNS(
        VALUES(Dim_Clientes[Codigo_Cliente]),
        "_v", [Ventas Netas],
        "_rec", [% Recuperacion Cartera],
        "_mor", [Cartera en Mora]
    )
VAR _g1 = FILTER(_tCli, [_v] >= 650000 && [_rec] >= 0.92 && [_mor] = 0)
VAR _g2 = FILTER(_tCli, NOT([_v] >= 650000 && [_rec] >= 0.92 && [_mor] = 0) && [_v] >= 450000 && [_rec] >= 0.80)
VAR _g3 = FILTER(_tCli, [_v] > 0 && NOT([_v] >= 450000 && [_rec] >= 0.80) && ([_mor] > 0 || [_rec] < 0.80))
VAR _g4 = FILTER(_tCli, [_v] > 0 && [_v] < 450000 && [_mor] = 0 && [_rec] >= 0.80)

VAR _n1 = COUNTROWS(_g1) VAR _v1 = COALESCE(SUMX(_g1, [_v]), 0)
VAR _n2 = COUNTROWS(_g2) VAR _v2 = COALESCE(SUMX(_g2, [_v]), 0) VAR _m2 = COALESCE(SUMX(_g2, [_mor]), 0)
VAR _n3 = COUNTROWS(_g3) VAR _v3 = COALESCE(SUMX(_g3, [_v]), 0) VAR _m3 = COALESCE(SUMX(_g3, [_mor]), 0)
VAR _n4 = COUNTROWS(_g4) VAR _v4 = COALESCE(SUMX(_g4, [_v]), 0)

VAR _p1 = ROUND(DIVIDE(_v1, _totV, 0) * 100, 1)
VAR _p2 = ROUND(DIVIDE(_v2, _totV, 0) * 100, 1)
VAR _p3 = ROUND(DIVIDE(_v3, _totV, 0) * 100, 1)
VAR _p4 = ROUND(DIVIDE(_v4, _totV, 0) * 100, 1)

RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:12px 14px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #0F172A;padding-bottom:6px;margin-bottom:10px;flex-shrink:0;'>" &
    "<span style='font-size:14px;font-weight:900;color:#0F172A;'>🤖 CLUSTERING DE CLIENTES: VENTAS × PAGOS × MORA</span>" &
    "<span style='font-size:11px;font-weight:800;background:#EDE9FE;color:#5B21B6;padding:3px 9px;border-radius:8px;'>4 Segmentos ML</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;'>" &
    "<div style='background:#ECFDF5;border:2px solid #10B981;border-radius:10px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='display:flex;justify-content:space-between;align-items:center;'><b style='color:#065F46;font-size:13px;'>🏆 C1: VIP Pago Puntual</b><span style='background:#047857;color:#FFF;font-size:11px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_n1,"#,##0") & " cli</span></div>" &
      "<div style='font-size:22px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v1,1000000,0),"#,##0.0") & "M <span style='font-size:13px;color:#059669;'>(" & FORMAT(_p1,"0.0") & "%)</span></div>" &
      "<div style='background:#A7F3D0;height:9px;border-radius:5px;overflow:hidden;'><div style='background:#059669;width:" & FORMAT(MIN(100,_p1),"0") & "%;height:100%;'></div></div>" &
      "<div style='font-size:11px;color:#065F46;font-weight:700;'>✅ 0 Mora · Fidelizar, rebates volumen &amp; prioridad stock</div>" &
    "</div>" &
    "<div style='background:#EFF6FF;border:2px solid #2563EB;border-radius:10px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='display:flex;justify-content:space-between;align-items:center;'><b style='color:#1E3A8A;font-size:13px;'>💎 C2: Alto Volumen Crédito</b><span style='background:#1E3A8A;color:#FFF;font-size:11px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_n2,"#,##0") & " cli</span></div>" &
      "<div style='font-size:22px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v2,1000000,0),"#,##0.0") & "M <span style='font-size:13px;color:#1D4ED8;'>(" & FORMAT(_p2,"0.0") & "%)</span></div>" &
      "<div style='background:#BFDBFE;height:9px;border-radius:5px;overflow:hidden;'><div style='background:#2563EB;width:" & FORMAT(MIN(100,_p2),"0") & "%;height:100%;'></div></div>" &
      "<div style='font-size:11px;color:#1E3A8A;font-weight:700;'>💳 Mora: RD$ " & FORMAT(DIVIDE(_m2,1000000,0),"#,##0.0") & "M · Incentivar pronto pago &amp; cupo</div>" &
    "</div>" &
    "<div style='background:#FEF2F2;border:2px solid #EF4444;border-radius:10px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='display:flex;justify-content:space-between;align-items:center;'><b style='color:#991B1B;font-size:13px;'>⚠️ C3: Riesgo Mora / Lento</b><span style='background:#B91C1C;color:#FFF;font-size:11px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_n3,"#,##0") & " cli</span></div>" &
      "<div style='font-size:22px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v3,1000000,0),"#,##0.0") & "M <span style='font-size:13px;color:#DC2626;'>(" & FORMAT(_p3,"0.0") & "%)</span></div>" &
      "<div style='background:#FECACA;height:9px;border-radius:5px;overflow:hidden;'><div style='background:#DC2626;width:" & FORMAT(MIN(100,_p3),"0") & "%;height:100%;'></div></div>" &
      "<div style='font-size:11px;color:#991B1B;font-weight:700;'>🚨 Mora: RD$ " & FORMAT(DIVIDE(_m3,1000000,0),"#,##0.0") & "M · Bloqueo preventivo &amp; cobro en ruta</div>" &
    "</div>" &
    "<div style='background:#F5F3FF;border:2px solid #7C3AED;border-radius:10px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;'>" &
      "<div style='display:flex;justify-content:space-between;align-items:center;'><b style='color:#5B21B6;font-size:13px;'>🌱 C4: Crecimiento Sano</b><span style='background:#6D28D9;color:#FFF;font-size:11px;font-weight:800;padding:2px 8px;border-radius:5px;'>" & FORMAT(_n4,"#,##0") & " cli</span></div>" &
      "<div style='font-size:22px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v4,1000000,0),"#,##0.0") & "M <span style='font-size:13px;color:#7C3AED;'>(" & FORMAT(_p4,"0.0") & "%)</span></div>" &
      "<div style='background:#DDD6FE;height:9px;border-radius:5px;overflow:hidden;'><div style='background:#7C3AED;width:" & FORMAT(MIN(100,_p4),"0") & "%;height:100%;'></div></div>" &
      "<div style='font-size:11px;color:#5B21B6;font-weight:700;'>🚀 Pago puntual · Cross-selling de combos perecederos</div>" &
    "</div>" &
  "</div>" &
"</div>" """
    ))

    # ---------- 5. PÁGINA 8: CUADRANTE VENDEDORES 4 PARTES (FULL-BLEED + FOTOS 38PX + TEXTO GRANDE) ----------
    blocks.append(fmt_measure(
        "HTML_KPI_Cuadrante_Vendedores_1x6",
        """VAR _mgRef = COALESCE(CALCULATE([% Margen], ALLSELECTED(Dim_Vendedores)), 0.27)
VAR _tV =
    ADDCOLUMNS(
        VALUES(Dim_Vendedores[Codigo_Vendedor]),
        "_v", [Ventas Netas],
        "_cp", [% Cumplimiento Meta],
        "_mg", [% Margen]
    )
VAR _qG = FILTER(_tV, [_v] > 0 && [_cp] >= 1.00 && [_mg] >= _mgRef)
VAR _qP = FILTER(_tV, [_v] > 0 && [_cp] < 1.00 && [_mg] >= _mgRef)
VAR _qY = FILTER(_tV, [_v] > 0 && [_cp] >= 1.00 && [_mg] < _mgRef)
VAR _qR = FILTER(_tV, [_v] > 0 && [_cp] < 1.00 && [_mg] < _mgRef)

VAR _nG = COUNTROWS(_qG) VAR _vG = COALESCE(SUMX(_qG, [_v]), 0)
VAR _nP = COUNTROWS(_qP) VAR _vP = COALESCE(SUMX(_qP, [_v]), 0)
VAR _nY = COUNTROWS(_qY) VAR _vY = COALESCE(SUMX(_qY, [_v]), 0)
VAR _nR = COUNTROWS(_qR) VAR _vR = COALESCE(SUMX(_qR, [_v]), 0)
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;display:grid;grid-template-columns:repeat(6,1fr);gap:10px;'>" &
  "<div style='background:#ECFDF5;border:2px solid #10B981;border-left:7px solid #047857;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:900;color:#065F46;'>🟢 VERDE · ÉLITE</span><span style='font-size:17px;'>🏆</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#065F46;'>" & FORMAT(_nG,"#,##0") & " <span style='font-size:13px;'>ven</span></div>" &
    "<div style='border-top:1px solid #A7F3D0;padding-top:5px;display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:#047857;'><span>Meta+ Mg+</span><span>RD$ " & FORMAT(DIVIDE(_vG,1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#F5F3FF;border:2px solid #7C3AED;border-left:7px solid #6D28D9;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:900;color:#5B21B6;'>🟣 PÚRPURA · POTENCIAL</span><span style='font-size:17px;'>💎</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#5B21B6;'>" & FORMAT(_nP,"#,##0") & " <span style='font-size:13px;'>ven</span></div>" &
    "<div style='border-top:1px solid #DDD6FE;padding-top:5px;display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:#6D28D9;'><span>Mg+ / Meta-</span><span>RD$ " & FORMAT(DIVIDE(_vP,1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFFBEB;border:2px solid #F59E0B;border-left:7px solid #B45309;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:900;color:#92400E;'>🟡 AMARILLO · VOLUMEN</span><span style='font-size:17px;'>⚡</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#92400E;'>" & FORMAT(_nY,"#,##0") & " <span style='font-size:13px;'>ven</span></div>" &
    "<div style='border-top:1px solid #FDE68A;padding-top:5px;display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:#B45309;'><span>Meta+ / Mg-</span><span>RD$ " & FORMAT(DIVIDE(_vY,1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FEF2F2;border:2px solid #EF4444;border-left:7px solid #B91C1C;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:900;color:#991B1B;'>🔴 ROJO · ALERTA</span><span style='font-size:17px;'>🚨</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#991B1B;'>" & FORMAT(_nR,"#,##0") & " <span style='font-size:13px;'>ven</span></div>" &
    "<div style='border-top:1px solid #FECACA;padding-top:5px;display:flex;justify-content:space-between;font-size:11.5px;font-weight:800;color:#B91C1C;'><span>Meta- Mg-</span><span>RD$ " & FORMAT(DIVIDE(_vR,1000000,0),"#,##0.0") & "M</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #1E3A8A;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Cumpl. Global</span><span style='font-size:17px;'>🎯</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT([% Cumplimiento Meta],"0.0%") & "</div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;font-size:11px;font-weight:800;color:#334155;'><span>Meta RD$ " & FORMAT(DIVIDE([Meta Comercial],1000000,0),"#,##0.0") & "M</span><span>≥100%: " & FORMAT(_nG+_nY,"#,##0") & "</span></div>" &
  "</div>" &
  "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:6px solid #0284C7;border-radius:10px;padding:10px 14px;display:flex;flex-direction:column;justify-content:space-between;'>" &
    "<div style='display:flex;justify-content:space-between;align-items:center;'><span style='font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;'>Corte Mg &amp; GPS</span><span style='font-size:17px;'>🛰️</span></div>" &
    "<div style='font-size:24px;font-weight:900;color:#0F172A;'>" & FORMAT(_mgRef,"0.0%") & " <span style='font-size:13px;color:#475569;'>Mg</span></div>" &
    "<div style='border-top:1px solid #E2E8F0;padding-top:5px;display:flex;justify-content:space-between;font-size:11px;font-weight:800;color:#0369A1;'><span>GPS Presencial:</span><span>" & FORMAT([% Visitas Presenciales GPS],"0.0%") & "</span></div>" &
  "</div>" &
"</div>" """
    ))

    blocks.append(fmt_measure(
        "HTML_Insight_Cuadrante_Vendedores",
        """VAR _mgRef = COALESCE(CALCULATE([% Margen], ALLSELECTED(Dim_Vendedores)), 0.27)
VAR _star = COALESCE(MAXX(TOPN(1, VALUES(Dim_Vendedores[Vendedor]), [Ventas Netas], DESC), Dim_Vendedores[Vendedor]), "N/D")
RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0 16px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-left:6px solid #10B981;border-radius:8px;display:flex;align-items:center;justify-content:space-between;font-size:13px;color:#0F172A;'>" &
  "<div><b>🎯 COACHING POR CUADRANTES:</b> Eje X = <b>Meta (100%)</b> · Eje Y = <b>Margen Corte (" & FORMAT(_mgRef,"0.0%") & ")</b> · Líder: <b style='color:#047857;'>🏆 " & _star & "</b> · 🟢 Replicar · 🟣 Impulsar volumen · 🟡 Cuidar descuentos · 🔴 Coaching semanal.</div>" &
  "<div style='font-size:11.5px;font-weight:800;background:#DCFCE7;color:#065F46;padding:4px 10px;border-radius:6px;white-space:nowrap;margin-left:12px;'>👆 Clic en Región, Fuerza o Vendedor filtra el Cuadrante</div>" &
"</div>" """
    ))

    blocks.append(fmt_measure(
        "HTML_Cuadrante_Vendedores_4Partes",
        """VAR _totV = MAX(1, [Ventas Netas])
VAR _mgRef = COALESCE(CALCULATE([% Margen], ALLSELECTED(Dim_Vendedores)), 0.27)
VAR _base =
    ADDCOLUMNS(
        VALUES(Dim_Vendedores[Codigo_Vendedor]),
        "_nom", COALESCE(CALCULATE(MIN(Dim_Vendedores[Vendedor])), "Vendedor"),
        "_foto", COALESCE(CALCULATE(MIN(Dim_Vendedores[Foto_URL])), "https://randomuser.me/api/portraits/men/32.jpg"),
        "_ruta", COALESCE(CALCULATE(MIN(Dim_Vendedores[Codigo_Ruta])), "RUT"),
        "_v", [Ventas Netas],
        "_cp", [% Cumplimiento Meta],
        "_mg", [% Margen],
        "_gps", [% Visitas Presenciales GPS]
    )

VAR _qP = FILTER(_base, [_v] > 0 && [_cp] < 1.00 && [_mg] >= _mgRef)
VAR _qG = FILTER(_base, [_v] > 0 && [_cp] >= 1.00 && [_mg] >= _mgRef)
VAR _qR = FILTER(_base, [_v] > 0 && [_cp] < 1.00 && [_mg] < _mgRef)
VAR _qY = FILTER(_base, [_v] > 0 && [_cp] >= 1.00 && [_mg] < _mgRef)

VAR _nP = COUNTROWS(_qP) VAR _vP = COALESCE(SUMX(_qP, [_v]), 0)
VAR _nG = COUNTROWS(_qG) VAR _vG = COALESCE(SUMX(_qG, [_v]), 0)
VAR _nR = COUNTROWS(_qR) VAR _vR = COALESCE(SUMX(_qR, [_v]), 0)
VAR _nY = COUNTROWS(_qY) VAR _vY = COALESCE(SUMX(_qY, [_v]), 0)

VAR _cardsP =
    CONCATENATEX(
        TOPN(6, _qP, [_v], DESC),
        VAR _bar = INT(ROUND(MIN(100, MAX(10, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:9px;background:#FFFFFF;border:1.5px solid #C4B5FD;border-radius:9px;padding:7px 9px;box-shadow:0 1px 3px rgba(15,23,42,0.06);'>" &
          "<img src='" & [_foto] & "' style='width:38px;height:38px;border-radius:50%;border:2.5px solid #7C3AED;object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='font-size:10.5px;color:#334155;display:flex;justify-content:space-between;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:#6D28D9;font-weight:900;'>Meta " & FORMAT([_cp],"0.0%") & "</span></div>" &
            "<div style='background:#EDE9FE;height:5px;border-radius:3px;overflow:hidden;margin:3px 0;'><div style='background:#7C3AED;width:" & _bar & "%;height:100%;'></div></div>" &
            "<div style='font-size:10px;color:#475569;display:flex;justify-content:space-between;font-weight:700;'><span>" & [_ruta] & " · Mg " & FORMAT([_mg],"0.0%") & "</span><span>🛰️ " & FORMAT([_gps],"0%") & "</span></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )

VAR _cardsG =
    CONCATENATEX(
        TOPN(6, _qG, [_v], DESC),
        VAR _bar = INT(ROUND(MIN(100, MAX(10, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:9px;background:#FFFFFF;border:1.5px solid #6EE7B7;border-radius:9px;padding:7px 9px;box-shadow:0 1px 3px rgba(15,23,42,0.06);'>" &
          "<img src='" & [_foto] & "' style='width:38px;height:38px;border-radius:50%;border:2.5px solid #10B981;object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='font-size:10.5px;color:#334155;display:flex;justify-content:space-between;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:#047857;font-weight:900;'>Meta " & FORMAT([_cp],"0.0%") & "</span></div>" &
            "<div style='background:#D1FAE5;height:5px;border-radius:3px;overflow:hidden;margin:3px 0;'><div style='background:#059669;width:" & _bar & "%;height:100%;'></div></div>" &
            "<div style='font-size:10px;color:#475569;display:flex;justify-content:space-between;font-weight:700;'><span>" & [_ruta] & " · Mg " & FORMAT([_mg],"0.0%") & "</span><span>🛰️ " & FORMAT([_gps],"0%") & "</span></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )

VAR _cardsR =
    CONCATENATEX(
        TOPN(6, _qR, [_v], DESC),
        VAR _bar = INT(ROUND(MIN(100, MAX(10, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:9px;background:#FFFFFF;border:1.5px solid #FCA5A5;border-radius:9px;padding:7px 9px;box-shadow:0 1px 3px rgba(15,23,42,0.06);'>" &
          "<img src='" & [_foto] & "' style='width:38px;height:38px;border-radius:50%;border:2.5px solid #EF4444;object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='font-size:10.5px;color:#334155;display:flex;justify-content:space-between;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:#B91C1C;font-weight:900;'>Meta " & FORMAT([_cp],"0.0%") & "</span></div>" &
            "<div style='background:#FEE2E2;height:5px;border-radius:3px;overflow:hidden;margin:3px 0;'><div style='background:#DC2626;width:" & _bar & "%;height:100%;'></div></div>" &
            "<div style='font-size:10px;color:#475569;display:flex;justify-content:space-between;font-weight:700;'><span>" & [_ruta] & " · Mg " & FORMAT([_mg],"0.0%") & "</span><span>🛰️ " & FORMAT([_gps],"0%") & "</span></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )

VAR _cardsY =
    CONCATENATEX(
        TOPN(6, _qY, [_v], DESC),
        VAR _bar = INT(ROUND(MIN(100, MAX(10, [_cp] * 100)), 0))
        RETURN
        "<div style='display:flex;align-items:center;gap:9px;background:#FFFFFF;border:1.5px solid #FCD34D;border-radius:9px;padding:7px 9px;box-shadow:0 1px 3px rgba(15,23,42,0.06);'>" &
          "<img src='" & [_foto] & "' style='width:38px;height:38px;border-radius:50%;border:2.5px solid #F59E0B;object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11.5px;font-weight:900;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='font-size:10.5px;color:#334155;display:flex;justify-content:space-between;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:#B45309;font-weight:900;'>Meta " & FORMAT([_cp],"0.0%") & "</span></div>" &
            "<div style='background:#FEF3C7;height:5px;border-radius:3px;overflow:hidden;margin:3px 0;'><div style='background:#D97706;width:" & _bar & "%;height:100%;'></div></div>" &
            "<div style='font-size:10px;color:#475569;display:flex;justify-content:space-between;font-weight:700;'><span>" & [_ruta] & " · Mg " & FORMAT([_mg],"0.0%") & "</span><span>🛰️ " & FORMAT([_gps],"0%") & "</span></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )

RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:10px 12px;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:1.5px solid #CBD5E1;border-radius:10px;display:flex;flex-direction:column;overflow:hidden;'>" &
  "<div style='display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;padding-bottom:6px;border-bottom:2px solid #0F172A;flex-shrink:0;'>" &
    "<span style='font-size:14.5px;font-weight:900;color:#0F172A;'>🎯 MATRIZ 4 CUADRANTES — VENDEDORES POR META Y MARGEN</span>" &
    "<span style='font-size:11.5px;font-weight:800;color:#334155;'>↑ Eje Y: Margen &ge; " & FORMAT(_mgRef,"0.0%") & " &nbsp;|&nbsp; → Eje X: Meta &ge; 100.0%</span>" &
  "</div>" &
  "<div style='display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;min-height:0;'>" &

    "<div style='background:#F5F3FF;border:2px solid #7C3AED;border-radius:10px;padding:9px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
      "<div style='background:#6D28D9;color:#FFF;padding:6px 10px;border-radius:7px;display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;'>" &
        "<span style='font-size:12px;font-weight:900;'>🟣 ALTO POTENCIAL (Margen+ · Meta &lt;100%)</span>" &
        "<span style='font-size:11px;font-weight:800;background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:10px;'>" & _nP & " ven · RD$ " & FORMAT(DIVIDE(_vP,1000000,0),"#,##0.0") & "M</span>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:1fr 1fr;gap:7px;align-content:start;flex:1;overflow:hidden;'>" &
        IF(_nP > 0, _cardsP, "<div style='grid-column:span 2;font-size:12px;color:#6D28D9;padding:18px;text-align:center;font-weight:700;'>Sin vendedores en este cuadrante con el filtro actual.</div>") &
      "</div>" &
      "<div style='margin-top:6px;font-size:10.5px;font-weight:800;color:#5B21B6;display:flex;justify-content:space-between;'><span>💡 Acción: Aumentar cobertura y visitas</span><span>" & IF(_nP > 6, "+" & (_nP - 6) & " más en tabla →", FORMAT(DIVIDE(_vP,_totV,0),"0.0%") & " venta") & "</span></div>" &
    "</div>" &

    "<div style='background:#ECFDF5;border:2px solid #10B981;border-radius:10px;padding:9px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
      "<div style='background:#047857;color:#FFF;padding:6px 10px;border-radius:7px;display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;'>" &
        "<span style='font-size:12px;font-weight:900;'>🟢 ÉLITE / ESTRELLAS (Meta &ge;100% · Margen+)</span>" &
        "<span style='font-size:11px;font-weight:800;background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:10px;'>" & _nG & " ven · RD$ " & FORMAT(DIVIDE(_vG,1000000,0),"#,##0.0") & "M</span>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:1fr 1fr;gap:7px;align-content:start;flex:1;overflow:hidden;'>" &
        IF(_nG > 0, _cardsG, "<div style='grid-column:span 2;font-size:12px;color:#047857;padding:18px;text-align:center;font-weight:700;'>Sin vendedores en este cuadrante con el filtro actual.</div>") &
      "</div>" &
      "<div style='margin-top:6px;font-size:10.5px;font-weight:800;color:#065F46;display:flex;justify-content:space-between;'><span>🏆 Acción: Reconocer, incentivar y mentorear</span><span>" & IF(_nG > 6, "+" & (_nG - 6) & " más en tabla →", FORMAT(DIVIDE(_vG,_totV,0),"0.0%") & " venta") & "</span></div>" &
    "</div>" &

    "<div style='background:#FEF2F2;border:2px solid #EF4444;border-radius:10px;padding:9px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
      "<div style='background:#B91C1C;color:#FFF;padding:6px 10px;border-radius:7px;display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;'>" &
        "<span style='font-size:12px;font-weight:900;'>🔴 ALERTA / PLAN ACCIÓN (Meta- · Margen-)</span>" &
        "<span style='font-size:11px;font-weight:800;background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:10px;'>" & _nR & " ven · RD$ " & FORMAT(DIVIDE(_vR,1000000,0),"#,##0.0") & "M</span>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:1fr 1fr;gap:7px;align-content:start;flex:1;overflow:hidden;'>" &
        IF(_nR > 0, _cardsR, "<div style='grid-column:span 2;font-size:12px;color:#B91C1C;padding:18px;text-align:center;font-weight:700;'>Sin vendedores en alerta crítica con el filtro actual.</div>") &
      "</div>" &
      "<div style='margin-top:6px;font-size:10.5px;font-weight:800;color:#991B1B;display:flex;justify-content:space-between;'><span>🚨 Acción: Coaching semanal, GPS &amp; precios</span><span>" & IF(_nR > 6, "+" & (_nR - 6) & " más en tabla →", FORMAT(DIVIDE(_vR,_totV,0),"0.0%") & " venta") & "</span></div>" &
    "</div>" &

    "<div style='background:#FFFBEB;border:2px solid #F59E0B;border-radius:10px;padding:9px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;'>" &
      "<div style='background:#B45309;color:#FFF;padding:6px 10px;border-radius:7px;display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;'>" &
        "<span style='font-size:12px;font-weight:900;'>🟡 ALTO VOLUMEN (Meta &ge;100% · Cuidar Mg)</span>" &
        "<span style='font-size:11px;font-weight:800;background:rgba(255,255,255,0.22);padding:2px 8px;border-radius:10px;'>" & _nY & " ven · RD$ " & FORMAT(DIVIDE(_vY,1000000,0),"#,##0.0") & "M</span>" &
      "</div>" &
      "<div style='display:grid;grid-template-columns:1fr 1fr;gap:7px;align-content:start;flex:1;overflow:hidden;'>" &
        IF(_nY > 0, _cardsY, "<div style='grid-column:span 2;font-size:12px;color:#B45309;padding:18px;text-align:center;font-weight:700;'>Sin vendedores en este cuadrante con el filtro actual.</div>") &
      "</div>" &
      "<div style='margin-top:6px;font-size:10.5px;font-weight:800;color:#92400E;display:flex;justify-content:space-between;'><span>⚡ Acción: Mix SKU rentable &amp; control descuentos</span><span>" & IF(_nY > 6, "+" & (_nY - 6) & " más en tabla →", FORMAT(DIVIDE(_vY,_totV,0),"0.0%") & " venta") & "</span></div>" &
    "</div>" &

  "</div>" &
"</div>" """
    ))

    # ---------- 6. TOOLTIP RESUMEN EJECUTIVO NARRATIVO (780x560 FULL-BLEED + TIPOGRAFÍA GRANDE) ----------
    blocks.append(fmt_measure(
        "HTML_Tooltip_Resumen_Ejecutivo",
        """VAR _v = [Ventas Netas]
VAR _mt = [Meta Comercial]
VAR _cp = [% Cumplimiento Meta]
VAR _mg = [% Margen]
VAR _otif = [% OTIF Entregas]
VAR _rec = [% Recuperacion Cartera]
VAR _mor = [Cartera en Mora]
VAR _ctxProv = IF(HASONEVALUE(Dim_Geografia_RD[Provincia]), "📍 " & SELECTEDVALUE(Dim_Geografia_RD[Provincia]), IF(HASONEVALUE(Dim_Geografia_RD[Macro_Region]), "🗺️ " & SELECTEDVALUE(Dim_Geografia_RD[Macro_Region]), "🇩🇴 Consolidado Nacional RD"))
VAR _cpCol = IF(_cp >= 1.00, "#059669", IF(_cp >= 0.90, "#D97706", "#DC2626"))
VAR _cpBadge = IF(_cp >= 1.00, "🟢 Meta Superada", IF(_cp >= 0.90, "🟡 En Seguimiento", "🔴 Brecha vs Meta"))

VAR _top1Cli = COALESCE(MAXX(TOPN(1, VALUES(Dim_Clientes[Cliente]), [Ventas Netas], DESC), Dim_Clientes[Cliente]), "N/D")
VAR _top1Ven = COALESCE(MAXX(TOPN(1, VALUES(Dim_Vendedores[Vendedor]), [Ventas Netas], DESC), Dim_Vendedores[Vendedor]), "N/D")
VAR _top1Prd = COALESCE(MAXX(TOPN(1, VALUES(Dim_Productos[Producto]), [Ventas Netas], DESC), Dim_Productos[Producto]), "N/D")

VAR _top5Cli =
    CONCATENATEX(
        TOPN(5, FILTER(ADDCOLUMNS(VALUES(Dim_Clientes[Cliente]), "_v", [Ventas Netas], "_rec", [% Recuperacion Cartera], "_mor", [Cartera en Mora]), [_v] > 0), [_v], DESC),
        VAR _sc = IF([_mor] = 0 && [_rec] >= 0.92, "#059669", IF([_rec] >= 0.80, "#D97706", "#DC2626"))
        VAR _ic = IF([_mor] = 0 && [_rec] >= 0.92, "🟢", IF([_rec] >= 0.80, "🟡", "🔴"))
        RETURN
        "<div style='padding:5px 8px;border-bottom:1px solid #E2E8F0;flex:1;display:flex;flex-direction:column;justify-content:center;'>" &
          "<div style='font-size:11px;font-weight:800;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & _ic & " " & Dim_Clientes[Cliente] & "</div>" &
          "<div style='display:flex;justify-content:space-between;font-size:10.5px;color:#334155;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.00") & "M</b><span style='color:" & _sc & ";font-weight:900;'>Cobro " & FORMAT([_rec],"0%") & "</span></div>" &
        "</div>",
        "",
        [_v], DESC
    )

VAR _top5Ven =
    CONCATENATEX(
        TOPN(5, FILTER(ADDCOLUMNS(VALUES(Dim_Vendedores[Codigo_Vendedor]), "_nom", COALESCE(CALCULATE(MIN(Dim_Vendedores[Vendedor])),"Ven"), "_foto", COALESCE(CALCULATE(MIN(Dim_Vendedores[Foto_URL])),"https://randomuser.me/api/portraits/men/11.jpg"), "_v", [Ventas Netas], "_mt", [Meta Comercial], "_cp", [% Cumplimiento Meta]), [_v] > 0), [_v], DESC),
        VAR _vc = IF([_cp] >= 1.00, "#059669", IF([_cp] >= 0.90, "#D97706", "#DC2626"))
        RETURN
        "<div style='display:flex;align-items:center;gap:7px;padding:4px 7px;border-bottom:1px solid #E2E8F0;flex:1;'>" &
          "<img src='" & [_foto] & "' style='width:28px;height:28px;border-radius:50%;border:2px solid " & _vc & ";object-fit:cover;flex-shrink:0;'/>" &
          "<div style='min-width:0;flex:1;'>" &
            "<div style='font-size:11px;font-weight:800;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>" & [_nom] & "</div>" &
            "<div style='display:flex;justify-content:space-between;font-size:10px;color:#334155;margin-top:1px;'><span><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b> / " & FORMAT(DIVIDE([_mt],1000000,0),"#,##0.0") & "M</span><b style='color:" & _vc & ";'>" & FORMAT([_cp],"0.0%") & "</b></div>" &
          "</div>" &
        "</div>",
        "",
        [_v], DESC
    )

VAR _top5Prd =
    CONCATENATEX(
        TOPN(5, FILTER(ADDCOLUMNS(VALUES(Dim_Productos[Producto]), "_v", [Ventas Netas], "_mg", [% Margen], "_rot", COALESCE(CALCULATE(MIN(Dim_Productos[Rotacion_ABC])), "A")), [_v] > 0), [_v], DESC),
        VAR _mc = IF([_mg] >= 0.27, "#059669", IF([_mg] >= 0.22, "#D97706", "#DC2626"))
        RETURN
        "<div style='padding:5px 8px;border-bottom:1px solid #E2E8F0;flex:1;display:flex;flex-direction:column;justify-content:center;'>" &
          "<div style='font-size:11px;font-weight:800;color:#0F172A;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;'>📦 " & Dim_Productos[Producto] & "</div>" &
          "<div style='display:flex;justify-content:space-between;font-size:10.5px;color:#334155;margin-top:2px;'><b>RD$ " & FORMAT(DIVIDE([_v],1000000,0),"#,##0.0") & "M</b><span style='color:" & _mc & ";font-weight:900;'>Mg " & FORMAT([_mg],"0.0%") & " · " & [_rot] & "</span></div>" &
        "</div>",
        "",
        [_v], DESC
    )

RETURN
"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;padding:0;box-sizing:border-box;font-family:Segoe UI,system-ui,sans-serif;background:#FFFFFF;border:3px solid #0F172A;border-radius:12px;overflow:hidden;display:flex;flex-direction:column;'>" &
  "<div style='background:linear-gradient(90deg,#0F172A 0%,#1E3A8A 100%);color:#FFF;padding:10px 14px;display:flex;justify-content:space-between;align-items:center;flex-shrink:0;'>" &
    "<div>" &
      "<div style='font-size:15px;font-weight:900;letter-spacing:0.3px;'>📋 RESUMEN EJECUTIVO NARRATIVO 360°</div>" &
      "<div style='font-size:11px;color:#E2E8F0;margin-top:2px;'>" & _ctxProv & " · <b>" & FORMAT([Clientes Activos],"#,##0") & " Clientes</b> · <b>" & FORMAT([Total Facturas],"#,##0") & " e-CF</b></div>" &
    "</div>" &
    "<div style='background:" & _cpCol & ";color:#FFF;font-size:12px;font-weight:900;padding:5px 12px;border-radius:7px;'>" & _cpBadge & " (" & FORMAT(_cp,"0.0%") & ")</div>" &
  "</div>" &

  "<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:8px;padding:8px 12px;background:#F1F5F9;border-bottom:1.5px solid #CBD5E1;flex-shrink:0;'>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid #1E3A8A;border-radius:7px;padding:6px 10px;'><div style='font-size:9.5px;font-weight:800;color:#475569;'>💰 VENTAS NETAS</div><div style='font-size:17px;font-weight:900;color:#0F172A;'>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</div></div>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid " & _cpCol & ";border-radius:7px;padding:6px 10px;'><div style='font-size:9.5px;font-weight:800;color:#475569;'>🎯 META COMERCIAL</div><div style='font-size:17px;font-weight:900;color:" & _cpCol & ";'>RD$ " & FORMAT(DIVIDE(_mt,1000000,0),"#,##0.0") & "M</div></div>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid #7C3AED;border-radius:7px;padding:6px 10px;'><div style='font-size:9.5px;font-weight:800;color:#475569;'>📊 MARGEN BRUTO</div><div style='font-size:17px;font-weight:900;color:#5B21B6;'>" & FORMAT(_mg,"0.0%") & "</div></div>" &
    "<div style='background:#FFF;border:1.5px solid #CBD5E1;border-left:5px solid #059669;border-radius:7px;padding:6px 10px;'><div style='font-size:9.5px;font-weight:800;color:#475569;'>🚛 OTIF / 🏦 COBRO</div><div style='font-size:16px;font-weight:900;color:#047857;'>" & FORMAT(_otif,"0.0%") & " / " & FORMAT(_rec,"0.0%") & "</div></div>" &
  "</div>" &

  "<div style='padding:8px 14px;background:#FFFBEB;border-bottom:1.5px solid #FDE68A;font-size:11.5px;line-height:1.4;color:#0F172A;flex-shrink:0;'>" &
    "<b>🧠 DIAGNÓSTICO NARRATIVO:</b> En <b>" & _ctxProv & "</b> las ventas suman <b style='color:#1E3A8A;'>RD$ " & FORMAT(DIVIDE(_v,1000000,0),"#,##0.0") & "M</b> vs meta de <b>RD$ " & FORMAT(DIVIDE(_mt,1000000,0),"#,##0.0") & "M</b> (<b style='color:" & _cpCol & ";'>" & FORMAT(_cp,"0.0%") & "</b>) con margen de <b>" & FORMAT(_mg,"0.0%") & "</b>. " &
    "Lideran: cliente <b>🏢 " & _top1Cli & "</b>, vendedor <b>🏆 " & _top1Ven & "</b> y SKU <b>📦 " & _top1Prd & "</b>. " &
    "Mora activa: <b style='color:" & IF(_mor>0,"#DC2626","#059669") & ";'>RD$ " & FORMAT(DIVIDE(_mor,1000000,0),"#,##0.0") & "M</b>." &
  "</div>" &

  "<div style='display:grid;grid-template-columns:1fr 1.18fr 1fr;gap:8px;padding:8px 12px;flex:1;min-height:0;'>" &
    "<div style='border:1.5px solid #CBD5E1;border-radius:8px;overflow:hidden;display:flex;flex-direction:column;'>" &
      "<div style='background:#1E3A8A;color:#FFF;padding:5px 8px;font-size:11px;font-weight:900;flex-shrink:0;'>🏢 TOP 5 CLIENTES</div>" &
      "<div style='display:flex;flex-direction:column;flex:1;'>" & _top5Cli & "</div>" &
    "</div>" &
    "<div style='border:1.5px solid #CBD5E1;border-radius:8px;overflow:hidden;display:flex;flex-direction:column;'>" &
      "<div style='background:#047857;color:#FFF;padding:5px 8px;font-size:11px;font-weight:900;flex-shrink:0;'>🧑‍💼 TOP 5 VENDEDORES (META)</div>" &
      "<div style='display:flex;flex-direction:column;flex:1;'>" & _top5Ven & "</div>" &
    "</div>" &
    "<div style='border:1.5px solid #CBD5E1;border-radius:8px;overflow:hidden;display:flex;flex-direction:column;'>" &
      "<div style='background:#6D28D9;color:#FFF;padding:5px 8px;font-size:11px;font-weight:900;flex-shrink:0;'>📦 TOP 5 PRODUCTOS</div>" &
      "<div style='display:flex;flex-direction:column;flex:1;'>" & _top5Prd & "</div>" &
    "</div>" &
  "</div>" &

  "<div style='background:#0F172A;color:#F8FAFC;padding:6px 14px;font-size:10.5px;font-weight:800;display:flex;justify-content:space-between;flex-shrink:0;'>" &
    "<span>🇩🇴 DGII e-CF Activo · Cuadre Ventas=Cobros Diff 0.00</span>" &
    "<span>ERP_CRM_CONSUMO_RD_PRO · Storytelling 360°</span>" &
  "</div>" &
"</div>" """
    ))

    return "\n".join(blocks) + "\n"


def upgrade_existing_tooltips_fullbleed(content: str) -> str:
    """Actualiza solo el contenedor raíz de los 4 tooltips HD existentes a Full-Bleed + fuentes más claras."""
    replacements = [
        (
            "\"<div style='font-family:Segoe UI,sans-serif;width:100%;height:100%;background:#FFF;border:2px solid #0F172A;border-top:6px solid \" & _col & \";border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;'>\"",
            "\"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;font-family:Segoe UI,sans-serif;background:#FFF;border:2.5px solid #0F172A;border-top:7px solid \" & _col & \";border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;'>\"",
        ),
        (
            "\"<div style='font-family:Segoe UI,sans-serif;width:100%;height:100%;background:#FFF;border:2px solid #0F172A;border-top:6px solid #1E3A8A;border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;'>\"",
            "\"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;font-family:Segoe UI,sans-serif;background:#FFF;border:2.5px solid #0F172A;border-top:7px solid #1E3A8A;border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;'>\"",
        ),
        (
            "\"<div style='font-family:Segoe UI,sans-serif;width:100%;height:100%;background:#FFF;border:2px solid #0F172A;border-top:6px solid #7C3AED;border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;'>\"",
            "\"<div style='position:fixed;inset:0;width:100%;height:100%;margin:0;font-family:Segoe UI,sans-serif;background:#FFF;border:2.5px solid #0F172A;border-top:7px solid #7C3AED;border-radius:10px;padding:14px 16px;box-sizing:border-box;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;'>\"",
        ),
        (
            "font-size:14px;font-weight:800;",
            "font-size:16px;font-weight:900;",
        ),
        (
            "font-size:9px;color:#64748B;font-weight:700;",
            "font-size:10.5px;color:#475569;font-weight:800;",
        ),
    ]
    for old, new in replacements:
        content = content.replace(old, new)
    return content


def inject_measures_tmdl():
    with open(MEDIDAS_TMDL, "r", encoding="utf-8") as f:
        content = f.read()

    for mname in ADV_MEASURE_NAMES:
        q = re.escape(f"'{mname}'")
        nq = re.escape(mname)
        pat = re.compile(rf"(?m)^\tmeasure (?:{q}|{nq}) =.*?(?=^\t(?:measure |column |partition |annotation ))", re.S)
        content = pat.sub("", content)

    content = upgrade_existing_tooltips_fullbleed(content)

    new_block = build_new_dax_measures()
    anchor = "\tcolumn _Dummy"
    if anchor not in content:
        raise RuntimeError("No se encontró '\tcolumn _Dummy' en _Medidas.tmdl")

    updated = content.replace(anchor, new_block + "\n" + anchor, 1)
    with open(MEDIDAS_TMDL, "w", encoding="utf-8", newline="\n") as f:
        f.write(updated)
    print(f"[OK] Medidas DAX v2.0 Full-Bleed inyectadas en {MEDIDAS_TMDL}")


def create_new_pages_and_tooltip():
    # ==================== PÁGINA 6: 🗺️ 06. Geo-Mapas & Cruces ====================
    p6_visuals = make_sidebar_8([
        ("sl6_anio", "Dim_Calendario", "Anio", "🗓️ Año"),
        ("sl6_reg", "Dim_Geografia_RD", "Macro_Region", "🗺️ Macro-Región"),
        ("sl6_cat", "Dim_Productos", "Categoria", "🏷️ Categoría"),
        ("sl6_seg", "Dim_Clientes", "Segmento_Comercial", "🏪 Segmento"),
    ]) + [
        make_html_visual("p6_kpi_board", 252, 12, 1656, 122, 1000, "HTML_KPI_GeoMapas_1x6"),
        make_slicer_tiles("p6_tiles_reg", 252, 140, 960, 42, 1050, "Dim_Geografia_RD", "Macro_Region"),
        make_slicer_tiles("p6_tiles_seg", 1222, 140, 686, 42, 1051, "Dim_Clientes", "Segmento_Comercial"),
        make_html_visual("p6_insight", 252, 188, 1656, 44, 1001, "HTML_Insight_GeoMapas"),
        make_map_visual(
            "p6_map_rd", 252, 240, 822, 412, 2000,
            "Dim_Geografia_RD", "Provincia", "Latitud_Centro", "Longitud_Centro", "Ventas Netas",
            "🗺️ Mapa Interactivo RD (32 Provincias GPS) — Clic filtra toda la página",
            subtitle="Coordenadas reales Lat/Lon · Pasa el cursor → Briefing Ejecutivo Narrativo 360°",
            tooltip_page="tooltip_resumen_ejecutivo",
        ),
        make_html_visual("p6_geo_svg_cruces", 1084, 240, 824, 412, 2001, "HTML_Geo_Mapa_SVG_Cruces", transparent=True),
        make_scatter_visual(
            "p6_scatter_geo", 252, 662, 720, 406, 2002,
            "Dim_Geografia_RD", "Provincia", "Dim_Geografia_RD", "Macro_Region",
            "Distancia Media CEDIS (Km)", "% OTIF Entregas", "Ventas Netas",
            "🚛 Cruce Logístico: Distancia CEDIS (Km) vs % OTIF (Tamaño = Ventas)",
            subtitle="Clic en cualquier burbuja filtra el Radar y la Matriz · Hover → Briefing 360°",
            tooltip_page="tooltip_resumen_ejecutivo",
        ),
        make_table(
            "p6_tbl_geo_cruces", 982, 662, 926, 406, 3000,
            [
                _col_proj("Dim_Geografia_RD", "Provincia", "📍 Provincia"),
                _col_proj("Dim_Geografia_RD", "Macro_Region", "🗺️ Región"),
                _meas_proj("Ventas Netas", "💰 Ventas"),
                _meas_proj("% Cumplimiento Meta", "🎯 Meta %"),
                _meas_proj("% Margen", "📊 Mg %"),
                _meas_proj("% OTIF Entregas", "✅ OTIF"),
                _meas_proj("% Recuperacion Cartera", "🏦 Cobro"),
                _meas_proj("Semaforo Meta", "🚦 Estado"),
            ],
            "📊 Matriz Territorial de Cruces (Clic en fila filtra Mapa & Radar)",
            subtitle="Pasa el cursor sobre cualquier provincia → Tooltip Resumen Ejecutivo Narrativo 360°",
            tooltip_page="tooltip_resumen_ejecutivo",
        ),
    ]

    # ==================== PÁGINA 7: 🔬 07. Heatmap & Clusters ====================
    p7_visuals = make_sidebar_8([
        ("sl7_anio", "Dim_Calendario", "Anio", "🗓️ Año"),
        ("sl7_reg", "Dim_Geografia_RD", "Macro_Region", "🗺️ Macro-Región"),
        ("sl7_cat", "Dim_Productos", "Categoria", "🏷️ Categoría"),
        ("sl7_pago", "Fact_Gestion_Cobros", "Tipo_Pago", "💳 Tipo Pago"),
    ]) + [
        make_html_visual("p7_kpi_board", 252, 12, 1656, 122, 1000, "HTML_KPI_Analitica_Avanzada_1x6"),
        make_slicer_tiles("p7_tiles_cat", 252, 140, 1080, 42, 1050, "Dim_Productos", "Categoria"),
        make_slicer_tiles("p7_tiles_pago", 1342, 140, 566, 42, 1051, "Fact_Gestion_Cobros", "Tipo_Pago"),
        make_html_visual("p7_insight", 252, 188, 1656, 44, 1001, "HTML_Insight_Analitica_Clusters"),
        make_html_visual("p7_heatmap_html", 252, 240, 880, 412, 2000, "HTML_Heatmap_Region_Categoria", transparent=True),
        make_html_visual("p7_clusters_html", 1142, 240, 766, 412, 2001, "HTML_Clusters_Ventas_Pagos", transparent=True),
        make_scatter_visual(
            "p7_scatter_clientes", 252, 662, 750, 406, 2002,
            "Dim_Clientes", "Tipo_Negocio", "Dim_Clientes", "Segmento_Comercial",
            "% Recuperacion Cartera", "Ventas Netas", "Cartera Pendiente CxC",
            "💎 Dispersión: % Cobranza vs Ventas por Canal (Clic filtra Heatmap y Clusters)",
            subtitle="Tamaño = Cartera Pendiente CxC · Hover → Briefing Ejecutivo Narrativo 360°",
            tooltip_page="tooltip_resumen_ejecutivo",
        ),
        make_table(
            "p7_tbl_clusters_pagos", 1012, 662, 896, 406, 3000,
            [
                _col_proj("Dim_Clientes", "Cliente", "🏢 Cliente"),
                _col_proj("Dim_Clientes", "Tipo_Negocio", "🏪 Canal"),
                _meas_proj("Ventas Netas", "💰 Ventas"),
                _meas_proj("Monto Cobrado CxC", "🏦 Cobrado"),
                _meas_proj("Cartera en Mora", "🔴 Mora"),
                _meas_proj("% Recuperacion Cartera", "📊 Recup.%"),
                _meas_proj("Cluster Pago-Venta Cliente", "🤖 Cluster"),
            ],
            "🤖 Cartera Segmentada por Cluster Ventas × Pagos × Mora (5,000 Clientes)",
            subtitle="Clic en cualquier cliente filtra los paneles · Hover → Tooltip Cliente HD",
            tooltip_page="tooltip_cliente",
        ),
    ]

    # ==================== PÁGINA 8: 🎯 08. Cuadrante Vendedores ====================
    p8_visuals = make_sidebar_8([
        ("sl8_anio", "Dim_Calendario", "Anio", "🗓️ Año"),
        ("sl8_reg", "Dim_Geografia_RD", "Macro_Region", "🗺️ Macro-Región"),
        ("sl8_sup", "Dim_Supervisores", "Supervisor", "👔 Supervisor"),
        ("sl8_fuerza", "Dim_Vendedores", "Tipo_Fuerza", "🛵 Fuerza Venta"),
    ]) + [
        make_html_visual("p8_kpi_board", 252, 12, 1656, 122, 1000, "HTML_KPI_Cuadrante_Vendedores_1x6"),
        make_slicer_tiles("p8_tiles_reg", 252, 140, 890, 42, 1050, "Dim_Geografia_RD", "Macro_Region"),
        make_slicer_tiles("p8_tiles_fuerza", 1152, 140, 410, 42, 1051, "Dim_Vendedores", "Tipo_Fuerza"),
        make_slicer_tiles("p8_tiles_anio", 1572, 140, 336, 42, 1052, "Dim_Calendario", "Anio"),
        make_html_visual("p8_insight", 252, 188, 1656, 44, 1001, "HTML_Insight_Cuadrante_Vendedores"),
        make_html_visual("p8_cuadrante_2x2", 252, 240, 1156, 828, 2000, "HTML_Cuadrante_Vendedores_4Partes", transparent=True),
        make_chart(
            "p8_bar_fuerza", "clusteredBarChart", 1418, 240, 490, 294, 2001,
            "Dim_Vendedores", "Macro_Region", ["Ventas Netas", "Meta Comercial"],
            "📊 Ventas vs Meta por Región (Clic filtra Cuadrante)",
            subtitle="Hover → Briefing Ejecutivo Narrativo 360°",
            tooltip_page="tooltip_resumen_ejecutivo", show_labels=False,
        ),
        make_table(
            "p8_tbl_vendedores_cuadrante", 1418, 544, 490, 524, 3000,
            [
                _col_proj("Dim_Vendedores", "Foto_URL", "🖼️"),
                _col_proj("Dim_Vendedores", "Vendedor", "👤 Vendedor"),
                _meas_proj("Ventas Netas", "💰 Ventas"),
                _meas_proj("% Cumplimiento Meta", "🎯 Meta%"),
                _meas_proj("Cuadrante Vendedor", "🚦 Cuadrante"),
            ],
            "👥 Ranking Completo (Clic aísla en Cuadrante 2×2)",
            subtitle="Pasa el cursor → Tooltip Vendedor HD con foto",
            tooltip_page="tooltip_vendedor",
        ),
    ]

    new_pages = [
        ("page_06_geomapas", "🗺️ 06. Geo-Mapas & Cruces", p6_visuals),
        ("page_07_analitica_clusters", "🔬 07. Heatmap & Clusters", p7_visuals),
        ("page_08_cuadrante_vendedores", "🎯 08. Cuadrante Vendedores", p8_visuals),
    ]

    import shutil
    for pid, dname, visuals in new_pages:
        pdir = os.path.join(PAGES_DIR, pid)
        if os.path.isdir(pdir):
            shutil.rmtree(pdir)
        vdir = os.path.join(pdir, "visuals")
        os.makedirs(vdir, exist_ok=True)
        with open(os.path.join(pdir, "page.json"), "w", encoding="utf-8") as f:
            json.dump({
                "$schema": SCHEMA_PAGE,
                "name": pid,
                "displayName": dname,
                "displayOption": "FitToPage",
                "height": 1080,
                "width": 1920,
                "objects": {"background": [{"properties": {"color": _color("#F1F5F9"), "transparency": _lit("0D")}}]},
            }, f, indent=2, ensure_ascii=False)
        for v in visuals:
            vd = os.path.join(vdir, v["name"])
            os.makedirs(vd, exist_ok=True)
            with open(os.path.join(vd, "visual.json"), "w", encoding="utf-8") as f:
                json.dump(v, f, indent=2, ensure_ascii=False)
        print(f"[OK] Página actualizada: {pid} ({dname}) con {len(visuals)} visuales")

    # ==================== TOOLTIP HD NARRATIVO (780x560 FULL-BLEED) ====================
    tid = "tooltip_resumen_ejecutivo"
    tdir = os.path.join(PAGES_DIR, tid)
    if os.path.isdir(tdir):
        shutil.rmtree(tdir)
    tvdir = os.path.join(tdir, "visuals", f"{tid}_card")
    os.makedirs(tvdir, exist_ok=True)
    with open(os.path.join(tdir, "page.json"), "w", encoding="utf-8") as f:
        json.dump({
            "$schema": SCHEMA_PAGE,
            "name": tid,
            "displayName": "📋 Tooltip Resumen Ejecutivo",
            "displayOption": "ActualSize",
            "height": 560,
            "width": 780,
            "visibility": "HiddenInViewMode",
            "type": "Tooltip",
        }, f, indent=2, ensure_ascii=False)
    t_vis = make_html_visual(f"{tid}_card", 0, 0, 780, 560, 1000, "HTML_Tooltip_Resumen_Ejecutivo", transparent=True)
    with open(os.path.join(tvdir, "visual.json"), "w", encoding="utf-8") as f:
        json.dump(t_vis, f, indent=2, ensure_ascii=False)
    print(f"[OK] Tooltip Narrativo actualizado: {tid} (780x560 Full-Bleed)")

    # Mantener orden limpio en pages.json
    with open(PAGES_JSON, "r", encoding="utf-8") as f:
        pj = json.load(f)
    order = pj.get("pageOrder", [])
    for pid, _, _ in new_pages:
        if pid in order:
            order.remove(pid)
    if tid in order:
        order.remove(tid)
    first_tt_idx = next((i for i, p in enumerate(order) if p.startswith("tooltip_")), len(order))
    for offset, (pid, _, _) in enumerate(new_pages):
        order.insert(first_tt_idx + offset, pid)
    order.append(tid)
    pj["pageOrder"] = order
    with open(PAGES_JSON, "w", encoding="utf-8") as f:
        json.dump(pj, f, indent=2, ensure_ascii=False)
    print(f"[OK] pages.json verificado ({len(order)} páginas)")


if __name__ == "__main__":
    inject_measures_tmdl()
    create_new_pages_and_tooltip()
