"""Session state, input draft preservation, and scoring history helpers."""
from __future__ import annotations

from datetime import datetime, timezone
import pandas as pd
import streamlit as st

from risk_engine import analyze

PAGES = [
    ("analyze", "Analyze transaction", "analyze"),
    ("activity", "Session activity", "activity"),
    ("intelligence", "Model intelligence", "intelligence"),
]
PAGE_IDS = [p[0] for p in PAGES]

TRANSACTION_TYPES = ["purchase", "refund", "transfer", "cash_advance", "withdrawal"]
MERCHANT_CATEGORIES = [
    "grocery",
    "gas_station",
    "restaurant",
    "online_retail",
    "department_store",
    "travel",
    "healthcare",
    "entertainment",
    "crypto",
    "utilities",
    "other",
]
YES_NO_OPTIONS = ["yes", "no"]

DEFAULT_INPUTS: dict = {
    "amount": 75.0,
    "transactionType": "purchase",
    "merchantCategory": "grocery",
    "currentBalance": 400.0,
    "creditLimit": 5000.0,
    "distanceFromHome": 3.0,
    "distanceFromLastTxn": 5.0,
    "addressMatch": "yes",
    "countryMatch": "yes",
}

EXAMPLES: dict[str, dict] = {
    "routine": dict(DEFAULT_INPUTS),
    "unusual": {
        "amount": 2850.0,
        "transactionType": "purchase",
        "merchantCategory": "crypto",
        "currentBalance": 4600.0,
        "creditLimit": 5000.0,
        "distanceFromHome": 310.0,
        "distanceFromLastTxn": 285.0,
        "addressMatch": "no",
        "countryMatch": "no",
    },
}

WIDGET_PREFIX = "fl_widget_"


def widget_key(field: str) -> str:
    """Return the transient widget key for an input field."""
    return f"{WIDGET_PREFIX}{field}"


def format_option(value: str) -> str:
    """Format snake_case internal values into readable labels."""
    return value.replace("_", " ").title()


def init_session_state() -> None:
    """Ensure all required session-state structures exist."""
    st.session_state.setdefault("active_page", "analyze")
    st.session_state.setdefault("last_rendered_page", None)
    st.session_state.setdefault("history", [])
    st.session_state.setdefault("history_seq", 0)
    st.session_state.setdefault("last_result", None)
    st.session_state.setdefault("last_submitted_inputs", None)
    st.session_state.setdefault("draft_inputs", dict(DEFAULT_INPUTS))
    st.session_state.setdefault("force_widget_sync", True)


def sync_widgets_from_draft() -> None:
    """Copy persisted draft_inputs into widget keys before rendering Analyze form."""
    draft = st.session_state["draft_inputs"]
    entering_analyze = st.session_state.get("last_rendered_page") != "analyze"
    force_sync = st.session_state.get("force_widget_sync", False)
    if entering_analyze or force_sync:
        for field, default_val in DEFAULT_INPUTS.items():
            st.session_state[widget_key(field)] = draft.get(field, default_val)
        st.session_state["force_widget_sync"] = False


def save_widgets_to_draft() -> dict:
    """Persist current widget values into draft_inputs and return a copy."""
    draft = dict(st.session_state["draft_inputs"])
    for field in DEFAULT_INPUTS:
        wkey = widget_key(field)
        if wkey in st.session_state:
            draft[field] = st.session_state[wkey]
    st.session_state["draft_inputs"] = draft
    return dict(draft)


def apply_example(example_key: str) -> None:
    """Load a preset example into draft_inputs and flag widgets to resync."""
    preset = dict(EXAMPLES[example_key])
    st.session_state["draft_inputs"] = preset
    for field, value in preset.items():
        st.session_state[widget_key(field)] = value
    st.session_state["force_widget_sync"] = True


def inputs_differ_from_last_submission() -> bool:
    """Return True when the current draft diverges from last submitted inputs."""
    last_sub = st.session_state.get("last_submitted_inputs")
    if last_sub is None:
        return False
    draft = st.session_state.get("draft_inputs", {})
    for field in DEFAULT_INPUTS:
        a = draft.get(field)
        b = last_sub.get(field)
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            if abs(float(a) - float(b)) > 1e-9:
                return True
        elif a != b:
            return True
    return False


def submit_transaction(data: dict, model, metadata: dict, *, time_seconds: int | None = None) -> dict:
    """Execute FraudLens scoring and prepend a session history record."""
    result = analyze(data, model, metadata, time_seconds=time_seconds)
    now = datetime.now(timezone.utc)
    st.session_state["history_seq"] = st.session_state.get("history_seq", 0) + 1
    seq = st.session_state["history_seq"]
    record = {
        "seq": seq,
        "Time (UTC)": now.strftime("%Y-%m-%d %H:%M:%S"),
        "time_short": now.strftime("%H:%M:%S"),
        "Amount (USD)": float(data["amount"]),
        "Transaction type": format_option(data["transactionType"]),
        "Merchant category": format_option(data["merchantCategory"]),
        "Risk score": round(result["score"] * 100, 2),
        "Risk level": result["risk"],
        "Model score (%)": round(result["model_score"] * 100, 2),
        "Rule score (%)": round(result["heuristic"] * 100, 2),
        "Credit utilization (%)": round(result["utilization"] * 100, 2),
    }
    st.session_state["last_result"] = result
    st.session_state["last_submitted_inputs"] = dict(data)
    st.session_state["history"].insert(0, record)
    return result


def clear_history() -> None:
    """Clear session transaction history and last assessment result."""
    st.session_state["history"] = []
    st.session_state["history_seq"] = 0
    st.session_state["last_result"] = None
    st.session_state["last_submitted_inputs"] = None


def history_dataframe(records: list[dict]) -> pd.DataFrame:
    """Convert session history records into a clean exportable DataFrame."""
    columns = [
        "Time (UTC)",
        "Amount (USD)",
        "Transaction type",
        "Merchant category",
        "Risk score",
        "Risk level",
        "Model score (%)",
        "Rule score (%)",
        "Credit utilization (%)",
    ]
    if not records:
        return pd.DataFrame(columns=columns)
    return pd.DataFrame([{c: row[c] for c in columns} for row in records])


def history_csv_bytes(records: list[dict]) -> bytes:
    """Serialize session history into UTF-8 CSV bytes for download."""
    return history_dataframe(records).to_csv(index=False).encode("utf-8")
