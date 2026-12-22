"""Model Intelligence & transparency page for FraudLens."""
from __future__ import annotations

import html
import streamlit as st

from fraudlens.components import render_kpi_card, render_page_header
from fraudlens.theme import PALETTE


def render_intelligence_page(model, metadata: dict, online: bool) -> None:
    """Render model architecture, dynamic metadata metrics, pipeline, and limitations."""
    render_page_header(
        "Model intelligence",
        "Inspect the loaded classifier, metadata metrics, and hybrid scoring pipeline.",
    )

    if not online or model is None or not metadata:
        st.error("Model assets could not be loaded. Check model.pkl and model_metadata.json.")
        return

    model_name = type(model).__name__
    n_features = int(model.n_features_in_)
    metrics = metadata.get("metrics", {})

    id1, id2 = st.columns(2, gap="medium")
    with id1:
        render_kpi_card(
            "layers",
            model_name,
            "Loaded scikit-learn classifier (CPU)",
            PALETTE["primary"],
            "rgba(80, 237, 178, 0.14)",
        )
    with id2:
        render_kpi_card(
            "chart",
            f"{n_features} features",
            "Expected model input vector (Time, V1–V28, Amount)",
            PALETTE["primary"],
            "rgba(80, 237, 178, 0.14)",
        )

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    metric_specs = [
        ("accuracy", "Accuracy"),
        ("precision", "Precision"),
        ("recall", "Recall"),
        ("f1", "F1 score"),
        ("auc", "ROC AUC"),
    ]
    m_cols = st.columns(len(metric_specs), gap="small")
    for col, (key, label) in zip(m_cols, metric_specs):
        val = metrics.get(key)
        formatted = f"{float(val):.2%}" if isinstance(val, (int, float)) else "—"
        with col:
            st.markdown(
                f'<div class="fl-kpi-card fl-metric-mini" style="padding:14px 16px;">'
                f'<div><div class="fl-kpi-value" style="font-size:1.45rem;">{html.escape(formatted)}</div>'
                f'<div class="fl-kpi-label">{html.escape(label)}</div></div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    st.caption(
        "Metrics above are read dynamically from model_metadata.json for the standalone offline classifier. "
        "They do not validate the synthetic hybrid UI pipeline."
    )

    with st.container(border=True):
        st.markdown('<div class="fl-panel-title">Hybrid scoring pipeline</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="fl-panel-subtitle">Exact execution sequence inside <code>risk_engine.analyze()</code>.</div>',
            unsafe_allow_html=True,
        )
        stages = [
            ("1", "Transaction Inputs", "Validates 9 form fields: amount, type, category, balance, limit, distances, address & country match."),
            ("2", "Rule-based Assessment", "Evaluates 9 weighted rules added to a 0.15 floor, then clips rule score h to [0.03, 0.97]."),
            ("3", "Feature Construction", "Interpolates synthetic V1–V28 between class_0_mean & class_1_mean using h, plus UTC Time & Amount."),
            ("4", "Random Forest Prediction", f"Runs {model_name} predict_proba on the {n_features}-feature array for class-1 output."),
            ("5", "Hybrid Risk Score", "Blends 70% model output + 30% rule score, clipped to 3–97%, then maps to Low, Medium, High, or Critical."),
        ]
        arrow_html = '<span class="fl-stage-arrow" aria-hidden="true">&rarr;</span>'
        stage_html = "".join(
            f'<div class="fl-stage">'
            f'<div class="fl-stage-head">'
            f'<div class="fl-stage-num">{num}</div>'
            f'{arrow_html if num != "5" else ""}'
            f'</div>'
            f'<div class="fl-stage-title">{html.escape(title)}</div>'
            f'<div class="fl-stage-desc">{html.escape(desc)}</div>'
            f'</div>'
            for num, title, desc in stages
        )
        st.markdown(f'<div class="fl-pipeline">{stage_html}</div>', unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    with st.container(key="intelligence_cols"):
        col_left, col_right = st.columns(2, gap="large")

        with col_left:
            with st.container(border=True):
                st.markdown('<div class="fl-panel-title">Scoring methodology</div>', unsafe_allow_html=True)
                st.markdown(
                    """
- **Rule-based score (`h`)**: Starts at `0.15`, adds weights for triggered rules, and clips to `3%–97%`:
  - Amount > `$2,000` (`+22%`), Amount > `$500` (`+18%`), Purchase > `$1,000` (`+8%`)
  - Country mismatch (`+20%`), Billing address mismatch (`+15%`)
  - Distance from last txn > `200` (`+16%`), Distance from home > `100` (`+14%`)
  - Credit utilization > `80%` (`+12%`), Online retail or crypto (`+10%`)
- **Synthetic PCA interpolation**: `V_i = (1 - h) * class_0_mean[V_i] + h * class_1_mean[V_i]` for `i = 1..28`.
- **Hybrid blend & tiers**: `0.70 * model_score + 0.30 * h`, clipped to `3%–97%`. Thresholds: **Low** `< 30%`, **Medium** `30%–<50%`, **High** `50%–<70%`, **Critical** `>= 70%`.
                    """.strip()
                )

        with col_right:
            with st.container(border=True):
                st.markdown('<div class="fl-panel-title">Synthetic feature limitations</div>', unsafe_allow_html=True)
                st.markdown(
                    """
- **Synthetic PCA inputs**: `V1–V28` are not measured transaction embeddings; they are linearly interpolated from stored class means using the rule score `h`.
- **Timestamp proxy**: `Time` is computed from current seconds since UTC midnight (`time.time() % 86400`), rather than the original training time window.
- **Not a calibrated probability**: Because inputs are synthetic and blended with hand-authored rules, the output is a **hybrid risk score**, not a calibrated probability of fraud.
- **Evaluation scope**: Reported `model_metadata.json` metrics describe the classifier on its original test split and do not validate real-world decisions or this UI mapping.
                    """.strip()
                )
