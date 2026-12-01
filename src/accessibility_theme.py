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
def decision_label(value: str) -> str:
    return SIGNS.get(str(value), str(value))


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
.ac-p1-kpi.low,.ac-month-card[style*="106,48"],.ac-mgr-kpi[style*="98,41"]{
    border-style:dashed!important}
.ac-p1-kpi.mid,.ac-p2-card.warn{border-style:double!important;border-width:3px!important}
.ac-p1-kpi.met,.ac-p2-card.ok{border-style:solid!important;border-width:2px!important}
.ac-p2-chip.r-high::before,.chip.bad::before{content:"✕ ";font-weight:900}
.ac-p2-chip.r-mid::before,.chip.warn::before{content:"◇ ";font-weight:900}
.ac-p2-chip.r-low::before,.chip.good::before{content:"✓ ";font-weight:900}
"""

_CVD_DARK = r"""
.ac-p1-kpi.met .number,.ac-p2-card.ok .value,.chip.good,.ac-p2-chip.r-low,.good{color:#74D5FF!important}
.ac-p1-kpi.mid .number,.ac-p2-card.warn .value,.chip.warn,.ac-p2-chip.r-mid,.warn{color:#FFD166!important}
.ac-p1-kpi.low .number,.ac-p2-card.alert .value,.chip.bad,.ac-p2-chip.r-high,.bad{color:#F7A3CF!important}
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
        colors=CVD_DARK
        for idx, trace in enumerate(fig.data):
            color=colors[idx % len(colors)]
            if isinstance(trace, go.Bar):
                trace.marker.color=color
                trace.marker.pattern.shape=("", "/", "x")[idx % len(colors)]
                trace.marker.line.width=1.2
                trace.marker.line.color=fg
            elif isinstance(trace, go.Scatter):
                if trace.mode and "markers" in trace.mode:
                    trace.marker.color=color
                    trace.marker.symbol=("circle", "square", "diamond")[idx % len(colors)]
                if trace.mode is None or "lines" in trace.mode:
                    trace.line.color=color
                    trace.line.dash=("solid", "dash", "dot")[idx % len(colors)]
            elif isinstance(trace, go.Pie):
                trace.marker.colors=list(colors)
                trace.textinfo="label+percent"
    return fig


def render_accessible_chart(fig: go.Figure, *args, **kwargs):
    return st.plotly_chart(accessible_plotly(fig), *args, **kwargs)
