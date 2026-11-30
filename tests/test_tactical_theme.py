"""Presentation regression checks. Run with python -m unittest tests.test_tactical_theme."""
import ast
from pathlib import Path
import sys
import unittest
from unittest.mock import MagicMock, patch
import xml.etree.ElementTree as ET

from tests._streamlit_stub import install
install()
from modules import tactical_theme as theme
import modules.les_enfants_terribles as lit
import mother_base_theme as shared


class TacticalThemeTests(unittest.TestCase):
    def test_assets_are_local_small_and_parseable(self):
        svg = theme.ASSET_ROOT / "outer_heaven.svg"
        root = ET.parse(svg).getroot()
        self.assertEqual(root.attrib["viewBox"], "0 0 800 470")
        self.assertLess(svg.stat().st_size, 20_000)
        for element in root.iter():
            self.assertNotIn(element.tag.rsplit("}", 1)[-1], {"script", "image", "foreignObject"})
        self.assertNotIn("https://", svg.read_text())

    def test_styles_embed_svg_and_are_cached(self):
        theme.tactical_styles.cache_clear()
        css = theme.tactical_styles()
        self.assertIn("data:image/svg+xml;base64,", css)
        self.assertNotIn("__OUTER_HEAVEN_SVG__", css)
        self.assertEqual(css.count("{"), css.count("}"))
        with patch.object(Path, "read_text", side_effect=AssertionError("uncached read")):
            self.assertEqual(theme.tactical_styles(), css)

    def test_hero_has_no_active_external_dependencies(self):
        hero = theme.outer_heaven_html()
        self.assertIn("OUTER<br>HEAVEN.", hero)
        self.assertIn('role="img"', hero)
        self.assertNotIn("<script", hero)
        self.assertNotIn("http", hero)

    def test_profile_is_escaped_not_reported_as_false_online_state(self):
        bar = theme.command_bar_html('<script>alert("x")</script>')
        self.assertNotIn("<script>", bar)
        self.assertIn("&lt;script&gt;", bar)
        self.assertNotIn("SISTEMA ONLINE", bar)

    def test_navigation_keeps_previous_results_and_uses_native_buttons(self):
        fake = MagicMock()
        previous = {"zip": "preserved.zip"}
        fake.session_state = {"mb_module": "MOTHER BASE", "last_run": previous}
        fake.button.side_effect = lambda _label, **kw: kw["key"] == "tactical_nav_1"
        with patch.dict(sys.modules, {"streamlit": fake}):
            theme.render_tactical_navigation()
        self.assertEqual(fake.session_state["mb_module"], "LES ENFANTS TERRIBLES")
        self.assertIs(fake.session_state["last_run"], previous)
        fake.rerun.assert_called_once()

    def test_summary_does_not_hide_other_source_errors(self):
        fake = MagicMock()
        fake.columns.side_effect = lambda count: [MagicMock() for _ in range(count)]
        rows = [dict(HOJA=name, ESTADO="OK", TIPO="ALEPH", LINEAS=5, DETALLE="OK")
                for name in ("CATALOGO", "STOCK", "SWA", "PILOTO")]
        rows.append(dict(HOJA="FARMA", ESTADO="ERROR", TIPO="ALEPH", LINEAS=0, DETALLE="Falta actualizar"))
        with patch.object(lit, "st", fake):
            lit.render_database_health({"online": False, "rows": rows, "error_count": 1})
        self.assertIn("FARMA", fake.warning.call_args.args[0])
        fake.error.assert_called_once()
        fake.expander.assert_called_once_with("Ver las 5 hojas y su diagnóstico completo")
        all_html = "\n".join(str(call.args[0]) for call in fake.markdown.call_args_list)
        self.assertIn("Falta actualizar", all_html)

    def test_final_styles_follow_legacy_styles(self):
        fake = MagicMock()
        with patch.object(shared, "st", fake):
            shared.inject_mother_base_theme()
        self.assertEqual(fake.markdown.call_args.args[0], theme.tactical_styles())

    def test_css_respects_responsive_accessibility_and_no_animation(self):
        css = theme.tactical_styles()
        for token in ("max-width:600px", "prefers-reduced-motion", "focus-visible", "button:disabled"):
            self.assertIn(token, css)
        self.assertNotIn("@keyframes", css)
        self.assertNotIn("@import", css)


if __name__ == "__main__":
    unittest.main()
