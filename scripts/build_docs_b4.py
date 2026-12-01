"""Build a public documentation site from an explicit allowlist, without data or secrets."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
pages = ["README.md", "docs/entregable-1.md", "docs/entregable-2.md", "docs/entregable-3.md",
         "docs/entregable-4.md", "docs/b4-accesibilidad-historica.md", "docs/kpis-riesgo-integracion.md",
         "docs/medicion-producto.md", "docs/graficas.md", "negocio.md", "acceso.md", "contrato-datos.md",
         "contrato-prompt.md", "investigacion/metricas.md", "investigacion/1-user-persona.md",
         "investigacion/B3.md", "investigacion/claude.md", "investigacion/visual-jerarquia.md",
         "prompts/B1.md", "prompts/B2.md", "prompts/B3.md", "prompts/B4.md"]
repo = "https://github.com/a01664722-ai/autocredit_advisor-2/blob/main/"
with tempfile.TemporaryDirectory() as temp:
    work = Path(temp)
    source = work / "docs"
    source.mkdir()
    for name in pages:
        dest = source / ("index.md" if name == "README.md" else name)
        dest.parent.mkdir(parents=True, exist_ok=True)
        content = (root / name).read_text(encoding="utf-8")
        def fix(m):
            target = m.group(2)
            if target.startswith(("http:", "https:", "#", "mailto:")):
                return m.group(0)
            path, sep, anchor = target.partition("#")
            resolved = ((root / name).parent / path).resolve()
            if not resolved.is_relative_to(root):
                return m.group(0)
            rel = resolved.relative_to(root).as_posix()
            if rel in pages:
                mapped = source / ("index.md" if rel == "README.md" else rel)
                import os
                return m.group(1) + os.path.relpath(mapped, dest.parent) + (sep + anchor if sep else "") + ")"
            return m.group(1) + repo + rel + (sep + anchor if sep else "") + ")"
        content = re.sub(r"(\]\()([^\s)]+)\)", fix, content)
        dest.write_text(content, encoding="utf-8")
    (source / "docs").mkdir(exist_ok=True)
    shutil.copy(root / "docs/evidencia-daltonismo.svg", source / "docs/evidencia-daltonismo.svg")
    (work / "mkdocs.yml").write_text("site_name: AutoCredit Advisor - Documentación operativa\nsite_url: https://a01664722-ai.github.io/autocredit_advisor-2/\ntheme: mkdocs\n", encoding="utf-8")
    subprocess.run(["mkdocs", "build", "--config-file", str(work / "mkdocs.yml"), "--site-dir", str(root / "site")], check=True)
