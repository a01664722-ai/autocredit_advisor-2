"""Tema oscuro nativo y accesibilidad inclusiva para AutoCredit Advisor V3.

Solo cambia PRESENTACION. No modifica modelos, bitacora, umbrales, permisos
ni las etiquetas sin procesar usadas por los flujos crediticios.
"""
from __future__ import annotations

import streamlit as st
import plotly.graph_objects as go

SIGNS = {"Aceptar": "✓ Aceptar", "Condicionar": "◇ Condicionar", "Rechazar": "✕ Rechazar"}
CVD_DARK = ("#74D5FF", "#FFD166", "#F7A3CF")
NORMAL_DARK = ("#82eac0", "#f4ce82", "#fb9fa7")

# La paleta accesible es suplementaria. SIEMPRE hay etiquetas o simbolos.
def cvd_enabled() -> bool:
    return visual_preferences()[1]


_STATUS_INDEX = {
    "met": 0, "green": 0, "good": 0, "ok": 0, "Bajo": 0, "Aceptar": 0,
    "mid": 1, "amber": 1, "attention": 1, "warn": 1, "Medio": 1, "Condicionar": 1,
    "low": 2, "red": 2, "critical": 2, "alert": 2, "bad": 2, "Alto": 2, "Rechazar": 2,
}
_STATUS_SYMBOLS = ("✓", "◇", "✕")
_STATUS_BG = ("rgba(35,104,158,.18)", "rgba(181,133,35,.16)", "rgba(178,78,132,.18)")


def status_color(status: str, original: str, cvd: bool | None = None) -> str:
    index = _STATUS_INDEX.get(status)
    return CVD_DARK[index] if (cvd_enabled() if cvd is None else cvd) and index is not None else original


def status_background(status: str, original: str, cvd: bool | None = None) -> str:
    index = _STATUS_INDEX.get(status)
    return _STATUS_BG[index] if (cvd_enabled() if cvd is None else cvd) and index is not None else original


def status_label(label: str, status: str, cvd: bool | None = None) -> str:
    index = _STATUS_INDEX.get(status)
    return f"{_STATUS_SYMBOLS[index]} {label}" if (cvd_enabled() if cvd is None else cvd) and index is not None else label


def decision_label(value: str, cvd: bool | None = None) -> str:
    return status_label(str(value), str(value), cvd)


def risk_label(value: str, cvd: bool | None = None) -> str:
    return status_label(str(value), str(value), cvd)


def visual_preferences(session=None) -> tuple[str, bool]:
    """Oscuro fijo, incluso si una sesión antigua guardó Claro o Sistema."""
    session = st.session_state if session is None else session
    return "Oscuro", bool(session.get("ac_cvd_mode", False))


def preference_controls(location: str) -> None:
    """Solo cambia la codificación de categorías; no el tema de la aplicación."""
    if location not in ("login", "sidebar"):
        raise ValueError("Ubicacion de controles invalida")
    st.markdown("**Accesibilidad**")
    st.toggle(
        "Modo daltónico · símbolos y paleta",
        value=False,
        key="ac_cvd_mode",
        help="Mantiene el fondo oscuro; distingue las decisiones por azul, ámbar y rosa, símbolos y patrones.",
    )


# El tema principal se configura NATIVAMENTE en .streamlit/config.toml.
# La protección CSS es únicamente un respaldo si el host fuerza colores claros.
_NATIVE_DARK_CSS = r"""
html,body,.stApp,[data-testid="stAppViewContainer"] {color-scheme:dark}
"""

