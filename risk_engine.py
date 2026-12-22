"""FraudLens legacy hybrid scoring pipeline, independent of its web framework."""
from pathlib import Path
import json
import pickle
import time
import math
import numpy as np

ROOT = Path(__file__).resolve().parent

def load_assets():
    # Only load the trusted artifact from the project's original repository.
    with (ROOT / "model_metadata.json").open() as f:
        metadata = json.load(f)
    with (ROOT / "model.pkl").open("rb") as f:
        model = pickle.load(f)
    if model.n_features_in_ != 30 or list(model.classes_) != [0, 1]:
        raise ValueError("Unexpected model schema.")
    return model, metadata

def analyze(data, model, metadata, *, time_seconds=None):
    def number(key):
        v = float(data[key])
        if not math.isfinite(v) or v < 0:
            raise ValueError(f"{key} must be a finite nonnegative number.")
        return v

    amount = number("amount")
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    home = number("distanceFromHome")
    last = number("distanceFromLastTxn")
    balance = number("currentBalance")
    limit = number("creditLimit")
    utilization = balance / limit if limit > 0 else 0
    signals = [
        ("Amount above $500", 0.18, amount > 500),
        ("Amount above $2,000", 0.22, amount > 2000),
        ("Distance from home above 100", 0.14, home > 100),
        ("Distance from last transaction above 200", 0.16, last > 200),
        ("Credit utilization above 80%", 0.12, utilization > .8),
        ("Billing address mismatch", 0.15, data["addressMatch"] == "no"),
        ("Country mismatch", 0.20, data["countryMatch"] == "no"),
        ("Online retail or cryptocurrency", 0.10, data["merchantCategory"] in ("online_retail", "crypto")),
        ("Purchase above $1,000", 0.08, data["transactionType"] == "purchase" and amount > 1000),
    ]
    base = float(np.clip(.15 + sum(weight for _, weight, active in signals if active), .03, .97))
    v = [(1-base)*metadata["class_0_mean"][f"V{i}"] + base*metadata["class_1_mean"][f"V{i}"] for i in range(1,29)]
    ts = int(time.time() % 86400) if time_seconds is None else int(time_seconds)
    features = np.array([[ts, *v, amount]], dtype=float)
    ml = float(model.predict_proba(features)[0][1])
    score = float(np.clip(.3*base + .7*ml, .03, .97))
    risk = "Critical" if score >= .7 else "High" if score >= .5 else "Medium" if score >= .3 else "Low"
    return {"score": score, "risk": risk, "heuristic": base, "model_score": ml, "signals": signals, "utilization": utilization, "time_seconds": ts}
