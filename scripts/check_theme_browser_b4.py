"""Prueba visual B4 en Chromium real; no modifica datos ni decisiones."""
from __future__ import annotations

import io
from pathlib import Path
import time
from urllib.request import urlopen

from PIL import Image
from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8501"
OUT = Path("browser-evidence-b4")
OUT.mkdir(exist_ok=True)


def check_dark_element(locator, label):
    locator.wait_for(state="visible", timeout=30000)
    color = locator.evaluate("""el => {
      for (let n = el; n; n = n.parentElement) {
        const c = getComputedStyle(n).backgroundColor;
        const m = c.match(/[\\d.]+/g);
        if (m && m.length >= 3 && (m.length === 3 || Number(m[3]) > 0.65))
          return m.slice(0, 3).map(Number);
      }
      return null;
    }""")
    assert color is not None, f"{label}: no se identificó fondo"
    assert max(color) < 110, f"{label}: fondo no oscuro: {color}"
    print(f"PASS {label}: RGB {color}", flush=True)


def check_dark_grid(locator):
    locator.wait_for(state="visible", timeout=60000)
    locator.scroll_into_view_if_needed()
    time.sleep(1)
    png = locator.screenshot()
    (OUT / "03-tabla.png").write_bytes(png)
    im = Image.open(io.BytesIO(png)).convert("RGB")
    pixels = list(im.getdata())
    dark_fraction = sum(max(p) < 110 for p in pixels) / len(pixels)
    print(f"Canvas de tabla: {dark_fraction:.1%} píxeles oscuros", flush=True)
    assert dark_fraction > 0.55, "La tabla nativa todavía se renderiza predominantemente clara"


for _ in range(90):
    try:
        with urlopen(URL + "/_stcore/health", timeout=2) as response:
            if response.status == 200:
                break
    except OSError:
        time.sleep(1)
else:
    raise RuntimeError("Streamlit no arrancó")


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True)
    # Reproduce la condición que provocaba la mezcla: sistema operativo claro.
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, color_scheme="light")
    page.set_default_timeout(30000)
    page.goto(URL, wait_until="domcontentloaded")
    page.locator(".ac0-title").wait_for(state="visible", timeout=90000)
    assert page.get_by_text("Tema de la aplicación", exact=True).count() == 0
    assert page.get_by_text("Modo daltónico · símbolos y paleta", exact=False).count() >= 1
    check_dark_element(page.locator('[data-testid="stAppViewContainer"]'), "fondo acceso")
    select = page.get_by_test_id("stSelectbox").first
    check_dark_element(select.get_by_role("combobox").first, "selector de perfil")
    page.screenshot(path=str(OUT / "01-acceso.png"), full_page=True)
    select.get_by_role("combobox").first.click()
    page.get_by_text("Adrián · Analista A-017", exact=True).first.click()
    page.get_by_role("button", name="Entrar al dashboard").click()
    page.locator(".ac-p1-title").wait_for(state="visible", timeout=180000)
    check_dark_element(page.get_by_test_id("stSidebar"), "barra lateral")
    assert page.get_by_text("Tema de la aplicación", exact=True).count() == 0
    check_dark_element(page.get_by_test_id("stTextInput").first.locator("input"), "buscador")
    check_dark_element(page.get_by_test_id("stSelectbox").first.get_by_role("combobox").first, "filtro")
    check_dark_element(page.get_by_role("button", name="Restablecer").first, "botón Restablecer")
    assert "✓ Aceptar" not in page.locator(".ac-p1-legend").inner_text()
    page.screenshot(path=str(OUT / "02-bandeja.png"), full_page=True)
    check_dark_grid(page.locator('[data-testid="stDataFrame"] canvas').first)
    page.get_by_text("Modo daltónico · símbolos y paleta", exact=False).first.click()
    page.wait_for_function("document.body.innerText.includes('azul = aceptar')", timeout=60000)
    assert "✓ Aceptar" in page.locator(".ac-p1-legend").inner_text()
    assert "◇ Condicionar" in page.locator(".ac-p1-legend").inner_text()
    assert "✕ Rechazar" in page.locator(".ac-p1-legend").inner_text()
    check_dark_element(page.get_by_test_id("stSidebar"), "sidebar daltónico")
    check_dark_grid(page.locator('[data-testid="stDataFrame"] canvas').first)
    page.screenshot(path=str(OUT / "04-daltonismo.png"), full_page=True)
    browser.close()
    print("PASS navegador Chromium: acceso, bandeja, controles, tabla y modo daltónico.", flush=True)
