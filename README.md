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
- `fraudlens/` — Modular UI package (`theme.py`, `assets.py`, `session.py`, `components.py`, `charts.py`, and `pages/`)
- `.streamlit/config.toml` — Dark fintech theme and minimal toolbar configuration
- `tests/` — Unit, gauge geometry, Plotly chart, and Streamlit `AppTest` checks

## Run locally (Python 3.12)

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m streamlit run streamlit_app.py
```

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub (including the 1.3 MB `model.pkl`, `model_metadata.json`, `.streamlit/config.toml`, `requirements.txt`, `fraudlens/`, and `streamlit_app.py`).
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Click **New app**, select your repository, branch `main`, main file path `streamlit_app.py`, and Python `3.12`.
4. Click **Deploy**. No secrets, GPU, or external database are needed.

## Hugging Face Spaces

The included `Dockerfile` can also serve the Streamlit app on port `7860` in a Docker Space.

## Validation and limitations

- Historical metrics in `model_metadata.json` describe the original classifier only.
- Nine hand-authored rules determine a heuristic score; the 28 PCA features (`V1–V28`) are interpolated between stored class means based on that score.
- The existing 30/70 blend and risk thresholds (`<30%` Low, `30%–<50%` Medium, `50%–<70%` High, `>=70%` Critical) are preserved. The displayed number is a hybrid risk score, not a calibrated fraud probability.
- Session activity is stored in browser session memory only; no card numbers or permanent records are persisted.
