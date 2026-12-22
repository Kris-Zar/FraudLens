"""Interactive Plotly visualizations for FraudLens Session Activity."""
from __future__ import annotations

import html
import plotly.graph_objects as go

from fraudlens.theme import PALETTE, RISK_COLORS

RISK_ORDER = ["Low", "Medium", "High", "Critical"]


def build_timeline_figure(records: list[dict]) -> go.Figure:
    """Build chronological linear area chart of session risk scores (0-100)."""
    ordered = sorted(records, key=lambda r: r["seq"])
    x_vals = [r["seq"] for r in ordered]
    y_vals = [float(r["Risk score"]) for r in ordered]
    tick_labels = [r["time_short"] for r in ordered]
    custom = [
        [
            r["seq"],
            r["Time (UTC)"],
            r["Merchant category"],
            r["Amount (USD)"],
            r["Risk level"],
        ]
        for r in ordered
    ]

    fig = go.Figure()

    # Subtle threshold guide at 50% (High risk boundary)
    fig.add_hline(
        y=50,
        line_width=1,
        line_dash="dot",
        line_color="rgba(255, 136, 109, 0.35)",
    )

    mode = "lines+markers" if len(ordered) > 1 else "markers"
    if len(ordered) > 1:
        fig.add_trace(
            go.Scatter(
                x=x_vals,
                y=y_vals,
                mode="lines",
                line=dict(color="rgba(80, 237, 178, 0.18)", width=7.5, shape="linear"),
                hoverinfo="skip",
                showlegend=False,
            )
        )
    fig.add_trace(
        go.Scatter(
            x=x_vals,
            y=y_vals,
            mode=mode,
            name="Risk score",
            line=dict(color=PALETTE["primary"], width=2.6, shape="linear"),
            marker=dict(
                size=7 if len(ordered) > 1 else 10,
                color=PALETTE["primary"],
                line=dict(width=1.5, color=PALETTE["bg"]),
            ),
            fill="tozeroy" if len(ordered) > 1 else None,
            fillgradient=dict(
                type="vertical",
                colorscale=[
                    [0.0, "rgba(80, 237, 178, 0.02)"],
                    [1.0, "rgba(80, 237, 178, 0.36)"],
                ],
            )
            if len(ordered) > 1
            else None,
            customdata=custom,
            hovertemplate=(
                "<b>Txn #%{customdata[0]}</b> · %{customdata[1]} UTC<br>"
                "%{customdata[2]} · $%{customdata[3]:,.2f}<br>"
                "Risk score: <b>%{y:.1f}%</b> (%{customdata[4]})<extra></extra>"
            ),
        )
    )

    # Highlight elevated transactions (>= 50%)
    elevated = [r for r in ordered if float(r["Risk score"]) >= 50.0]
    if elevated:
        ex_x = [r["seq"] for r in elevated]
        ex_y = [float(r["Risk score"]) for r in elevated]
        ex_colors = [RISK_COLORS.get(r["Risk level"], PALETTE["high"]) for r in elevated]
        ex_custom = [
            [
                r["seq"],
                r["Time (UTC)"],
                r["Merchant category"],
                r["Amount (USD)"],
                r["Risk level"],
            ]
            for r in elevated
        ]
        fig.add_trace(
            go.Scatter(
                x=ex_x,
                y=ex_y,
                mode="markers",
                marker=dict(
                    size=18,
                    color=ex_colors,
                    opacity=0.22,
                ),
                hoverinfo="skip",
                showlegend=False,
            )
        )
        fig.add_trace(
            go.Scatter(
                x=ex_x,
                y=ex_y,
                mode="markers",
                name="High / critical (>=50%)",
                marker=dict(
                    size=10,
                    color=ex_colors,
                    line=dict(width=2, color=PALETTE["bg"]),
                ),
                customdata=ex_custom,
                hovertemplate=(
                    "<b>Elevated Txn #%{customdata[0]}</b> · %{customdata[1]} UTC<br>"
                    "%{customdata[2]} · $%{customdata[3]:,.2f}<br>"
                    "Risk score: <b>%{y:.1f}%</b> (%{customdata[4]})<extra></extra>"
                ),
            )
        )

    # Decimate tick labels if there are many submissions while preserving every point
    if len(x_vals) > 8:
        step = max(1, len(x_vals) // 7)
        shown_vals = x_vals[::step]
        shown_text = tick_labels[::step]
    else:
        shown_vals = x_vals
        shown_text = tick_labels

    x_pad = 0.45 if len(x_vals) == 1 else 0.25
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=290,
        margin=dict(l=44, r=16, t=12, b=36),
        font=dict(family="DM Sans, Segoe UI, sans-serif", color=PALETTE["muted"], size=12),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1.0,
            font=dict(size=11.5, color=PALETTE["muted"]),
            bgcolor="rgba(0,0,0,0)",
        ),
        hoverlabel=dict(
            bgcolor="#0C1524",
            bordercolor=PALETTE["border"],
            font=dict(color=PALETTE["text"], size=12.5, family="DM Sans, Segoe UI, sans-serif"),
        ),
        xaxis=dict(
            tickmode="array",
            tickvals=shown_vals,
            ticktext=shown_text,
            range=[min(x_vals) - x_pad, max(x_vals) + x_pad],
            showgrid=True,
            gridcolor="rgba(37, 55, 75, 0.45)",
            zeroline=False,
            linecolor=PALETTE["border"],
        ),
        yaxis=dict(
            title=dict(text="Risk score", font=dict(size=12, color=PALETTE["muted"])),
            range=[0, 102],
            tickvals=[0, 20, 40, 60, 80, 100],
            showgrid=True,
            gridcolor="rgba(37, 55, 75, 0.55)",
            zeroline=False,
        ),
    )
    return fig


