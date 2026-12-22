"""Session Activity analytics and history page for FraudLens."""
from __future__ import annotations

import html
import streamlit as st

from fraudlens.charts import (
    build_distribution_figure,
    build_timeline_figure,
    compute_distribution,
    render_distribution_legend_html,
)
from fraudlens.components import render_kpi_card, render_page_header
from fraudlens.session import clear_history, history_csv_bytes
from fraudlens.theme import PALETTE, RISK_BG, RISK_COLORS


def _render_history_table(records: list[dict]) -> None:
    """Render newest-first session transaction history with colored progress bars."""
    rows_html: list[str] = []
    for row in records:
        risk = row["Risk level"]
        color = RISK_COLORS.get(risk, PALETTE["primary"])
        bg = RISK_BG.get(risk, "rgba(80, 237, 178, 0.14)")
        score_val = max(0.0, min(100.0, float(row["Risk score"])))
        rows_html.append(
            "<tr>"
            f"<td>{html.escape(row['Time (UTC)'])}</td>"
            f"<td>${row['Amount (USD)']:,.2f}</td>"
            f"<td>{html.escape(row['Transaction type'])}</td>"
            f"<td>{html.escape(row['Merchant category'])}</td>"
            f"<td><div class='fl-score-cell'>"
            f"<span class='fl-score-num' style='color:{color};'>{score_val:.1f}%</span>"
            f"<div class='fl-bar-track'><div class='fl-bar-fill' style='width:{score_val:.1f}%;background:{color};'></div></div>"
            f"</div></td>"
            f"<td><span class='fl-badge' style='color:{color};background:{bg};border:1px solid {color}55;'>{html.escape(risk)}</span></td>"
            "</tr>"
        )

    table_html = (
        '<div class="fl-table-wrap">'
        '<table class="fl-table" aria-label="Session transaction history">'
        '<thead><tr>'
        '<th scope="col">Time (UTC)</th>'
        '<th scope="col">Amount</th>'
        '<th scope="col">Type</th>'
        '<th scope="col">Merchant category</th>'
        '<th scope="col">Risk score</th>'
        '<th scope="col">Risk level</th>'
        '</tr></thead>'
        f'<tbody>{"".join(rows_html)}</tbody>'
        '</table>'
        '</div>'
    )
    st.markdown(table_html, unsafe_allow_html=True)


def render_activity_page() -> None:
    """Render Session Activity summary KPIs, Plotly charts, table, and CSV export."""
    records: list[dict] = st.session_state.get("history", [])

    head_left, head_right = st.columns([2.2, 1.0], gap="medium", vertical_alignment="center")
    with head_left:
        render_page_header(
            "Session activity",
            "Monitor and explore transaction risk in the current session.",
        )
    with head_right:
        act1, act2 = st.columns(2, gap="small")
        act1.download_button(
            "Export CSV",
            data=history_csv_bytes(records),
            file_name="fraudlens_session_activity.csv",
            mime="text/csv",
            type="primary",
            icon=":material/download:",
            disabled=not records,
            width="stretch",
        )
        if act2.button(
            "Clear history",
            key="btn_clear_history",
            type="secondary",
            icon=":material/delete_outline:",
            disabled=not records,
            width="stretch",
        ):
            clear_history()
            st.rerun()

    total_count = len(records)
    elevated_count = sum(1 for r in records if r.get("Risk level") in ("High", "Critical"))
    avg_score = (
        f"{sum(float(r['Risk score']) for r in records) / total_count:.1f}%"
        if total_count > 0
        else "—"
    )

    with st.container(key="activity_kpis"):
        k1, k2, k3 = st.columns(3, gap="medium")
        with k1:
            render_kpi_card(
                "layers",
                str(total_count),
                "Transactions analyzed",
                PALETTE["primary"],
                "rgba(80, 237, 178, 0.14)",
            )
        with k2:
            render_kpi_card(
                "alert",
                str(elevated_count),
                "High or critical",
                PALETTE["high"],
                "rgba(255, 136, 109, 0.15)",
            )
        with k3:
            render_kpi_card(
                "chart",
                avg_score,
                "Average risk score",
                PALETTE["primary"],
                "rgba(80, 237, 178, 0.14)",
            )

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

    with st.container(key="activity_charts"):
        c_left, c_right = st.columns([1.65, 1.0], gap="medium")
        with c_left:
            with st.container(border=True):
                st.markdown('<div class="fl-panel-title">Risk scores over time</div>', unsafe_allow_html=True)
                st.markdown(
                    '<div class="fl-panel-subtitle">Transaction risk score (0–100) in submission order.</div>',
                    unsafe_allow_html=True,
                )
                if records:
                    st.plotly_chart(
                        build_timeline_figure(records),
                        width="stretch",
                        config={"displayModeBar": False},
                    )
                else:
                    st.markdown(
                        '<div class="fl-empty-box">No transactions analyzed yet. '
                        'Submit a transaction on <b>Analyze transaction</b> to plot session risk trends.</div>',
                        unsafe_allow_html=True,
                    )

        with c_right:
            with st.container(border=True):
                st.markdown('<div class="fl-panel-title">Risk distribution</div>', unsafe_allow_html=True)
                noun = "transaction" if total_count == 1 else "transactions"
                st.markdown(
                    f'<div class="fl-panel-subtitle">{total_count} {noun} in this session.</div>',
                    unsafe_allow_html=True,
                )
                if records:
                    donut_col, legend_col = st.columns([1.1, 1.0], gap="small", vertical_alignment="center")
                    with donut_col:
                        st.plotly_chart(
                            build_distribution_figure(records),
                            width="stretch",
                            config={"displayModeBar": False},
                        )
                    with legend_col:
                        counts, total = compute_distribution(records)
                        st.markdown(
                            render_distribution_legend_html(counts, total),
                            unsafe_allow_html=True,
                        )
                else:
                    st.markdown(
                        '<div class="fl-empty-box">Distribution chart appears once at least one transaction is recorded.</div>',
                        unsafe_allow_html=True,
                    )

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown('<div class="fl-panel-title">Recent transactions</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="fl-panel-subtitle">Latest transactions analyzed in this browser session.</div>',
            unsafe_allow_html=True,
        )
        if records:
            _render_history_table(records)
        else:
            st.markdown(
                '<div class="fl-empty-box">Session history is empty. No records stored externally.</div>',
                unsafe_allow_html=True,
            )
