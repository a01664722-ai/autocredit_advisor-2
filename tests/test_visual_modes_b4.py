"""Regresiones de presentación B4 sin modificar evidencias anteriores ni el motor."""
from pathlib import Path
import tomllib
import pytest

from src import accessibility_theme as theme

ROOT = Path(__file__).resolve().parents[1]


def test_dark_mode_styles_native_controls_and_sidebar_in_neon():
    css = theme.theme_css("Oscuro", False, native_dark=False)
    assert "#0f1110" in css and "#161817" in css
    assert "color-scheme:dark!important" in css
    assert '[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p' in css
    assert ':is(.stApp,[data-testid="stAppViewContainer"]) [data-testid="stWidgetLabel"] p' in css
    assert ':is(.stApp,[data-testid="stAppViewContainer"]) input[type="text"]' in css
    assert ':is(.stApp,[data-testid="stAppViewContainer"]) [data-baseweb="select"] > div' in css
    assert ':is(.stApp,[data-testid="stAppViewContainer"]) button' in css
    assert 'div[data-baseweb="popover"] [role="option"]' in css
    assert "#52dc9a" in css and "#e8f7ec" in css
    assert "background-color:#1b2720!important" in css
    # La hoja clara NO debe filtrarse al tema oscuro.
    assert "background:#fff0f1!important" not in css
    assert "background:#ffffff!important;color:#15251e" not in css


def test_single_native_theme_is_dark_not_system_or_light():
    config = tomllib.loads((ROOT / ".streamlit/config.toml").read_text(encoding="utf-8"))
    native = config["theme"]
    assert native["base"] == "dark"
    assert native["backgroundColor"] == "#0f1110"
    assert native["secondaryBackgroundColor"] == "#1a1c1b"
    assert native["dataframeHeaderBackgroundColor"] == "#1a1c1b"
    assert native["dataframeHeaderTextColor"] == "#f0efec"
    assert native["sidebar"]["backgroundColor"] == "#161817"
    assert "light" not in native and "dark" not in native
    with pytest.raises(ValueError):
        theme.theme_css("Claro", False)


def test_cvd_does_not_change_native_background_or_original_css():
    original = theme.theme_css("Oscuro", False)
    cvd = theme.theme_css("Oscuro", True)
    assert "color-scheme:dark" in original and "color-scheme:dark" in cvd
    assert "#74D5FF" not in original
    for colour in theme.CVD_DARK:
        assert colour in cvd
    assert "border-style:dashed!important" in cvd
    assert "border-style:double!important" in cvd
    assert 'content:"✕ "' in cvd
    assert 'content:"◇ "' in cvd
    assert 'content:"✓ "' in cvd


def test_accessibility_controls_only_show_cvd_toggle():
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_string(
        'from src.accessibility_theme import preference_controls\npreference_controls("login")'
    ).run()
    assert not at.exception
    assert len(at.toggle) == 1
    assert len(at.get("segmented_control")) == 0
    assert at.toggle[0].label == "Modo daltónico · símbolos y paleta"
    at.toggle[0].set_value(True).run()
    assert not at.exception
    assert at.toggle[0].value is True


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
        if not (ROOT / ".github" / "workflows" / filename).exists():
            continue
        yaml = (ROOT / ".github" / "workflows" / filename).read_text(encoding="utf-8")
        assert "actions/checkout@v4" in yaml
        assert "- main" in yaml
        assert "ref: v3-integracion-xgboost-12v" not in yaml
        assert "scripts.check_cvd_b3" in yaml