def compute_distribution(records: list[dict]) -> tuple[dict[str, int], int]:
    """Compute exact counts per risk level in canonical order."""
    counts = {tier: 0 for tier in RISK_ORDER}
    for row in records:
        tier = row.get("Risk level")
        if tier in counts:
            counts[tier] += 1
    total = sum(counts.values())
    return counts, total


def build_distribution_figure(records: list[dict]) -> go.Figure:
    """Build donut chart of risk tier distribution with central total readout."""
    counts, total = compute_distribution(records)
    labels = [tier for tier in RISK_ORDER if counts[tier] > 0]
    values = [counts[tier] for tier in labels]
    colors = [RISK_COLORS[tier] for tier in labels]

    fig = go.Figure(
        data=[
            go.Pie(
                labels=labels,
                values=values,
                hole=0.68,
                sort=False,
                direction="clockwise",
                marker=dict(colors=colors, line=dict(color=PALETTE["surface"], width=3)),
                textinfo="none",
                hovertemplate="<b>%{label} risk</b><br>Transactions: %{value}<br>Share: %{percent}<extra></extra>",
            )
        ]
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=248,
        margin=dict(l=4, r=4, t=8, b=8),
        showlegend=False,
        hoverlabel=dict(
            bgcolor="#0C1524",
            bordercolor=PALETTE["border"],
            font=dict(color=PALETTE["text"], size=12.5, family="DM Sans, Segoe UI, sans-serif"),
        ),
        annotations=[
            dict(
                text=(
                    f"<b style='font-size:28px;color:{PALETTE['text']}'>{total}</b>"
                    f"<br><span style='font-size:12px;color:{PALETTE['muted']}'>"
                    f"{'Transaction' if total == 1 else 'Transactions'}</span>"
                ),
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(family="Manrope, Segoe UI, sans-serif"),
            )
        ],
    )
    return fig


def render_distribution_legend_html(counts: dict[str, int], total: int) -> str:
    """Return HTML markup for the color-coordinated donut breakdown legend."""
    rows_html: list[str] = []
    for tier in RISK_ORDER:
        cnt = counts[tier]
        pct = (cnt / total * 100.0) if total > 0 else 0.0
        color = RISK_COLORS[tier]
        rows_html.append(
            f'<div class="fl-legend-row">'
            f'<span class="fl-legend-left">'
            f'<span class="fl-legend-swatch" style="background:{color};"></span>'
            f'<span>{html.escape(tier)}</span>'
            f'</span>'
            f'<span class="fl-legend-val">{cnt} ({pct:.0f}%)</span>'
            f'</div>'
        )
    return f'<div class="fl-donut-legend">{"".join(rows_html)}</div>'
