"""Reusable UI components, navigation shell, and SVG risk gauge for FraudLens."""
from __future__ import annotations

import html
import math
import streamlit as st

from fraudlens.assets import BRAND_SHIELD_SVG, SIDEBAR_WAVE_SVG, VIRTUAL_CARD_SVG, icon_svg
from fraudlens.session import PAGES
from fraudlens.theme import PALETTE, RISK_BG, RISK_COLORS

GAUGE_SEGMENT_COLORS = [
    "#2CE59B",  # 0-10%
    "#50EDB2",  # 10-20%
    "#8AE88E",  # 20-30%
    "#D4E16A",  # 30-40%
    "#F6D365",  # 40-50%
    "#FAAC64",  # 50-60%
    "#FF886D",  # 60-70%
    "#FC6C73",  # 70-80%
    "#FA527B",  # 80-90%
    "#F23D6B",  # 90-100%
]

MOBILE_LABELS = {
    "analyze": "Analyze",
    "activity": "Activity",
    "intelligence": "Model",
}

SIDEBAR_ICONS = {
    "analyze": ":material/credit_card:",
    "activity": ":material/monitoring:",
    "intelligence": ":material/hub:",
}


def classify_risk(score: float) -> str:
    """Map normalized risk score [0, 1] to FraudLens risk classification."""
    if score >= 0.70:
        return "Critical"
    if score >= 0.50:
        return "High"
    if score >= 0.30:
        return "Medium"
    return "Low"


def compute_needle_geometry(
    score: float,
    cx: float = 220.0,
    cy: float = 202.0,
    radius: float = 140.0,
) -> tuple[float, float, float]:
    """Compute (angle_rad, tip_x, tip_y) for normalized score s in [0, 1]."""
    s = max(0.0, min(1.0, float(score)))
    angle = math.pi * (1.0 - s)
    tip_x = cx + radius * math.cos(angle)
    tip_y = cy - radius * math.sin(angle)
    return angle, tip_x, tip_y


def _arc_segment_path(
    cx: float,
    cy: float,
    r_in: float,
    r_out: float,
    a_start: float,
    a_end: float,
) -> str:
    """Build an SVG path for an annular sector from angle a_start to a_end (radians)."""
    x_out_start = cx + r_out * math.cos(a_start)
    y_out_start = cy - r_out * math.sin(a_start)
    x_out_end = cx + r_out * math.cos(a_end)
    y_out_end = cy - r_out * math.sin(a_end)
    x_in_end = cx + r_in * math.cos(a_end)
    y_in_end = cy - r_in * math.sin(a_end)
    x_in_start = cx + r_in * math.cos(a_start)
    y_in_start = cy - r_in * math.sin(a_start)
    return (
        f"M {x_out_start:.2f} {y_out_start:.2f} "
        f"A {r_out:.2f} {r_out:.2f} 0 0 1 {x_out_end:.2f} {y_out_end:.2f} "
        f"L {x_in_end:.2f} {y_in_end:.2f} "
        f"A {r_in:.2f} {r_in:.2f} 0 0 0 {x_in_start:.2f} {y_in_start:.2f} Z"
    )


