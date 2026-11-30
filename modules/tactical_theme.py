"""Tactical CODEC: presentation only, no planning data or external requests."""
from functools import lru_cache
from html import escape
from pathlib import Path
import base64

ASSET_ROOT = Path(__file__).resolve().parent.parent / "assets" / "tactical"


@lru_cache(maxsize=1)
def tactical_styles() -> str:
    """Read small local assets once per process, never the planning workbook."""
    css = (ASSET_ROOT / "tactical.css").read_text(encoding="utf-8")
    graphic = base64.b64encode((ASSET_ROOT / "outer_heaven.svg").read_bytes()).decode("ascii")
    return "<style>" + css.replace("__OUTER_HEAVEN_SVG__", graphic) + "</style>"


def outer_heaven_html() -> str:
    return (
        '<section class="hero tactical-hero" aria-label="Outer Heaven: planeación táctica de abasto">'
        '<div class="tactical-hero-copy"><span class="hero-kicker">MODULE 01 / LES ENFANTS TERRIBLES</span>'
        '<h1>OUTER<br>HEAVEN.</h1><p>Planeación táctica de abasto.<br>'
        'Stock, capacidad y tareas. Una sola misión.</p></div>'
        '<div class="tactical-platform" role="img" aria-label="Ilustración lineal de la plataforma Outer Heaven"></div>'
        '<span class="tactical-mission">OPERACIÓN / MÉXICO</span>'
        '<span class="tactical-marker" aria-hidden="true">!</span></section>'
    )


def command_bar_html(profile: str = "") -> str:
    profile = escape(str(profile or "ACCESO"))
    return (
        '<header class="tactical-commandbar"><span class="tactical-brand">'
        '<span aria-hidden="true">◆</span> MOTHER BASE</span>'
        '<span class="tactical-command-center">SUPPLY COMMAND / MX</span>'
        f'<span class="tactical-profile">PERFIL / {profile}</span></header>'
    )


def render_tactical_navigation() -> None:
    """Native buttons retain keyboard support and the existing module IDs."""
    import streamlit as st
    current = st.session_state.get("mb_module", "MOTHER BASE")
    entries = (
        ("BASE", "MOTHER BASE"),
        ("01 / LIT", "LES ENFANTS TERRIBLES"),
        ("02 / MSF", "MILITAIRES SANS FRONTIÈRES"),
        ("03 / FOXHOUND", "FOXHOUND"),
    )
    with st.container(key="tactical_navigation"):
        st.markdown('<div class="tactical-nav-label">MISSION CONTROL</div>', unsafe_allow_html=True)
        for index, (label, module) in enumerate(entries):
            if st.button(label, key=f"tactical_nav_{index}", use_container_width=True,
                         type="primary" if module == current else "secondary",
                         help="Cambiar de módulo. Descarga tu corrida antes de salir de LIT."):
                st.session_state["mb_module"] = module
                st.rerun()
        st.markdown('<div class="tactical-nav-footer"><span aria-hidden="true">▂ ▄ ▆ █</span>'
                    '<br>CODEC / 140.85<br>TACTICAL SUPPLY</div>', unsafe_allow_html=True)
