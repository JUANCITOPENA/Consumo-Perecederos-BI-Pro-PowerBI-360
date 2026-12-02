# -*- coding: utf-8 -*-
"""
Módulo PBIP-3 (v2.0 Premium Layout & Zero-Frown):
Generador Modular PBIR (definition/pages/, visuals/, report.json)
Mejoras críticas v2.0:
  1. Fix definitivo Frown TableExInteractionManager (isMeasure):
     - Todas las proyecciones (Column y Measure) llevan "active": true.
     - Cada visual lleva su filterConfig limpio y tipado (Categorical / Advanced).
  2. Fix definitivo Tooltips HD:
     - visualTooltip.type = "'ReportPage'" (estándar Power BI 2.160+).
     - Páginas Tooltip 520x340 con visual HTML a tamaño completo (x:0, y:0, w:520, h:340).
  3. Respiración, Márgenes y Padding Ejecutivo (1920x1080 Cero Scroll):
     - Sidebar vertical ampliado (x:16, w:224) con cellPadding: 10D y 4 slicers espaciados.
     - Separación uniforme de 18px entre todos los gráficos y tarjetas Bento.
     - Gráficos de barras con medidas DAX Top 10 (cero encimamiento de 32/50 barras).
     - Gráficos de líneas temporales sin etiquetas saturadas + marcadores y grosor 3px.
     - Tablas con rowPadding: 7D, imageHeight: 34D, encabezados oscuros #0F172A,
       filas alternas limpias, totales destacados y columnas bien proporcionadas.
"""

import os
import json
import uuid
import shutil
import hashlib

SCHEMA_VISUAL = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.12.0/schema.json"
SCHEMA_PAGE = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/2.1.0/schema.json"
SCHEMA_PAGES = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.1.0/schema.json"
SCHEMA_REPORT = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/3.3.0/schema.json"
HTML_VISUAL_TYPE = "htmlContent443BE3AD55E043BF878BED274D3A6855"

REF_THEME_PATH = r"C:\Users\User\Desktop\PROBABDO MODELO RELACIONAL POWER BI CARPETA\Retail_Alimentos_Cockpit_360.Report\StaticResources\SharedResources\BaseThemes\CY25SU11.json"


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
    """Genera filterConfig limpio para evitar TypeError en TableExInteractionManager."""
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
                "fontColor": _color("#64748B"),
            }
        }]

    vco["padding"] = [{
        "properties": {
            "top": _lit("10D"),
            "bottom": _lit("10D"),
            "left": _lit("12D"),
            "right": _lit("12D"),
        }
    }]
    vco["background"] = [{"properties": {"show": _lit("true"), "color": _color("#FFFFFF"), "transparency": _lit("0D")}}]
    if border:
        vco["border"] = [{"properties": {"show": _lit("true"), "color": _color("#E2E8F0"), "radius": _lit("12D")}}]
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


def make_html_visual(name: str, x: float, y: float, w: float, h: float, z: int, measure_name: str, transparent: bool = True) -> dict:
    vco = {
        "title": [{"properties": {"show": _lit("false")}}],
        "background": [{"properties": {"show": _lit("false" if transparent else "true")}}],
        "border": [{"properties": {"show": _lit("false")}}],
    }
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": HTML_VISUAL_TYPE,
            "query": {"queryState": {"content": {"projections": [_meas_proj(measure_name)]}}},
            "objects": {
                "compatibility": [{"properties": {"legacyRendering": _lit("false")}}]
            },
            "visualContainerObjects": vco,
        },
    }


