"""FraudLens Streamlit entrypoint."""
from __future__ import annotations

import streamlit as st

from fraudlens.components import render_mobile_nav, render_sidebar
from fraudlens.pages.activity import render_activity_page
from fraudlens.pages.analyze import render_analyze_page
from fraudlens.pages.intelligence import render_intelligence_page
from fraudlens.session import init_session_state
from fraudlens.theme import inject_theme
from risk_engine import load_assets

st.set_page_config(
    page_title="FraudLens | Risk Observatory",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="auto",
)


@st.cache_resource
def get_model_assets():
    """Load and cache the CPU Random Forest model and metadata."""
    return load_assets()


def main() -> None:
    """Configure theme, state, navigation shell, and active FraudLens page."""
    inject_theme()
    init_session_state()

    model, metadata, online, load_error = None, {}, False, None
    try:
        model, metadata = get_model_assets()
        online = True
    except Exception as exc:
        load_error = str(exc)

    active_page = render_sidebar(online)
    render_mobile_nav(active_page)

    if load_error:
        st.error(f"Model failed to load: {load_error}")

    if active_page == "analyze":
        render_analyze_page(model, metadata, online)
    elif active_page == "activity":
        render_activity_page()
    else:
        render_intelligence_page(model, metadata, online)

    st.session_state["last_rendered_page"] = active_page


if __name__ == "__main__":
    main()