_DARK_CSS = r"""
/* B4: restituir integramente el aspecto neón de V3. Los controles nativos de
   Streamlit deben verse OSCUROS incluso si el navegador tiene tema claro.
   No se alteran tamaños, gráficos, colores ni gradientes de tarjetas V3. */
html, body, .stApp, [data-testid="stAppViewContainer"],
[data-testid="stMain"], [data-testid="stHeader"] {
    color-scheme:dark!important;
    background-color:#0f1110!important;
    color:#edf5ef!important;
}
section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div,
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    color-scheme:dark!important;
    background-color:#161817!important;
    color:#edf5ef!important;
}
/* Los textos no pueden heredar negros de la variante nativa clara. */
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stWidgetLabel"] p,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stWidgetLabel"] label,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stCaptionContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] small,
[data-testid="stSidebar"] [role="radiogroup"] label,
[data-testid="stSidebar"] [role="radiogroup"] span,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stRadio"] label,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stRadio"] p,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stCheckbox"] label,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stToggle"] label {
    color:#e3f0e7!important;
}
[data-testid="stMetric"] {
    background:#161b18!important;
    color:#edf5ef!important;
    border-color:#37443d!important;
}
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {color:#eef8f1!important;}
/* Selectores, entradas, botones, paginación y controles de la barra lateral. */
:is(.stApp,[data-testid="stAppViewContainer"]) input[type="text"],
:is(.stApp,[data-testid="stAppViewContainer"]) input[type="search"],
:is(.stApp,[data-testid="stAppViewContainer"]) input[type="number"],
:is(.stApp,[data-testid="stAppViewContainer"]) textarea,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="input"],
:is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="base-input"],
:is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="select"] > div,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="select"] input,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="select"] [role="combobox"] {
    background-color:#1b2720!important;
    color:#f1faf4!important;
    border-color:#526959!important;
    caret-color:#74efae!important;
    -webkit-text-fill-color:#f1faf4!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) input::placeholder,
:is(.stApp,[data-testid="stAppViewContainer"]) textarea::placeholder {
    color:#b9ccbf!important;
    -webkit-text-fill-color:#b9ccbf!important;
    opacity:1!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="select"] span,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="select"] svg,
:is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="input"] svg {
    color:#e9f7ed!important;
    fill:currentColor!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) button,
[data-testid="stSidebar"] button {
    color:#e8f7ec!important;
    background-color:#1c2720!important;
    border-color:#4d6755!important;
    -webkit-text-fill-color:#e8f7ec!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) button:hover:not(:disabled),
[data-testid="stSidebar"] button:hover:not(:disabled) {
    color:#b8ffd7!important;
    background-color:#253e30!important;
    border-color:#69e4a3!important;
    -webkit-text-fill-color:#b8ffd7!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) button[kind="primary"],
[data-testid="stSidebar"] button[kind="primary"] {
    color:#071810!important;
    background-color:#52dc9a!important;
    border-color:#52dc9a!important;
    -webkit-text-fill-color:#071810!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) button[aria-checked="true"],
:is(.stApp,[data-testid="stAppViewContainer"]) button[aria-pressed="true"],
:is(.stApp,[data-testid="stAppViewContainer"]) [role="radio"][aria-checked="true"],
[data-testid="stSidebar"] button[aria-checked="true"],
[data-testid="stSidebar"] button[aria-pressed="true"] {
    color:#baffd7!important;
    background-color:#1b3b2b!important;
    border-color:#52dc9a!important;
    -webkit-text-fill-color:#baffd7!important;
    box-shadow:inset 0 0 0 1px rgba(82,220,154,.28)!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) button:disabled,
[data-testid="stSidebar"] button:disabled {
    color:#aabdb0!important;
    background-color:#233028!important;
    -webkit-text-fill-color:#aabdb0!important;
    opacity:.78!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) [role="radiogroup"],
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stSegmentedControl"] {
    color-scheme:dark!important;
    color:#e8f7ec!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stSegmentedControl"] > div {
    background-color:#161e19!important;
    border-color:#4d6755!important;
}
/* Los menús BaseWeb viven en un portal fuera de .stApp. */
div[data-baseweb="popover"] [role="listbox"],
div[data-baseweb="popover"] [role="option"],
div[data-baseweb="popover"] [data-baseweb="menu"],
div[data-baseweb="popover"] [role="menu"],
div[data-baseweb="popover"] [role="menuitem"] {
    background:#1b2720!important;
    color:#ecf8ef!important;
    border-color:#526959!important;
    -webkit-text-fill-color:#ecf8ef!important;
}
div[data-baseweb="popover"] [role="option"]:hover,
div[data-baseweb="popover"] [role="option"][aria-selected="true"],
div[data-baseweb="popover"] [role="menuitem"]:hover {
    background:#244636!important;
    color:#baffd7!important;
    -webkit-text-fill-color:#baffd7!important;
}
[data-testid="stDataFrame"],
[data-testid="stDataEditor"] {
    border-color:#395443!important;
}
:is(.stApp,[data-testid="stAppViewContainer"]) button:focus-visible,
:is(.stApp,[data-testid="stAppViewContainer"]) input:focus-visible,
[data-testid="stSidebar"] button:focus-visible {
    outline:3px solid #74d5ff!important;
    outline-offset:2px!important;
}
"""