def make_nav_vertical(name: str, x: float, y: float, w: float, h: float, z: int) -> dict:
    return {
        "$schema": SCHEMA_VISUAL,
        "name": name,
        "position": {"x": x, "y": y, "z": z, "height": h, "width": w},
        "visual": {
            "visualType": "pageNavigator",
            "objects": {
                "pages": [{"properties": {"showHiddenPages": _lit("false"), "showTooltipPages": _lit("false")}}],
                "layout": [{
                    "properties": {
                        "orientation": _lit("1D"),  # Vertical
                        "cellPadding": _lit("10D"),
                    }
                }],
                "shape": [{"properties": {"tileShape": _lit("'roundedRectangle'"), "roundEdge": _lit("10D")}}],
                "text": [
                    {
                        "properties": {
                            "fontColor": _color("#0F172A"),
                            "fontSize": _lit("9.5D"),
                            "bold": _lit("true"),
                            "horizontalAlignment": _lit("'left'"),
                            "leftMargin": _lit("10D"),
                        },
                        "selector": {"id": "default"},
                    },
                    {
                        "properties": {
                            "fontColor": _color("#FFFFFF"),
                            "fontSize": _lit("9.5D"),
                            "bold": _lit("true"),
                            "horizontalAlignment": _lit("'left'"),
                            "leftMargin": _lit("10D"),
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
                "title": [{"properties": {"show": _lit("true"), "text": _lit("'🧭 NAVEGACIÓN'"), "fontSize": _lit("9.5D"), "bold": _lit("true"), "fontColor": _color("#475569")}}],
                "padding": [{"properties": {"top": _lit("10D"), "bottom": _lit("10D"), "left": _lit("10D"), "right": _lit("10D")}}],
                "background": [{"properties": {"show": _lit("true"), "color": _color("#FFFFFF")}}],
                "border": [{"properties": {"show": _lit("true"), "color": _color("#E2E8F0"), "radius": _lit("12D")}}],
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
                        "fontColor": _color("#334155"),
                        "textSize": _lit("9D"),
                        "bold": _lit("true"),
                    }
                }],
                "items": [{"properties": {"fontColor": _color("#0F172A"), "textSize": _lit("9.5D")}}],
            },
            "visualContainerObjects": {
                "title": [{"properties": {"show": _lit("false")}}],
                "padding": [{"properties": {"top": _lit("6D"), "bottom": _lit("6D"), "left": _lit("10D"), "right": _lit("10D")}}],
                "background": [{"properties": {"show": _lit("true"), "color": _color("#FFFFFF")}}],
                "border": [{"properties": {"show": _lit("true"), "color": _color("#CBD5E1"), "radius": _lit("10D")}}],
            },
        },
        "filterConfig": _build_filter_config(name, [pr]),
    }


def make_chart(name: str, vtype: str, x: float, y: float, w: float, h: float, z: int,
               cat_entity: str, cat_col: str, measures: list, title: str,
               subtitle: str = None, tooltip_page: str = None,
               show_labels: bool = True, legend_show: bool = True) -> dict:
    c_proj = _col_proj(cat_entity, cat_col)
    y_projs = [_meas_proj(m) for m in measures]
    qs = {
        "Category": {"projections": [c_proj]},
        "Y": {"projections": y_projs},
    }
    objs = {
        "labels": [{
            "properties": {
                "show": _lit("true" if show_labels else "false"),
                "fontSize": _lit("8.5D"),
                "color": _color("#1E293B"),
                "enableBackground": _lit("false"),
            }
        }],
        "legend": [{
            "properties": {
                "show": _lit("true" if (legend_show and len(measures) > 1) else "false"),
                "position": _lit("'Top'"),
                "fontSize": _lit("9D"),
                "showTitle": _lit("false"),
            }
        }],
        "categoryAxis": [{
            "properties": {
                "showAxisTitle": _lit("false"),
                "fontSize": _lit("8.5D"),
                "labelColor": _color("#475569"),
            }
        }],
        "valueAxis": [{
            "properties": {
                "showAxisTitle": _lit("false"),
                "fontSize": _lit("8.5D"),
                "labelColor": _color("#64748B"),
                "gridlineShow": _lit("true"),
                "gridlineColor": _color("#F1F5F9"),
            }
        }],
    }

    if vtype == "lineChart":
        objs["lineStyles"] = [{"properties": {"strokeWidth": _lit("3D"), "showMarker": _lit("true"), "markerSize": _lit("4D")}}]
    elif vtype == "donutChart":
        qs = {
            "Category": {"projections": [c_proj]},
            "Y": {"projections": [y_projs[0]]},
        }
        objs = {
            "labels": [{"properties": {"show": _lit("true"), "labelStyle": _lit("'Data value, percent of total'"), "fontSize": _lit("8.5D")}}],
            "legend": [{"properties": {"show": _lit("true"), "position": _lit("'Bottom'"), "fontSize": _lit("8.5D"), "showTitle": _lit("false")}}],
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
                        "imageHeight": _lit("34D"),
                    }
                }],
            },
            "visualContainerObjects": _card_container(title=title, subtitle=subtitle, tooltip_page=tooltip_page),
        },
        "filterConfig": _build_filter_config(name, projections),
    }


