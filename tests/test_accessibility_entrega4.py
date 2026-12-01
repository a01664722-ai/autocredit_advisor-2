"""Pruebas de accesibilidad de Entrega 4 sin alterar motor ni datos."""
from pathlib import Path
from types import SimpleNamespace
import re

import pytest
import plotly.graph_objects as go
from src import accessibility_theme as theme
from src import profile_state
from scripts.check_cvd_b3 import check_palette, evaluate, simulated, MATRICES


def test_cvd_six_palette_modes_all_pass_under_both_deficiencies():
    assert check_palette()==[]
    rows=evaluate()
    assert len(rows)==18
    assert {r["vista"] for r in rows}=={"normal","protanopia","deuteranopia"}
    assert min(r["contraste"] for r in rows)>=4.5
    for label,decorated in theme.SIGNS.items():
        assert decorated.endswith(label)
        assert decorated.split(" ",1)[0] in ("✓","◇","✕")


def test_theme_is_dark_even_with_legacy_session():
    assert theme.visual_preferences({}) == ("Oscuro", False)
    for old in ("Claro", "Sistema", "Oscuro", "INVALIDO"):
        assert theme.visual_preferences({"ac_visual_theme": old, "ac_cvd_mode": True}) == ("Oscuro", True)
    assert "#74D5FF" in theme.theme_css("Oscuro", True)
    assert "#74D5FF" not in theme.theme_css("Oscuro", False)
    with pytest.raises(ValueError):
        theme.theme_css("Claro", False)


def test_native_dark_theme_ignores_os_light_preference(monkeypatch):
    monkeypatch.setattr(theme.st, "context", SimpleNamespace(theme=SimpleNamespace(type="light")))
    assert theme.visual_preferences({"ac_visual_theme":"Sistema"}) == ("Oscuro", False)
    assert "#0f1110" in theme.theme_css("Oscuro", False, native_dark=False)


def test_options_keep_labels_while_profiles_change():
    state={"ac_visual_theme":"Claro","ac_cvd_mode":True,"_demo_login_profile":"A"}
    profile_state.demo_sign_out(state)
    assert "ac_visual_theme" in state and state["ac_cvd_mode"] is True
    assert "_demo_login_profile" not in state
    for label, decorated in theme.SIGNS.items():
        assert theme.decision_label(label, False) == label
        assert theme.decision_label(label, True) == decorated
    for label, decorated in {"Alto":"✕ Alto", "Medio":"◇ Medio", "Bajo":"✓ Bajo"}.items():
        assert theme.risk_label(label, False) == label
        assert theme.risk_label(label, True) == decorated
    assert theme.decision_label("Otro", True) == "Otro"


def test_traffic_light_every_screen(monkeypatch):
    from src import kpi_views, manager_overview, support_views
    from src.monthly_kpis import KPI_MAP
    for cvd in (False, True, False):
        monkeypatch.setattr(theme, "visual_preferences", lambda: ("Oscuro", cvd))
        assert theme.decision_label("Aceptar") == ("✓ Aceptar" if cvd else "Aceptar")
        assert theme.risk_label("Alto") == ("✕ Alto" if cvd else "Alto")
        for value, index, symbol in ((100,0,"✓"),(75,1,"◇"),(10,2,"✕")):
            card = kpi_views._metric_card(KPI_MAP["Decisiones mensuales"],value,100)
            assert (symbol in card) == cvd
            if cvd:
                assert theme.CVD_DARK[index] in card
        for tone, index, symbol in (("green",0,"✓"),("amber",1,"◇"),("red",2,"✕")):
            card = manager_overview._kcard("Meta","1","Detalle",tone=tone)
            assert (symbol in card) == cvd
            if cvd: assert theme.CVD_DARK[index] in card
        for tone, index, symbol in (("good",0,"✓"),("attention",1,"◇"),("critical",2,"✕")):
            card = support_views._card("Estado","1","Detalle",tone=tone)
            assert (symbol in card) == cvd
            if cvd: assert theme.CVD_DARK[index] in card


def test_cvd_graph_keeps_categories_and_analyst_identity(monkeypatch):
    from src.analyst_palette import ANALYST_COLORS
    monkeypatch.setattr(theme,"visual_preferences",lambda:("Oscuro",True))
    fig = go.Figure(go.Bar(x=[1,2,3],marker_color=["#52d88f","#e6bf66","#e56a72"]))
    theme.accessible_plotly(fig)
    assert tuple(fig.data[0].marker.color) == theme.CVD_DARK
    assert tuple(fig.data[0].marker.pattern.shape) == ("","/","x")
    fig = go.Figure(go.Pie(labels=["Rechazar","Aceptar","Condicionar"],values=[1,2,3]))
    theme.accessible_plotly(fig)
    assert tuple(fig.data[0].marker.colors) == (theme.CVD_DARK[2],theme.CVD_DARK[0],theme.CVD_DARK[1])
    fig = go.Figure(go.Bar(x=[1],marker_color=ANALYST_COLORS["A-022"]))
    theme.accessible_plotly(fig)
    assert fig.data[0].marker.color == ANALYST_COLORS["A-022"]



def test_plotly_visible_shapes_with_cvd(monkeypatch):
    monkeypatch.setattr(theme,"visual_preferences",lambda:("Oscuro",True))
    fig=go.Figure()
    fig.add_trace(go.Bar(x=["alto"],y=[10],name="Aceptar"))
    fig.add_trace(go.Bar(x=["alto"],y=[7],name="Condicionar"))
    fig.add_trace(go.Scatter(x=[1,2],y=[1,2],name="Rechazar",mode="lines+markers"))
    theme.accessible_plotly(fig)
    assert fig.layout.font.color=="#e5eee8"
    assert fig.data[1].marker.pattern.shape=="/"
    assert fig.data[2].marker.symbol=="diamond"
    assert fig.data[2].line.dash=="dot"
    assert fig.data[0].name=="Aceptar"


def test_dashboard_has_switch_before_login_and_sidebar():
    app=Path("app_v3.py").read_text(encoding="utf-8")
    assert 'preference_controls("login")' in app
    assert 'preference_controls("sidebar")' in app
    assert app.index('preference_controls("login")') < app.index('render_login(PERSONAS)')
    assert "show_theme()" in app
    assert "'Sugerencia': vista['SUGERENCIA'].map(decision_label).to_numpy()," in app
    assert "decision=str(fila['Sugerencia']).split(' ',1)[-1]" in app
    assert "if accion in ('Aceptar', 'Condicionar', 'Rechazar')" in app
    assert "filtrada = filtrada.iloc[0:0]" in app
    assert "st.stop()" in app
    for path in ("src/kpi_views.py","src/manager_overview.py","src/support_views.py"):
        code=Path(path).read_text(encoding="utf-8")
        assert "render_accessible_chart" in code


def test_main_workflow_never_checks_out_other_branch():
    workflow=Path(".github/workflows/check_dashboard.yml").read_text(encoding="utf-8")
    assert "branches:" in workflow
    assert "- main" in workflow
    assert "ref: v3-integracion-xgboost-12v" not in workflow
    assert "python -m scripts.check_cvd_b3" in workflow