# Daltonismo: azul, amarillo y rosa se mantienen distinguibles por simbolos,
# etiquetas y patrones, no solamente por su matiz.
_CVD_CSS = r"""
.ac-p1-kpi.low,.ac-p2-card.alert,.ac-month-card[data-status="low"],.ac-mgr-kpi[data-status="red"],.ac-support-card[data-status="critical"]{
    border-style:dashed!important}
.ac-p1-kpi.mid,.ac-p2-card.warn,.ac-month-card[data-status="mid"],.ac-mgr-kpi[data-status="amber"],.ac-support-card[data-status="attention"]{border-style:double!important;border-width:3px!important}
.ac-p1-kpi.met,.ac-p2-card.ok,.ac-month-card[data-status="met"],.ac-mgr-kpi[data-status="green"],.ac-support-card[data-status="good"]{border-style:solid!important;border-width:2px!important}
.ac-p2-chip.r-high::before,.chip.bad::before{content:"✕ ";font-weight:900}
.ac-p2-chip.r-mid::before,.chip.warn::before{content:"◇ ";font-weight:900}
.ac-p2-chip.r-low::before,.chip.good::before{content:"✓ ";font-weight:900}
"""

_CVD_DARK = r"""
.ac-p1-kpi.met .number,.ac-p2-card.ok .value,.chip.good,.ac-p2-chip.r-low,.good{color:#74D5FF!important}
.ac-p1-kpi.mid .number,.ac-p2-card.warn .value,.chip.warn,.ac-p2-chip.r-mid,.warn{color:#FFD166!important}
.ac-p1-kpi.low .number,.ac-p2-card.alert .value,.chip.bad,.ac-p2-chip.r-high,.bad{color:#F7A3CF!important}
.ac-p1-kpi.met,.ac-p2-card.ok {border-color:#74D5FF!important;background:linear-gradient(140deg,rgba(35,104,158,.22),rgba(18,25,23,.74) 75%)!important}
.ac-p1-kpi.mid,.ac-p2-card.warn {border-color:#FFD166!important;background:linear-gradient(140deg,rgba(181,133,35,.16),rgba(18,25,23,.74) 75%)!important}
.ac-p1-kpi.low,.ac-p2-card.alert {border-color:#F7A3CF!important;background:linear-gradient(140deg,rgba(178,78,132,.20),rgba(18,25,23,.74) 75%)!important}
.ac-p1-kpi.met:before,.ac-p2-card.ok:before{background:linear-gradient(90deg,#74D5FF,transparent)!important}
.ac-p1-kpi.mid:before,.ac-p2-card.warn:before{background:linear-gradient(90deg,#FFD166,transparent)!important}
.ac-p1-kpi.low:before,.ac-p2-card.alert:before{background:linear-gradient(90deg,#F7A3CF,transparent)!important}
.ac-month-card[data-status="met"],.ac-mgr-kpi[data-status="green"],.ac-support-card[data-status="good"]{border-color:#74D5FF!important}
.ac-month-card[data-status="mid"],.ac-mgr-kpi[data-status="amber"],.ac-support-card[data-status="attention"]{border-color:#FFD166!important}
.ac-month-card[data-status="low"],.ac-mgr-kpi[data-status="red"],.ac-support-card[data-status="critical"]{border-color:#F7A3CF!important}
.ac-p2-banner.ok,.chip.good,.ac-p2-chip.r-low {color:#74D5FF!important;background:rgba(35,104,158,.18)!important;border-color:#74D5FF!important}
.ac-p2-banner.warn,.chip.warn,.ac-p2-chip.r-mid {color:#FFD166!important;background:rgba(181,133,35,.16)!important;border-color:#FFD166!important}
.ac-p2-banner.danger,.chip.bad,.ac-p2-chip.r-high,.ac-mail-tag.important {color:#F7A3CF!important;background:rgba(178,78,132,.18)!important;border-color:#F7A3CF!important}
.ac-mail-tag:not(.important){color:#74D5FF!important;background:rgba(35,104,158,.18)!important;border-color:#74D5FF!important}
.ac-support-card[data-status="good"]{background:linear-gradient(140deg,rgba(35,104,158,.18),rgba(18,25,23,.74))!important}
.ac-support-card[data-status="attention"]{background:linear-gradient(140deg,rgba(181,133,35,.16),rgba(18,25,23,.74))!important}
.ac-support-card[data-status="critical"]{background:linear-gradient(140deg,rgba(178,78,132,.18),rgba(18,25,23,.74))!important}
"""
def theme_css(theme: str, cvd: bool, *, native_dark: bool = True) -> str:
    if theme != "Oscuro":
        raise ValueError("El único tema disponible es Oscuro")
    css = _NATIVE_DARK_CSS if native_dark else _DARK_CSS
    if cvd:
        css += _CVD_CSS + _CVD_DARK
    return "<style>\n" + css + "\n</style>"


def show_theme() -> None:
    theme, cvd = visual_preferences()
    try:
        native_dark = st.context.theme.type != "light"
    except (AttributeError, RuntimeError, KeyError, ValueError):
        native_dark = True
    st.markdown(theme_css(theme, cvd, native_dark=native_dark), unsafe_allow_html=True)