def render_risk_gauge_svg(score: float | None, risk_label: str | None) -> str:
    """Generate a responsive segmented semicircular SVG risk gauge."""
    cx, cy = 220.0, 202.0
    r_in, r_out = 108.0, 148.0
    r_needle = 140.0

    lit_segments_svg: list[str] = []
    dim_segments_svg: list[str] = []
    s_norm = None if score is None else max(0.0, min(1.0, float(score)))
    for i, color in enumerate(GAUGE_SEGMENT_COLORS):
        start_s = i * 0.1
        end_s = (i + 1) * 0.1
        pad_left = 0.004 if i == 0 else 0.015
        pad_right = 0.004 if i == 9 else 0.015
        a_start = math.pi * (1.0 - start_s) - pad_left
        a_end = math.pi * (1.0 - end_s) + pad_right
        path_d = _arc_segment_path(cx, cy, r_in, r_out, a_start, a_end)
        if s_norm is None:
            dim_segments_svg.append(
                f'<path d="{path_d}" fill="#243549" fill-opacity="0.55" />'
            )
        else:
            is_lit = s_norm > (start_s + 1e-9)
            if is_lit:
                lit_segments_svg.append(
                    f'<path d="{path_d}" fill="{color}" fill-opacity="1" />'
                )
            else:
                dim_segments_svg.append(
                    f'<path d="{path_d}" fill="{color}" fill-opacity="0.22" />'
                )

    # Threshold ticks at 0%, 30%, 50%, 70%, 100%
    ticks_svg: list[str] = []
    for pct, anchor in [(0, "end"), (30, "end"), (50, "middle"), (70, "start"), (100, "start")]:
        t_angle = math.pi * (1.0 - pct / 100.0)
        tx = cx + (r_out + 14.0) * math.cos(t_angle)
        ty = cy - (r_out + 14.0) * math.sin(t_angle)
        if pct in (0, 100):
            ty += 4.0
        elif pct == 50:
            ty -= 3.0
        ticks_svg.append(
            f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" '
            f'fill="#8EA3BA" font-family="DM Sans, Segoe UI, sans-serif" '
            f'font-size="11" font-weight="600">{pct}%</text>'
        )

    if s_norm is None or not risk_label:
        needle_svg = (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" fill="#101B2B" stroke="#354B63" stroke-width="2.5"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.5" fill="#526982"/>'
        )
        readout_svg = (
            f'<text x="{cx:.1f}" y="146" text-anchor="middle" fill="#6F859E" '
            f'font-family="Manrope, Segoe UI, sans-serif" font-size="40" font-weight="800">—</text>'
            f'<rect x="142" y="160" width="156" height="26" rx="13" fill="rgba(37,55,75,0.45)" stroke="#2E435B"/>'
            f'<text x="{cx:.1f}" y="177" text-anchor="middle" fill="#A2B4CA" '
            f'font-family="Manrope, Segoe UI, sans-serif" font-size="11" font-weight="700" letter-spacing="1.1">AWAITING INPUT</text>'
        )
        aria = "Risk gauge awaiting transaction analysis"
    else:
        angle, tip_x, tip_y = compute_needle_geometry(s_norm, cx=cx, cy=cy, radius=r_needle)
        perp = angle + math.pi / 2.0
        base_half = 5.0
        b1_x = cx + base_half * math.cos(perp)
        b1_y = cy - base_half * math.sin(perp)
        b2_x = cx - base_half * math.cos(perp)
        b2_y = cy + base_half * math.sin(perp)
        # Taper slightly backward behind center for balanced pointer silhouette
        tail_x = cx - 10.0 * math.cos(angle)
        tail_y = cy + 10.0 * math.sin(angle)

        risk_color = RISK_COLORS.get(risk_label, PALETTE["primary"])
        pill_bg = RISK_BG.get(risk_label, "rgba(80, 237, 178, 0.14)")
        pct_text = f"{s_norm * 100:.1f}%"
        badge_text = html.escape(f"{risk_label.upper()} RISK")
        aria = f"Risk score {pct_text}, {risk_label} risk"

        needle_svg = (
            f'<g class="fl-needle-anim" style="transform-origin: {cx:.1f}px {cy:.1f}px;">'
            f'<polygon points="{b1_x:.2f},{b1_y:.2f} {tip_x:.2f},{tip_y:.2f} {b2_x:.2f},{b2_y:.2f} {tail_x:.2f},{tail_y:.2f}" '
            f'fill="#F3F7FC" fill-opacity="0.96"/>'
            f'</g>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="12.5" fill="#101B2B" stroke="#8FA5BC" stroke-width="2.4"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.5" fill="{risk_color}"/>'
        )
        readout_svg = (
            f'<text x="{cx:.1f}" y="146" text-anchor="middle" fill="#F3F7FC" '
            f'stroke="#101B2B" stroke-width="8" paint-order="stroke" stroke-linejoin="round" '
            f'font-family="Manrope, Segoe UI, sans-serif" font-size="42" font-weight="800" '
            f'style="font-variant-numeric:tabular-nums">{pct_text}</text>'
            f'<rect x="148" y="159" width="144" height="27" rx="13.5" fill="#101B2B" fill-opacity="0.92"/>'
            f'<rect x="148" y="159" width="144" height="27" rx="13.5" fill="{pill_bg}" stroke="{risk_color}" stroke-opacity="0.55"/>'
            f'<text x="{cx:.1f}" y="176.5" text-anchor="middle" fill="{risk_color}" '
            f'font-family="Manrope, Segoe UI, sans-serif" font-size="11.5" font-weight="800" letter-spacing="1.05">{badge_text}</text>'
        )

    return (
        f'<svg viewBox="0 0 440 236" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(aria)}">'
        '<defs>'
        '<filter id="fl-arc-glow" x="-15%" y="-15%" width="130%" height="130%">'
        '<feGaussianBlur stdDeviation="3.2" result="blur"/>'
        '<feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>'
        '</filter>'
        '</defs>'
        f'<g>{"".join(dim_segments_svg)}</g>'
        f'<g filter="url(#fl-arc-glow)">{"".join(lit_segments_svg)}</g>'
        f'<g>{"".join(ticks_svg)}</g>'
        f'<g>{needle_svg}</g>'
        f'<g>{readout_svg}</g>'
        f'</svg>'
    )


