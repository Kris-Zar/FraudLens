"""Analyze Transaction page for FraudLens."""
from __future__ import annotations

import html
import streamlit as st

from fraudlens.assets import icon_svg
from fraudlens.components import (
    render_page_header,
    render_risk_gauge_svg,
    render_signal_cards,
    render_virtual_card,
)
from fraudlens.session import (
    MERCHANT_CATEGORIES,
    TRANSACTION_TYPES,
    YES_NO_OPTIONS,
    apply_example,
    format_option,
    inputs_differ_from_last_submission,
    save_widgets_to_draft,
    submit_transaction,
    sync_widgets_from_draft,
    widget_key,
)
from fraudlens.theme import PALETTE


def _render_result_panel() -> None:
    """Render the right-column Risk Assessment panel."""
    render_page_header(
        "Risk assessment",
        "Fraud risk evaluation for the submitted transaction.",
    )
    result = st.session_state.get("last_result")
    last_sub = st.session_state.get("last_submitted_inputs")

    with st.container(border=True):
        if result is None:
            st.markdown(
                f'<div class="fl-gauge-shell">{render_risk_gauge_svg(None, None)}</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="fl-submetrics-grid">'
                f'<div class="fl-submetric">{icon_svg("layers", PALETTE["muted"])}'
                '<div><div class="fl-submetric-label">Model output</div><div class="fl-submetric-value">—</div></div></div>'
                f'<div class="fl-submetric">{icon_svg("shield", PALETTE["muted"])}'
                '<div><div class="fl-submetric-label">Rule score</div><div class="fl-submetric-value">—</div></div></div>'
                f'<div class="fl-submetric">{icon_svg("gauge", PALETTE["muted"])}'
                '<div><div class="fl-submetric-label">Credit utilization</div><div class="fl-submetric-value">—</div></div></div>'
                '</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                '<div class="fl-empty-box">'
                'No transaction assessed yet. Enter attributes or load a preset example, '
                'then select <b>Run risk analysis</b> to compute the hybrid risk score.'
                '</div>',
                unsafe_allow_html=True,
            )
            return

        if inputs_differ_from_last_submission():
            st.markdown(
                f'<div class="fl-stale-banner">{icon_svg("info", PALETTE["warning"])}'
                '<span>Draft inputs changed since last run. Displaying the previous submitted analysis.</span></div>',
                unsafe_allow_html=True,
            )

        if last_sub:
            ctx = (
                f"Submitted: ${float(last_sub['amount']):,.2f} · "
                f"{format_option(last_sub['merchantCategory'])} · "
                f"{format_option(last_sub['transactionType'])}"
            )
            st.markdown(
                f'<div class="fl-context-bar">'
                f'<span>{html.escape(ctx)}</span>'
                f'<span>Not a calibrated probability</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

        gauge_svg = render_risk_gauge_svg(result["score"], result["risk"])
        st.markdown(f'<div class="fl-gauge-shell">{gauge_svg}</div>', unsafe_allow_html=True)

        model_pct = f"{result['model_score']:.1%}"
        rule_pct = f"{result['heuristic']:.1%}"
        util_pct = f"{result['utilization']:.1%}"
        st.markdown(
            '<div class="fl-submetrics-grid">'
            f'<div class="fl-submetric">{icon_svg("layers", PALETTE["primary"])}'
            f'<div><div class="fl-submetric-label">Model output</div><div class="fl-submetric-value">{model_pct}</div></div></div>'
            f'<div class="fl-submetric">{icon_svg("shield", PALETTE["primary"])}'
            f'<div><div class="fl-submetric-label">Rule score</div><div class="fl-submetric-value">{rule_pct}</div></div></div>'
            f'<div class="fl-submetric">{icon_svg("gauge", PALETTE["muted"])}'
            f'<div><div class="fl-submetric-label">Credit utilization</div><div class="fl-submetric-value">{util_pct}</div></div></div>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="fl-formula-note">'
            'Hybrid score = 70% Random Forest output + 30% rule score, clipped to 3–97%. '
            'Credit utilization defaults to 0.0% when credit limit is 0.'
            '</div>',
            unsafe_allow_html=True,
        )
        render_signal_cards(result["signals"])


def render_analyze_page(model, metadata: dict, online: bool) -> None:
    """Render the two-column Transaction Analyzer page."""
    sync_widgets_from_draft()

    with st.container(key="analyze_layout"):
        left, right = st.columns([42, 58], gap="large")
        validation_error: str | None = None

        with left:
            render_page_header(
                "Analyze transaction",
                "Run a real-time fraud risk analysis on a payment transaction.",
            )
            with st.container(border=True):
                render_virtual_card()

                ex1, ex2 = st.columns(2, gap="small")
                ex1.button(
                    "Load routine example",
                    key="btn_load_routine",
                    type="secondary",
                    on_click=apply_example,
                    args=("routine",),
                    width="stretch",
                )
                ex2.button(
                    "Load unusual example",
                    key="btn_load_unusual",
                    type="secondary",
                    on_click=apply_example,
                    args=("unusual",),
                    width="stretch",
                )

                st.markdown('<div class="fl-section-label">Transaction</div>', unsafe_allow_html=True)
                st.number_input(
                    "Amount (USD)",
                    min_value=0.0,
                    step=10.0,
                    format="%.2f",
                    key=widget_key("amount"),
                )
                t_col1, t_col2 = st.columns(2, gap="small")
                t_col1.selectbox(
                    "Transaction type",
                    TRANSACTION_TYPES,
                    key=widget_key("transactionType"),
                    format_func=format_option,
                )
                t_col2.selectbox(
                    "Merchant category",
                    MERCHANT_CATEGORIES,
                    key=widget_key("merchantCategory"),
                    format_func=format_option,
                )

                st.markdown('<div class="fl-section-label">Account balance &amp; limit</div>', unsafe_allow_html=True)
                a_col1, a_col2 = st.columns(2, gap="small")
                a_col1.number_input(
                    "Current balance (USD)",
                    min_value=0.0,
                    step=100.0,
                    format="%.2f",
                    key=widget_key("currentBalance"),
                )
                a_col2.number_input(
                    "Credit limit (USD)",
                    min_value=0.0,
                    step=100.0,
                    format="%.2f",
                    key=widget_key("creditLimit"),
                )

                st.markdown('<div class="fl-section-label">Location &amp; verification</div>', unsafe_allow_html=True)
                l_col1, l_col2 = st.columns(2, gap="small")
                l_col1.number_input(
                    "Distance from home",
                    min_value=0.0,
                    step=1.0,
                    format="%.1f",
                    key=widget_key("distanceFromHome"),
                    help="Use the original project's distance units consistently.",
                )
                l_col2.number_input(
                    "Distance from last transaction",
                    min_value=0.0,
                    step=1.0,
                    format="%.1f",
                    key=widget_key("distanceFromLastTxn"),
                )
                v_col1, v_col2 = st.columns(2, gap="small")
                v_col1.selectbox(
                    "Billing address match",
                    YES_NO_OPTIONS,
                    key=widget_key("addressMatch"),
                    format_func=format_option,
                )
                v_col2.selectbox(
                    "Country match",
                    YES_NO_OPTIONS,
                    key=widget_key("countryMatch"),
                    format_func=format_option,
                )

                st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
                submitted = st.button(
                    "Run risk analysis",
                    key="btn_run_analysis",
                    type="primary",
                    icon=":material/play_arrow:",
                    width="stretch",
                    disabled=not online,
                )

                draft = save_widgets_to_draft()

                if submitted:
                    if not online:
                        validation_error = "Model is unavailable; analysis cannot run."
                    elif float(draft["amount"]) <= 0:
                        validation_error = "Amount must be greater than zero."
                    else:
                        try:
                            submit_transaction(draft, model, metadata)
                        except Exception as exc:
                            validation_error = f"Analysis failed: {exc}"

                if validation_error:
                    st.error(validation_error)

        with right:
            _render_result_panel()