def _sidebar_visuals(slicers_spec: list) -> list:
    """Sidebar vertical izquierdo ampliado con respiración y padding generoso (x: 16..240)."""
    vis = [
        make_html_visual("sb_brand", 16, 16, 224, 102, 500, "HTML_Sidebar_Brand", transparent=True),
        make_nav_vertical("sb_nav_vertical", 16, 132, 224, 362, 501),
    ]
    y_cur = 510
    for idx, (s_id, ent, col, lbl) in enumerate(slicers_spec[:4]):
        vis.append(make_slicer_dropdown(s_id, 16, y_cur, 224, 68, 510 + idx, ent, col, lbl))
        y_cur += 82
    return vis


def generar_report_pbir(pbip_root: str, proj_name: str):
    rep_dir = os.path.join(pbip_root, f"{proj_name}.Report")
    def_dir = os.path.join(rep_dir, "definition")
    pages_dir = os.path.join(def_dir, "pages")
    theme_dir = os.path.join(rep_dir, "StaticResources", "SharedResources", "BaseThemes")
    os.makedirs(pages_dir, exist_ok=True)
    os.makedirs(theme_dir, exist_ok=True)

    # 1. Archivo raíz .pbip
    with open(os.path.join(pbip_root, f"{proj_name}.pbip"), "w", encoding="utf-8") as f:
        json.dump({
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
            "version": "1.0",
            "artifacts": [{"report": {"path": f"{proj_name}.Report"}}],
            "settings": {},
        }, f, indent=2)

    # 2. .platform
    with open(os.path.join(rep_dir, ".platform"), "w", encoding="utf-8") as f:
        json.dump({
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
            "metadata": {"type": "Report", "displayName": proj_name},
            "config": {"version": "2.0", "logicalId": str(uuid.uuid4())},
        }, f, indent=2)

    # 3. definition.pbir
    with open(os.path.join(rep_dir, "definition.pbir"), "w", encoding="utf-8") as f:
        json.dump({
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
            "version": "4.0",
            "datasetReference": {"byPath": {"path": f"../{proj_name}.SemanticModel"}},
        }, f, indent=2)

    # 4. definition/version.json
    with open(os.path.join(def_dir, "version.json"), "w", encoding="utf-8") as f:
        json.dump({
            "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/versionMetadata/1.0.0/schema.json",
            "version": "2.0.0",
        }, f, indent=2)

    # 5. Tema base oficial CY25SU11.json
    if os.path.exists(REF_THEME_PATH):
        shutil.copy2(REF_THEME_PATH, os.path.join(theme_dir, "CY25SU11.json"))
    else:
        with open(os.path.join(theme_dir, "CY25SU11.json"), "w", encoding="utf-8") as f:
            json.dump({"name": "CY25SU11", "dataColors": ["#1E3A8A", "#10B981", "#F59E0B", "#EF4444", "#7C3AED", "#0EA5E9"]}, f, indent=2)

    # 6. definition/report.json
    with open(os.path.join(def_dir, "report.json"), "w", encoding="utf-8") as f:
        json.dump({
            "$schema": SCHEMA_REPORT,
            "themeCollection": {
                "baseTheme": {
                    "name": "CY25SU11",
                    "reportVersionAtImport": {"visual": "2.4.0", "report": "3.0.0", "page": "2.3.0"},
                    "type": "SharedResources",
                }
            },
            "objects": {"section": [{"properties": {"verticalAlignment": _lit("'Top'")}}]},
            "publicCustomVisuals": [HTML_VISUAL_TYPE],
            "resourcePackages": [{
                "name": "SharedResources",
                "type": "SharedResources",
                "items": [{"name": "CY25SU11", "path": "BaseThemes/CY25SU11.json", "type": "BaseTheme"}],
            }],
            "settings": {
                "useStylableVisualContainerHeader": True,
                "exportDataMode": "AllowSummarized",
                "defaultDrillFilterOtherVisuals": True,
                "allowChangeFilterTypes": True,
                "useEnhancedTooltips": True,
                "useDefaultAggregateDisplayName": True,
            },
        }, f, indent=2)

    # ==========================================================================
    # LAYOUT ESPACIOSO 1920x1080 (Área útil x: 258..1904 = 1,646px · gap: 18px)
    # ==========================================================================
    pages_spec = []

    # --- PÁGINA 1: 📊 01. Ejecutivo & Ventas ---
    p1_visuals = _sidebar_visuals([
        ("sl1_anio", "Dim_Calendario", "Anio", "🗓️ Año"),
        ("sl1_reg", "Dim_Geografia_RD", "Macro_Region", "🗺️ Macro-Región"),
        ("sl1_cat", "Dim_Productos", "Categoria", "🏷️ Categoría"),
        ("sl1_neg", "Dim_Clientes", "Segmento_Comercial", "🏪 Segmento"),
    ]) + [
        make_html_visual("p1_kpi_board", 258, 16, 1646, 126, 1000, "HTML_KPI_Comercial_1x6"),
        make_html_visual("p1_insight", 258, 156, 1646, 48, 1001, "HTML_Insight_Comercial"),
        make_chart("p1_line_ventas_meta", "lineChart", 258, 220, 620, 396, 2000,
                   "Dim_Calendario", "Anio_Mes", ["Ventas Netas", "Meta Comercial"],
                   "📈 Evolución Mensual: Ventas Netas vs Meta",
                   subtitle="Estacionalidad RD 2024–2026 (RD$)", show_labels=False),
        make_chart("p1_bar_provincias", "clusteredBarChart", 896, 220, 540, 396, 2001,
                   "Dim_Geografia_RD", "Provincia", ["Ventas Top 10 Provincias"],
                   "🗺️ Top 10 Provincias por Ventas Netas",
                   subtitle="Concentración de mercado sobre 32 demarcaciones RD", show_labels=True),
        make_chart("p1_donut_negocio", "donutChart", 1454, 220, 450, 396, 2002,
                   "Dim_Clientes", "Segmento_Comercial", ["Ventas Netas"],
                   "🏪 Cuota por Segmento",
                   subtitle="Mix B2B, Mayorista, Retail y Tradicional"),
        make_chart("p1_col_categoria", "clusteredColumnChart", 258, 634, 590, 430, 2003,
                   "Dim_Productos", "Categoria", ["Ventas Netas", "Margen Bruto"],
                   "🏷️ Ventas y Margen por Categoría",
                   subtitle="Pasa el cursor para detalle SKU", tooltip_page="tooltip_producto", show_labels=False),
        make_table("p1_tbl_productos_abc", 866, 634, 1038, 430, 3000, [
            _col_proj("Dim_Productos", "Producto", "📦 Producto"),
            _col_proj("Dim_Productos", "Categoria_Fiscal_DGII", "🇩🇴 DGII"),
            _meas_proj("Ventas Netas", "💰 Ventas Netas"),
            _meas_proj("% Margen", "📊 Margen %"),
            _meas_proj("% Cumplimiento Pedido-Factura", "🎯 Ped→Fac"),
            _meas_proj("Clase ABC Producto", "🚦 ABC Pareto"),
            _meas_proj("Semaforo Stock", "📦 Stock"),
        ], "📦 Matriz Maestra ABC de Productos (Pareto 80/20)",
           subtitle="Pasa el cursor sobre cualquier fila para abrir Tooltip Producto HD", tooltip_page="tooltip_producto"),
    ]
    pages_spec.append(("page_01_comercial", "📊 01. Ejecutivo & Ventas", p1_visuals))

    # --- PÁGINA 2: 🛰️ 02. CRM Preventa & GPS ---
    p2_visuals = _sidebar_visuals([
        ("sl2_anio", "Dim_Calendario", "Anio", "🗓️ Año"),
        ("sl2_reg", "Dim_Geografia_RD", "Macro_Region", "🗺️ Macro-Región"),
        ("sl2_sup", "Dim_Supervisores", "Supervisor", "👔 Supervisor"),
        ("sl2_fuerza", "Dim_Vendedores", "Tipo_Fuerza", "🛵 Fuerza Venta"),
    ]) + [
        make_html_visual("p2_kpi_board", 258, 16, 1646, 126, 1000, "HTML_KPI_CRM_Logistica_1x6"),
        make_html_visual("p2_insight", 258, 156, 1646, 48, 1001, "HTML_Insight_CRM_Logistica"),
        make_chart("p2_line_ped_fac", "lineChart", 258, 220, 540, 396, 2000,
                   "Dim_Calendario", "Anio_Mes", ["% Cumplimiento Pedido-Factura", "Fill Rate Estricto"],
                   "🎯 Pedidos → Facturación (85%–110%)",
                   subtitle="Cumplimiento total vs Fill Rate estricto mensual", show_labels=False),
        make_chart("p2_bar_vendedores", "clusteredBarChart", 816, 220, 540, 396, 2001,
                   "Dim_Vendedores", "Vendedor", ["Ventas Top 10 Vendedores", "Meta Top 10 Vendedores"],
                   "👥 Top 10 Vendedores vs Meta",
                   subtitle="Pasa el cursor → Tooltip Vendedor HD con foto", tooltip_page="tooltip_vendedor", show_labels=False),
        make_chart("p2_bar_choferes", "clusteredBarChart", 1374, 220, 530, 396, 2002,
                   "Dim_Choferes", "Chofer", ["OTIF Top 10 Choferes"],
                   "🚛 Top 10 Choferes por OTIF",
                   subtitle="Pasa el cursor → Tooltip Chofer HD con foto", tooltip_page="tooltip_chofer", show_labels=True),
        make_table("p2_tbl_vendedores_gps", 258, 634, 880, 430, 3000, [
            _col_proj("Dim_Vendedores", "Foto_URL", "🖼️"),
            _col_proj("Dim_Vendedores", "Vendedor", "👤 Vendedor"),
            _col_proj("Dim_Vendedores", "Codigo_Ruta", "🛣️ Ruta"),
            _meas_proj("Ventas Netas", "💰 Ventas"),
            _meas_proj("% Cumplimiento Meta", "🎯 Meta %"),
            _meas_proj("% Visitas Presenciales GPS", "🛰️ GPS %"),
            _meas_proj("Semaforo GPS", "🚦 Auditoría"),
        ], "🛰️ Auditoría Comercial & GPS Vendedores (50 Ruteros)",
           subtitle="Pasa el cursor sobre un vendedor → Tooltip Vendedor HD", tooltip_page="tooltip_vendedor"),
        make_table("p2_tbl_choferes_gps", 1156, 634, 748, 430, 3001, [
            _col_proj("Dim_Choferes", "Foto_URL", "🖼️"),
            _col_proj("Dim_Choferes", "Chofer", "🚛 Chofer"),
            _col_proj("Dim_Choferes", "Tipo_Ruta_Logistica", "🛣️ Ruta"),
            _meas_proj("Total Despachos", "📦 Env."),
            _meas_proj("% OTIF Entregas", "✅ OTIF"),
            _meas_proj("Semaforo OTIF", "🚦 Estado"),
        ], "🚛 Desempeño Flota & Choferes CEDIS (32 Unidades)",
           subtitle="Pasa el cursor sobre un chofer → Tooltip Chofer HD", tooltip_page="tooltip_chofer"),
    ]
    pages_spec.append(("page_02_crm_logistica", "🛰️ 02. CRM Preventa & GPS", p2_visuals))

    # --- PÁGINA 3: 🏭 03. Supply Chain & CxC ---
    p3_visuals = _sidebar_visuals([
        ("sl3_anio", "Dim_Calendario", "Anio", "🗓️ Año"),
        ("sl3_cat", "Dim_Productos", "Categoria", "🏷️ Categoría"),
        ("sl3_per", "Dim_Productos", "Clasificacion_Perecedero", "⏳ Perecedero"),
        ("sl3_reg", "Dim_Geografia_RD", "Macro_Region", "🗺️ Macro-Región"),
    ]) + [
        make_html_visual("p3_kpi_board", 258, 16, 1646, 126, 1000, "HTML_KPI_Supply_CxC_1x6"),
        make_html_visual("p3_insight", 258, 156, 1646, 48, 1001, "HTML_Insight_Supply_CxC"),
        make_chart("p3_col_produccion", "clusteredColumnChart", 258, 220, 610, 396, 2000,
                   "Dim_Calendario", "Anio_Mes", ["Unidades Planificadas Prod", "Unidades Producidas"],
                   "🏭 Producción Planificada vs Real",
                   subtitle="Seguimiento mensual de cumplimiento de planta", show_labels=False),
        make_chart("p3_bar_aging", "clusteredBarChart", 886, 220, 540, 396, 2001,
                   "Fact_Gestion_Cobros", "Rango_Antiguedad_Saldo", ["Cartera Pendiente CxC"],
                   "💳 Aging de Cartera CxC por Mora",
                   subtitle="Distribución del saldo pendiente por antigüedad (RD$)", show_labels=True),
        make_chart("p3_donut_stock", "donutChart", 1444, 220, 460, 396, 2002,
                   "Agg_Resumen_Inventario", "Status_Stock_Cierre", ["Stock Final Unidades"],
                   "📦 Estatus de Stock al Cierre",
                   subtitle="Semáforo sobre los 50 SKUs del catálogo"),
        make_table("p3_tbl_fefo", 258, 634, 854, 430, 3000, [
            _col_proj("Dim_Productos", "Producto", "📦 Producto"),
            _col_proj("Dim_Productos", "Rotacion_ABC", "⚡ Rot."),
            _meas_proj("Stock Final Unidades", "📊 Stock"),
            _meas_proj("Valor Inventario Costo", "💰 Costo"),
            _meas_proj("% Tasa Merma", "⏳ Merma"),
            _meas_proj("Semaforo Stock", "🚦 Alerta"),
        ], "⏳ Control FEFO, Merma y Alertas de Reorden",
           subtitle="Pasa el cursor → Tooltip Producto HD", tooltip_page="tooltip_producto"),
        make_table("p3_tbl_cxc_clientes", 1130, 634, 774, 430, 3001, [
            _col_proj("Dim_Clientes", "Cliente", "🏢 Cliente"),
            _col_proj("Dim_Clientes", "Provincia", "📍 Prov."),
            _meas_proj("Cartera Pendiente CxC", "💳 Pendiente"),
            _meas_proj("Cartera en Mora", "🔴 En Mora"),
            _meas_proj("% Recuperacion Cartera", "🏦 Recup.%"),
        ], "💳 Cartera CxC y Morosidad por Cliente",
           subtitle="Pasa el cursor → Tooltip Cliente HD", tooltip_page="tooltip_cliente"),
    ]
    pages_spec.append(("page_03_supply_cxc", "🏭 03. Supply Chain & CxC", p3_visuals))

    # --- PÁGINA 4: 🧠 04. Finanzas, ML & OKRs ---
    p4_visuals = _sidebar_visuals([
        ("sl4_anio", "Dim_Calendario", "Anio", "🗓️ Año"),
        ("sl4_reg", "Dim_Geografia_RD", "Macro_Region", "🗺️ Macro-Región"),
        ("sl4_dep", "Dim_Empleados_RRHH", "Departamento", "👥 Departamento"),
        ("sl4_camp", "Dim_Campanas_Marketing", "Canal_Marketing", "📣 Canal Mkt"),
    ]) + [
        make_html_visual("p4_kpi_board", 258, 16, 1646, 126, 1000, "HTML_KPI_Finanzas_ML_1x6"),
        make_html_visual("p4_insight", 258, 156, 1646, 48, 1001, "HTML_Insight_Finanzas_ML"),
        make_html_visual("p4_ml_cluster_svg", 258, 220, 814, 396, 2000, "HTML_ML_Cluster_Pareto_SVG", transparent=True),
        make_html_visual("p4_okr_pnl_svg", 1090, 220, 814, 396, 2001, "HTML_OKR_PnL_Waterfall_SVG", transparent=True),
        make_chart("p4_bar_nomina_dept", "clusteredBarChart", 258, 634, 620, 430, 2002,
                   "Dim_Empleados_RRHH", "Departamento", ["Costo Nomina Empresa", "Total Comisiones", "Total Horas Extras"],
                   "👥 Nómina RD, Comisiones y Horas Extras",
                   subtitle="Costo empresa total por departamento (RD$)", show_labels=False),
        make_table("p4_tbl_clientes_ml", 896, 634, 1008, 430, 3000, [
            _col_proj("Dim_Clientes", "Cliente", "🏢 Cliente"),
            _col_proj("Dim_Clientes", "Tipo_Negocio", "🏪 Negocio"),
            _col_proj("Dim_Clientes", "Provincia", "📍 Prov."),
            _meas_proj("Ventas Netas", "💰 Ventas"),
            _meas_proj("% Margen", "📊 Margen"),
            _meas_proj("Clase ABC Cliente", "📈 ABC"),
            _meas_proj("Cluster ML Cliente", "🤖 Cluster ML"),
        ], "🤖 Segmentación Clustering ML & Pareto ABC Clientes",
           subtitle="Pasa el cursor sobre cualquier cliente → Tooltip Cliente HD", tooltip_page="tooltip_cliente"),
    ]
    pages_spec.append(("page_04_finanzas_ml", "🧠 04. Finanzas, ML & OKRs", p4_visuals))

    # --- PÁGINA 5: 🏛️ 05. Acerca del Autor ---
    p5_visuals = [
        make_html_visual("p5_sb_brand", 16, 16, 224, 102, 500, "HTML_Sidebar_Brand", transparent=True),
        make_nav_vertical("p5_sb_nav", 16, 132, 224, 362, 501),
        make_html_visual("p5_autor_card", 280, 48, 1580, 960, 1000, "HTML_Perfil_Autor_JPV", transparent=True),
    ]
    pages_spec.append(("page_05_acerca_de", "🏛️ 05. Acerca del Autor", p5_visuals))

    # --- 4 PÁGINAS TOOLTIP HD (520x340, HiddenInViewMode, type: Tooltip, x:0, y:0) ---
    tooltips_spec = [
        ("tooltip_vendedor", "💼 Tooltip Vendedor HD", "HTML_Tooltip_Vendedor_HD"),
        ("tooltip_chofer", "🚛 Tooltip Chofer HD", "HTML_Tooltip_Chofer_HD"),
        ("tooltip_producto", "📦 Tooltip Producto HD", "HTML_Tooltip_Producto_HD"),
        ("tooltip_cliente", "🏢 Tooltip Cliente HD", "HTML_Tooltip_Cliente_HD"),
    ]

    page_order = []
    for pid, dname, visuals in pages_spec:
        page_order.append(pid)
        pdir = os.path.join(pages_dir, pid)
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

    for tid, tname, tmeas in tooltips_spec:
        page_order.append(tid)
        tdir = os.path.join(pages_dir, tid)
        tvdir = os.path.join(tdir, "visuals", f"{tid}_card")
        os.makedirs(tvdir, exist_ok=True)
        with open(os.path.join(tdir, "page.json"), "w", encoding="utf-8") as f:
            json.dump({
                "$schema": SCHEMA_PAGE,
                "name": tid,
                "displayName": tname,
                "displayOption": "ActualSize",
                "height": 340,
                "width": 520,
                "visibility": "HiddenInViewMode",
                "type": "Tooltip",
            }, f, indent=2, ensure_ascii=False)
        t_vis = make_html_visual(f"{tid}_card", 0, 0, 520, 340, 1000, tmeas, transparent=True)
        with open(os.path.join(tvdir, "visual.json"), "w", encoding="utf-8") as f:
            json.dump(t_vis, f, indent=2, ensure_ascii=False)

    with open(os.path.join(pages_dir, "pages.json"), "w", encoding="utf-8") as f:
        json.dump({
            "$schema": SCHEMA_PAGES,
            "pageOrder": page_order,
            "activePageName": "page_01_comercial",
        }, f, indent=2)

    return len(pages_spec), len(tooltips_spec)