def accessible_plotly(fig: go.Figure) -> go.Figure:
    """Contraste del tema, sin cambiar valores/datos o etiquetas originales."""
    theme, cvd = visual_preferences()
    fg = "#e5eee8"
    grid = "rgba(145,169,151,.18)"
    fig.update_layout(
        font=dict(color=fg), title_font=dict(color=fg),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    )
    fig.update_xaxes(tickfont=dict(color=fg),title_font=dict(color=fg),
                     gridcolor=grid,automargin=True)
    fig.update_yaxes(tickfont=dict(color=fg),title_font=dict(color=fg),
                     gridcolor=grid,automargin=True)
    if cvd:
        import colorsys
        from src.analyst_palette import ANALYST_COLORS, GOAL_COLOR
        protected = {str(v).upper() for v in (*ANALYST_COLORS.values(), GOAL_COLOR)}

        def semantic_index(color):
            if not isinstance(color, str) or not color.startswith("#") or len(color) != 7:
                return None
            if color.upper() in protected:
                return None
            try:
                red, green, blue = (int(color[i:i+2],16)/255 for i in (1,3,5))
            except ValueError:
                return None
            hue, saturation, _ = colorsys.rgb_to_hsv(red, green, blue)
            if saturation < .17:
                return None
            if .18 <= hue <= .49: return 0
            if .045 < hue < .18: return 1
            if hue <= .045 or hue >= .88: return 2
            return None

        def map_color(color, fallback=None):
            i = semantic_index(color)
            return CVD_DARK[i] if i is not None else (fallback if color is None else color)

        def by_name(name):
            name = str(name or "").lower().strip()
            if name in ("aceptar", "bajo", "resuelto", "resueltos"): return 0
            if name in ("condicionar", "medio", "en revisión"): return 1
            if name in ("rechazar", "alto", "abierto", "abiertos"): return 2
            return None

        def index_for(color, name, fallback):
            named = by_name(name)
            detected = semantic_index(color)
            return named if named is not None else detected if detected is not None else fallback

        for idx, trace in enumerate(fig.data):
            fallback = idx % 3
            if isinstance(trace, go.Bar):
                original = trace.marker.color
                if original is not None and not isinstance(original, str) and hasattr(original, "__iter__"):
                    arr = list(original)
                    trace.marker.color = [map_color(v) for v in arr]
                    trace.marker.pattern.shape = [("", "/", "x")[index_for(v, None, fallback)] for v in arr]
                else:
                    i = index_for(original, trace.name, fallback)
                    trace.marker.color = CVD_DARK[i] if by_name(trace.name) is not None else map_color(original,CVD_DARK[i])
                    trace.marker.pattern.shape = ("", "/", "x")[i]
                trace.marker.line.width = 1.2
                trace.marker.line.color = fg
            elif isinstance(trace, go.Scatter):
                original = trace.line.color or (trace.marker.color if isinstance(trace.marker.color,str) else None)
                i = index_for(original,trace.name,fallback)
                color = CVD_DARK[i] if by_name(trace.name) is not None else map_color(original,CVD_DARK[i])
                if trace.mode and "markers" in trace.mode:
                    trace.marker.color = color
                    trace.marker.symbol = ("circle", "square", "diamond")[i]
                if trace.mode is None or "lines" in trace.mode:
                    trace.line.color = color
                    trace.line.dash = ("solid", "dash", "dot")[i]
            elif isinstance(trace, go.Pie):
                labels = list(trace.labels) if trace.labels is not None else []
                old = list(trace.marker.colors) if trace.marker.colors is not None else [None]*len(labels)
                trace.marker.colors = [CVD_DARK[by_name(label)] if by_name(label) is not None else map_color(old[j] if j<len(old) else None,CVD_DARK[j%3]) for j,label in enumerate(labels)]
                trace.textinfo="label+percent"
            elif isinstance(trace, go.Indicator) and trace.gauge:
                trace.gauge.bar.color = map_color(trace.gauge.bar.color)
                for j, step in enumerate(trace.gauge.steps or ()):
                    step.color = ("#173949","#493a1e","#482a3e")[j%3]
            elif isinstance(trace, go.Histogram):
                trace.marker.color = map_color(trace.marker.color)
            elif isinstance(trace, go.Heatmap):
                trace.colorscale = "Blues"
        for shape in fig.layout.shapes or ():
            if shape.line and shape.line.color:
                shape.line.color = map_color(shape.line.color)
            if shape.fillcolor:
                shape.fillcolor = map_color(shape.fillcolor)
    return fig


def render_accessible_chart(fig: go.Figure, *args, **kwargs):
    return st.plotly_chart(accessible_plotly(fig), *args, **kwargs)
