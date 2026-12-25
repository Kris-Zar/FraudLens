---
title: FraudLens
sdk: docker
app_port: 7860
---

<div align="center">

# FraudLens

**Explore credit card risk, one transaction at a time.**

[![Launch FraudLens](https://img.shields.io/badge/Launch_FraudLens-36DFAD?style=for-the-badge&logo=streamlit&logoColor=08121D)](https://fraudlens-hcqnsredvnqtndhiyrtgl6.streamlit.app/)
[![Python 3.12](https://img.shields.io/badge/Python-3.12-122236?style=for-the-badge&logo=python)](#run-locally)
[![Random Forest](https://img.shields.io/badge/scikit--learn-Random_Forest-122236?style=for-the-badge&logo=scikitlearn)](risk_engine.py)

[Try the examples](#compare-two-payments) · [Scoring logic](#inside-the-gauge) · [Model results](#original-classifier-results) · [Local setup](#run-locally)

</div>

A $2,850 crypto purchase comes through with a country mismatch and 92% credit utilization. **Which signals raised the score, and by how much?** FraudLens puts the payment, the model output and the triggered rules side by side.

[![FraudLens showing a $2,850 purchase with a critical score of 93.5% and nine triggered rules](docs/fraudlens-risk.jpg)](https://fraudlens-hcqnsredvnqtndhiyrtgl6.streamlit.app/)

## Compare two payments

In the [live app](https://fraudlens-hcqnsredvnqtndhiyrtgl6.streamlit.app/), choose **Load routine example** and click **Run risk analysis**. Repeat with **Load unusual example**. Here’s what the two presets returned in the session shown below.

| Preset | Rules triggered | Random Forest output | Rule score | Hybrid score |
|:--|--:|--:|--:|--:|
| Routine | 0 | 0.0% | 15.0% | 🟢 **4.5% · Low** |
| Unusual | 9 | 92.0% | 97.0% | 🔴 **93.5% · Critical** |

Open **Session activity** to compare the assessments or export them as CSV. For a closer look, rerun the unusual example with **Country match** set to **Yes**. Check whether the signal disappears and whether the gauge moves. The rule score can stay at its cap even after one signal drops out.

![Session activity showing one low and one critical transaction, with a 49% average risk score](docs/fraudlens-session.jpg)

## Inside the gauge

The [scoring engine](risk_engine.py) checks nine rules covering the amount, merchant category, location, billing details and credit utilization. The rule score starts at 15%, which explains why the routine example scores above zero.

The original classifier expects 28 anonymized PCA features that a visitor can’t enter directly. FraudLens estimates them by interpolating between stored legitimate and fraud class averages using the rule score. **The rules therefore influence the result twice**, through the model inputs and through the final blend.

**Unusual example** → (0.70 × 92.0%) + (0.30 × 97.0%) = **93.5%**

The app limits the final score to 3–97% and assigns a risk band.

| 🟢 Low | 🟡 Medium | 🟠 High | 🔴 Critical |
|:---:|:---:|:---:|:---:|
| Below 30% | 30% to <50% | 50% to <70% | 70% and above |

> [!IMPORTANT]
> The gauge is a demo risk score. A reading of 93.5% does **not** mean a 93.5% chance of fraud. The signal list explains the hand-written rules. It cannot tell you how much each feature contributed to the forest’s prediction.

## Original classifier results

Only 492 of the 284,807 transactions in the original dataset were fraudulent. Calling every payment legitimate would give **99.83% accuracy** and miss all 492 cases.

| Precision | Recall | F1 | AUC | Accuracy |
|---:|---:|---:|---:|---:|
| 97.37% | 75.51% | 0.851 | 0.948 | 99.95% |

The [recorded metrics](model_metadata.json) show that roughly 97 of every 100 alerts were correct, while the classifier missed about one in four fraud cases. These figures describe the original Random Forest only. The hybrid app needs separate evaluation on labeled transactions.

## Run locally

Use **Python 3.12**. The app runs on CPU with the bundled model.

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

Use only a trusted `model.pkl`. Loading a pickle can execute code.

<details>
<summary><b>Repository guide and deployment</b></summary>

- `streamlit_app.py` — Thin application entrypoint with cached model loading (`@st.cache_resource`)
- `risk_engine.py` — Preserved hybrid scoring pipeline and schema validation
- `fraudlens/` — Modular UI package (`assets.py`, `session.py`, `components.py`, `charts.py`, and `pages/`)
- `fraudlens/theme.py` — In-app CSS injected by the entrypoint (no `.streamlit/config.toml` is required in this checkout)
- `tests/` — Unit, gauge geometry, Plotly chart, and Streamlit `AppTest` checks

### Streamlit Community Cloud

1. Push this repository to GitHub (including the 1.3 MB `model.pkl`, `model_metadata.json`, `requirements.txt`, `fraudlens/`, and `streamlit_app.py`).
2. Visit https://share.streamlit.io/ and sign in with GitHub.
3. Click **New app**, select your repository, branch `main`, main file path `streamlit_app.py`, and Python `3.12`.
4. Click **Deploy**. No secrets, GPU, or external database are needed.

### Hugging Face Spaces

The included `Dockerfile` can also serve the Streamlit app on port `7860` in a Docker Space.

</details>

---

**Portfolio prototype by [Kris-Zar](https://github.com/Kris-Zar)** · Use synthetic examples only. Streamlit holds assessments in server-side session memory. Clearing history leaves downloaded CSV files intact. This demo is unsuitable for real payment decisions.
