---
title: FraudLens
sdk: docker
app_port: 7860
---

# FraudLens — Risk Observatory

A modular Streamlit redesign of the FraudLens portfolio prototype. Uses the original CPU-based `RandomForestClassifier` (`model.pkl`) and 9-rule hybrid scoring engine (`risk_engine.py`) without retraining or modifying the model.

## Project structure

- `streamlit_app.py` — Thin application entrypoint with cached model loading (`@st.cache_resource`)
- `risk_engine.py` — Preserved hybrid scoring pipeline and schema validation
- `fraudlens/` — Modular UI package (`assets.py`, `session.py`, `components.py`, `charts.py`, and `pages/`)
- `fraudlens/theme.py` — In-app CSS injected by the entrypoint (no `.streamlit/config.toml` is required in this checkout)
- `tests/` — Unit, gauge geometry, Plotly chart, and Streamlit `AppTest` checks

## Run locally (Python 3.12)

```bash
git clone https://github.com/Kris-Zar/FraudLens.git
cd FraudLens
python -m venv .venv
```

Activate the environment (`.venv\Scripts\activate` in Windows CMD, `.\.venv\Scripts\Activate.ps1` in PowerShell, or `source .venv/bin/activate` on macOS/Linux), then run:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m streamlit run streamlit_app.py
```

## Try the prototype

1. On **Analyze transaction**, select **Load routine example**, then **Run risk analysis**. Repeat with **Load unusual example** to compare the two scores and rule signals.
2. Open **Session activity** to review both assessments, charts and **Export CSV**. **Clear history** resets the session assessments.
3. Open **Model intelligence** to inspect model information. Return to **Analyze transaction** to continue testing with your draft inputs.

The supplied unit and Streamlit AppTest checks cover the example scores at a fixed timestamp, navigation, CSV export, invalid amounts and the zero-credit-limit case. Use only the repository's trusted model artifact: pickle files can execute code when loaded.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub (including the 1.3 MB `model.pkl`, `model_metadata.json`, `requirements.txt`, `fraudlens/`, and `streamlit_app.py`).
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Click **New app**, select your repository, branch `main`, main file path `streamlit_app.py`, and Python `3.12`.
4. Click **Deploy**. No secrets, GPU, or external database are needed.

## Hugging Face Spaces

The included `Dockerfile` can also serve the Streamlit app on port `7860` in a Docker Space.

## Validation and limitations

- Historical metrics in `model_metadata.json` describe the original classifier only.
- Nine hand-authored rules determine a heuristic score; the 28 PCA features (`V1–V28`) are interpolated between stored class means based on that score.
- The existing 30/70 blend and risk thresholds (`<30%` Low, `30%–<50%` Medium, `50%–<70%` High, `>=70%` Critical) are preserved. The displayed number is a hybrid risk score, not a calibrated fraud probability.
- Session activity is held in Streamlit session state on the server, not in a permanent database. Use synthetic examples rather than real financial or personal data; exporting CSV creates a separate local file.
