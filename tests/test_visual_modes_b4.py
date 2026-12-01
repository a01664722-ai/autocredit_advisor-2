"""Regresiones de presentación B4 sin modificar evidencias anteriores ni el motor."""
from pathlib import Path

from src import accessibility_theme as theme

ROOT = Path(__file__).resolve().parents[1]


def test_dark_mode_styles_native_controls_and_sidebar_in_neon():
    css = theme.theme_css("Oscuro", False)
    assert "#0f1110" in css and "#161817" in css
    assert "color-scheme:dark!important" in css
    assert '[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p' in css
    assert '[data-testid="stApp"] [data-testid="stWidgetLabel"] p' in css
    assert '[data-testid="stApp"] input[type="text"]' in css
    assert '[data-testid="stApp"] [data-baseweb="select"] > div' in css
    assert '[data-testid="stApp"] button' in css
    assert 'div[data-baseweb="popover"] [role="option"]' in css
    assert "#52dc9a" in css and "#e8f7ec" in css
    assert "background-color:#1b2720!important" in css
    # La hoja clara NO debe filtrarse al tema oscuro.
    assert "background:#fff0f1!important" not in css
    assert "background:#ffffff!important;color:#15251e" not in css


def test_light_mode_keeps_separate_readable_palette():
    css = theme.theme_css("Claro", False)
    assert "color-scheme:light!important" in css
    assert "#f6f8f7" in css and "#ffffff" in css
    assert "#15251e" in css
    assert "background-color:#1b2720!important" not in css
    assert 'div[data-baseweb="popover"] [role="option"]' in css


def test_colour_blind_mode_adds_patterns_and_symbols_for_both_themes():
    for mode, colour in [("Oscuro", "#74D5FF"), ("Claro", "#005A8C")]:
        css = theme.theme_css(mode, True)
        assert colour in css
        assert "border-style:dashed!important" in css
        assert "border-style:double!important" in css
        assert 'content:"✕ "' in css
        assert 'content:"◇ "' in css
        assert 'content:"✓ "' in css


def test_p1_heading_is_visible_and_redundant_top_text_removed():
    code = (ROOT / "app_v3.py").read_text(encoding="utf-8")
    assert ".block-container{max-width:1400px;padding-top:3rem" in code
    assert '<div class="ac-p1-eyebrow" aria-hidden="true">&nbsp;</div>' in code
    assert '<div class="ac-p1-title">P1 · Bandeja de solicitudes</div>' in code
    assert 'AutoCredit Advisor · Operación crediticia</div>' not in code
    # No se cambian elementos funcionales auditados.
    assert "filtrada = filtrada.iloc[0:0]" in code
    assert "st.stop()" in code
    assert "vista['SUGERENCIA'].map(decision_label)" in code


def test_main_ci_checks_the_running_commit_not_a_stale_v3_branch():
    for filename in ("contraste-v3.yml", "check_dashboard.yml"):
        yaml = (ROOT / ".github" / "workflows" / filename).read_text(encoding="utf-8")
        assert "actions/checkout@v4" in yaml
        assert "- main" in yaml
        assert "ref: v3-integracion-xgboost-12v" not in yaml
        assert "scripts.check_cvd_b3" in yaml