def render_sidebar(online: bool) -> str:
    """Render sidebar navigation shell and return the active page ID."""
    active_page = st.session_state.get("active_page", "analyze")

    with st.sidebar:
        st.markdown(
            f'<div class="fl-brand-row">{BRAND_SHIELD_SVG}<span class="fl-brand-name">FraudLens</span></div>',
            unsafe_allow_html=True,
        )
        pill_cls = "fl-status-pill fl-status-pill--online" if online else "fl-status-pill"
        dot_cls = "fl-status-dot fl-status-dot--online" if online else "fl-status-dot fl-status-dot--offline"
        status_label = "Model loaded" if online else "Model unavailable"
        st.markdown(
            f'<div class="{pill_cls}" role="status"><span class="{dot_cls}"></span><span>{status_label}</span></div>',
            unsafe_allow_html=True,
        )

        for page_id, label, _ in PAGES:
            is_active = active_page == page_id
            if st.button(
                label,
                key=f"nav_sidebar_{page_id}",
                type="primary" if is_active else "secondary",
                icon=SIDEBAR_ICONS[page_id],
                width="stretch",
            ):
                if active_page != page_id:
                    st.session_state["active_page"] = page_id
                    st.rerun()

        st.markdown(
            f'<div class="fl-sidebar-footer">'
            f'<div class="fl-sidebar-note">CPU Random Forest · Session memory only</div>'
            f'<div class="fl-sidebar-wave">{SIDEBAR_WAVE_SVG}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    return st.session_state.get("active_page", "analyze")


def render_mobile_nav(active_page: str) -> None:
    """Render a compact responsive navigation bar visible only on narrow screens."""
    with st.container(key="mobile_nav"):
        cols = st.columns(len(PAGES))
        for col, (page_id, _, _) in zip(cols, PAGES):
            with col:
                is_active = active_page == page_id
                if st.button(
                    MOBILE_LABELS[page_id],
                    key=f"nav_mobile_{page_id}",
                    type="primary" if is_active else "secondary",
                    width="stretch",
                ):
                    if active_page != page_id:
                        st.session_state["active_page"] = page_id
                        st.rerun()


def render_page_header(title: str, subtitle: str) -> None:
    """Render consistent FraudLens page heading and description."""
    st.markdown(
        f'<div class="fl-page-header">'
        f'<div class="fl-page-title" role="heading" aria-level="1">{html.escape(title)}</div>'
        f'<p class="fl-page-subtitle">{html.escape(subtitle)}</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_virtual_card() -> None:
    """Render the local brushed-metal virtual card SVG illustration."""
    st.markdown(
        f'<div class="fl-card-wrap">{VIRTUAL_CARD_SVG}</div>',
        unsafe_allow_html=True,
    )


def render_kpi_card(icon_name: str, value: str, label: str, accent: str, tint_bg: str) -> None:
    """Render a summary metric card with outline icon and tabular number."""
    st.markdown(
        f'<div class="fl-kpi-card">'
        f'<div class="fl-kpi-icon" style="background:{tint_bg};color:{accent};">{icon_svg(icon_name, accent)}</div>'
        f'<div><div class="fl-kpi-value">{html.escape(value)}</div>'
        f'<div class="fl-kpi-label">{html.escape(label)}</div></div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def _signal_tier(weight: float) -> tuple[str, str, str]:
    if weight >= 0.20:
        return "CRITICAL", PALETTE["critical"], RISK_BG["Critical"]
    if weight >= 0.14:
        return "HIGH", PALETTE["high"], RISK_BG["High"]
    return "MEDIUM", PALETTE["warning"], RISK_BG["Medium"]


def render_signal_cards(signals: list[tuple[str, float, bool]]) -> None:
    """Render only active triggered signals, sorted descending by rule weight."""
    active = [(label, weight) for label, weight, is_on in signals if is_on]
    active.sort(key=lambda item: (-item[1], item[0]))

    st.markdown(
        f'<div class="fl-signals-title">Triggered signals ({len(active)})</div>',
        unsafe_allow_html=True,
    )

    if not active:
        st.markdown(
            f'<div class="fl-signal-card" style="border-color:rgba(80,237,178,0.32);">'
            f'<div class="fl-signal-left">'
            f'{icon_svg("check", PALETTE["primary"])}'
            f'<div><div class="fl-signal-name">No elevated rule-based signals triggered</div>'
            f'<div class="fl-signal-desc">Base rule floor remains 15.0% before 3–97% clipping.</div></div>'
            f'</div>'
            f'<span class="fl-badge" style="color:{PALETTE["primary"]};background:{RISK_BG["Low"]};border:1px solid rgba(80,237,178,0.35);">CLEAR</span>'
            f'</div>',
            unsafe_allow_html=True,
        )
        return

    cards_html: list[str] = []
    for label, weight in active:
        tier, color, bg = _signal_tier(weight)
        cards_html.append(
            f'<div class="fl-signal-card">'
            f'<div class="fl-signal-left">'
            f'{icon_svg("alert", color)}'
            f'<div>'
            f'<div class="fl-signal-name">{html.escape(label)}</div>'
            f'<div class="fl-signal-desc">Rule addition: +{weight:.0%} to base score before clipping</div>'
            f'</div>'
            f'</div>'
            f'<span class="fl-badge" style="color:{color};background:{bg};border:1px solid {color}55;">+{weight:.0%} · {tier}</span>'
            f'</div>'
        )
    st.markdown("".join(cards_html), unsafe_allow_html=True)
