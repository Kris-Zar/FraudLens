"""Design tokens and scoped CSS styling for FraudLens."""
import streamlit as st

PALETTE = {
    "bg": "#080F19",
    "surface": "#101B2B",
    "surface_alt": "#0C1524",
    "border": "#25374B",
    "primary": "#50EDB2",
    "text": "#F3F7FC",
    "muted": "#A2B4CA",
    "warning": "#F6D365",
    "high": "#FF886D",
    "critical": "#FA527B",
}

RISK_COLORS = {
    "Low": PALETTE["primary"],
    "Medium": PALETTE["warning"],
    "High": PALETTE["high"],
    "Critical": PALETTE["critical"],
}

RISK_BG = {
    "Low": "rgba(80, 237, 178, 0.14)",
    "Medium": "rgba(246, 211, 101, 0.15)",
    "High": "rgba(255, 136, 109, 0.16)",
    "Critical": "rgba(250, 82, 123, 0.18)",
}

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');

:root {
  --fl-bg: #080F19;
  --fl-surface: #101B2B;
  --fl-surface-alt: #0C1524;
  --fl-border: #25374B;
  --fl-primary: #50EDB2;
  --fl-text: #F3F7FC;
  --fl-muted: #A2B4CA;
  --fl-warning: #F6D365;
  --fl-high: #FF886D;
  --fl-critical: #FA527B;
}

html, body, .stApp {
  background-color: var(--fl-bg);
  color: var(--fl-text);
  font-family: 'DM Sans', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
  overflow-x: hidden;
}

[data-testid="stHeader"] {
  background: transparent;
  pointer-events: none;
}

[data-testid="stHeader"] * {
  pointer-events: auto;
}

[data-testid="stToolbar"] {
  right: 1rem;
  top: 0.45rem;
}

[data-testid="stSidebarCollapsedControl"] button,
[data-testid="stSidebarCollapseButton"] button {
  color: var(--fl-text) !important;
  border-radius: 10px !important;
}

[data-testid="stSidebarCollapsedControl"] button:focus-visible,
[data-testid="stSidebarCollapseButton"] button:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible,
[role="combobox"]:focus-visible {
  outline: 2px solid var(--fl-primary) !important;
  outline-offset: 2px !important;
}

.block-container,
[data-testid="stMainBlockContainer"] {
  max-width: 1440px;
  padding: 1.35rem 2.25rem 2.25rem;
}

h1, h2, h3, .fl-heading {
  font-family: 'Manrope', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif !important;
  letter-spacing: -0.025em;
  color: var(--fl-text);
}

/* Sidebar shell */
[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #0B1422 0%, #080F19 100%);
  border-right: 1px solid var(--fl-border);
  min-width: 248px;
  max-width: 264px;
}

[data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
  padding: 1.25rem 1rem 0.5rem;
  display: flex;
  flex-direction: column;
  min-height: calc(100vh - 3.5rem);
}

.fl-brand-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 14px;
  padding: 2px 4px;
}

.fl-brand-name {
  font-family: 'Manrope', 'Segoe UI', sans-serif;
  font-size: 1.38rem;
  font-weight: 800;
  color: var(--fl-text);
  letter-spacing: -0.03em;
  line-height: 1;
}

.fl-status-pill {
  display: flex;
  align-items: center;
  gap: 9px;
  padding: 9px 13px;
  border-radius: 11px;
  background: rgba(16, 27, 43, 0.92);
  border: 1px solid var(--fl-border);
  font-size: 13px;
  font-weight: 500;
  color: #D7E3F1;
  margin-bottom: 18px;
}

.fl-status-pill--online {
  border-color: rgba(80, 237, 178, 0.28);
  background: linear-gradient(90deg, rgba(80, 237, 178, 0.09) 0%, rgba(16, 27, 43, 0.92) 100%);
}

.fl-status-dot {
  width: 8px;
  height: 8px;
  border-radius: 999px;
  flex-shrink: 0;
}

.fl-status-dot--online {
  background: var(--fl-primary);
  box-shadow: 0 0 8px rgba(80, 237, 178, 0.75);
}

.fl-status-dot--offline {
  background: var(--fl-critical);
  box-shadow: 0 0 8px rgba(250, 82, 123, 0.65);
}

/* Sidebar navigation buttons */
[data-testid="stSidebar"] .stButton {
  margin-bottom: 4px;
}

[data-testid="stSidebar"] .stButton button {
  width: 100%;
  justify-content: flex-start !important;
  text-align: left !important;
  border-radius: 11px !important;
  padding: 0.66rem 0.9rem !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  min-height: 44px !important;
  transition: background-color 160ms ease, color 160ms ease, border-color 160ms ease, transform 140ms ease;
}

[data-testid="stSidebar"] .stButton button[kind="primary"] {
  background: linear-gradient(90deg, #50EDB2 0%, #3AD89D 100%) !important;
  color: #080F19 !important;
  border: 1px solid #50EDB2 !important;
  box-shadow: 0 6px 18px rgba(80, 237, 178, 0.18);
}

[data-testid="stSidebar"] .stButton button[kind="secondary"] {
  background: transparent !important;
  color: var(--fl-muted) !important;
  border: 1px solid transparent !important;
}

[data-testid="stSidebar"] .stButton button[kind="secondary"]:hover {
  background: rgba(80, 237, 178, 0.08) !important;
  color: var(--fl-text) !important;
  border-color: rgba(37, 55, 75, 0.9) !important;
}

.fl-sidebar-footer {
  margin-top: auto;
  padding-top: 22px;
}

.fl-sidebar-note {
  font-size: 12px;
  line-height: 1.5;
  color: var(--fl-muted);
  padding: 0 4px 10px;
}

.fl-sidebar-wave {
  margin: 0 -1rem -0.5rem -1rem;
  height: 148px;
  overflow: hidden;
  border-radius: 0;
  opacity: 0.96;
}

.fl-sidebar-wave svg {
  width: 100%;
  height: 100%;
  display: block;
}

/* Mobile-only quick navigation strip (hidden on desktop) */
.st-key-mobile_nav {
  display: none !important;
  margin-bottom: 12px;
}

/* Page headers */
.fl-page-header {
  margin-bottom: 16px;
}

.fl-page-title {
  font-family: 'Manrope', 'Segoe UI', sans-serif;
  font-size: clamp(1.5rem, 2.0vw, 2.05rem);
  font-weight: 800;
  line-height: 1.18;
  letter-spacing: -0.03em;
  color: var(--fl-text);
  margin: 0 0 6px 0;
  overflow-wrap: break-word;
  word-break: normal;
}

.fl-page-subtitle {
  font-size: 14px;
  line-height: 1.48;
  color: var(--fl-muted);
  margin: 0;
}

/* Native bordered containers styled as FraudLens surface cards */
[data-testid="stVerticalBlockBorderWrapper"] {
  background: var(--fl-surface);
  border: 1px solid var(--fl-border) !important;
  border-radius: 16px !important;
  padding: 20px 22px !important;
  box-shadow: 0 12px 32px rgba(3, 8, 16, 0.35);
}

.fl-section-label {
  font-size: 11.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--fl-muted);
  margin: 14px 0 6px 0;
  padding-bottom: 4px;
  border-bottom: 1px solid rgba(37, 55, 75, 0.7);
}

.fl-card-wrap {
  width: 100%;
  max-width: 390px;
  margin: 0 auto 12px auto;
  border-radius: 18px;
  box-shadow: 0 18px 36px rgba(2, 7, 15, 0.58);
  transition: transform 220ms ease, box-shadow 220ms ease;
}

.fl-card-wrap:hover {
  transform: translateY(-2px);
  box-shadow: 0 22px 42px rgba(2, 7, 15, 0.68), 0 0 24px rgba(80, 237, 178, 0.09);
}

.fl-card-wrap svg {
  width: 100%;
  height: auto;
  display: block;
}

/* Inputs & buttons */
.stNumberInput input,
.stTextInput input,
div[data-baseweb="select"] > div {
  background-color: var(--fl-surface-alt) !important;
  border-color: var(--fl-border) !important;
  color: var(--fl-text) !important;
  border-radius: 10px !important;
}

.stNumberInput input {
  font-variant-numeric: tabular-nums;
}

.stButton button,
.stDownloadButton button {
  border-radius: 10px !important;
  font-weight: 700 !important;
  min-height: 42px;
  transition: background-color 160ms ease, border-color 160ms ease, transform 120ms ease, box-shadow 160ms ease;
}

.stButton button[kind="primary"],
.stDownloadButton button[kind="primary"] {
  background: linear-gradient(90deg, #50EDB2 0%, #3BE2A4 100%) !important;
  color: #080F19 !important;
  border: 1px solid #50EDB2 !important;
}

.stButton button[kind="primary"]:hover,
.stDownloadButton button[kind="primary"]:hover {
  box-shadow: 0 8px 22px rgba(80, 237, 178, 0.25);
}

.stButton button[kind="primary"]:disabled,
.stDownloadButton button[kind="primary"]:disabled,
.stButton button[data-testid="stBaseButton-primary"]:disabled,
.stDownloadButton button[data-testid="stBaseButton-primary"]:disabled {
  background: var(--fl-surface-alt) !important;
  color: #637890 !important;
  border-color: var(--fl-border) !important;
  box-shadow: none !important;
  opacity: 0.65 !important;
  cursor: not-allowed !important;
}

.stButton button[kind="secondary"],
.stDownloadButton button[kind="secondary"] {
  background: var(--fl-surface-alt) !important;
  color: var(--fl-text) !important;
  border: 1px solid var(--fl-border) !important;
}

.stButton button[kind="secondary"]:hover,
.stDownloadButton button[kind="secondary"]:hover {
  border-color: rgba(80, 237, 178, 0.5) !important;
  background: #132236 !important;
}

/* Gauge & Risk Assessment */
.fl-gauge-shell {
  width: 100%;
  max-width: 440px;
  margin: 4px auto 8px auto;
}

.fl-gauge-shell svg {
  width: 100%;
  height: auto;
  display: block;
}

@keyframes fl-needle-sweep {
  from {
    transform: rotate(-36deg);
  }
  to {
    transform: rotate(0deg);
  }
}

.fl-needle-anim {
  transform-origin: 220px 202px;
  animation: fl-needle-sweep 520ms cubic-bezier(0.22, 1, 0.36, 1);
}

.fl-stale-banner {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 9px 12px;
  margin-bottom: 12px;
  border-radius: 10px;
  background: rgba(246, 211, 101, 0.10);
  border: 1px solid rgba(246, 211, 101, 0.35);
  color: #F6D365;
  font-size: 12.5px;
  font-weight: 500;
}

.fl-context-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  font-size: 12.5px;
  color: var(--fl-muted);
  margin-bottom: 6px;
}

.fl-submetrics-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  background: var(--fl-surface-alt);
  border: 1px solid var(--fl-border);
  border-radius: 14px;
  padding: 14px 16px;
  margin: 8px 0 10px 0;
}

.fl-submetric {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}

.fl-submetric + .fl-submetric {
  border-left: 1px solid var(--fl-border);
  padding-left: 12px;
}

.fl-submetric-label {
  font-size: 12px;
  color: var(--fl-muted);
  line-height: 1.25;
}

.fl-submetric-value {
  font-family: 'Manrope', 'Segoe UI', sans-serif;
  font-size: 1.32rem;
  font-weight: 800;
  color: var(--fl-text);
  font-variant-numeric: tabular-nums;
  line-height: 1.2;
}

.fl-formula-note {
  font-size: 12px;
  color: var(--fl-muted);
  margin-bottom: 16px;
}

.fl-signals-title {
  font-family: 'Manrope', 'Segoe UI', sans-serif;
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--fl-text);
  margin: 6px 0 10px 0;
}

@keyframes fl-fade-up {
  from {
    opacity: 0;
    transform: translateY(6px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.fl-signal-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px 12px;
  padding: 11px 14px;
  border-radius: 12px;
  background: var(--fl-surface-alt);
  border: 1px solid var(--fl-border);
  margin-bottom: 9px;
  transition: border-color 160ms ease, background-color 160ms ease;
  animation: fl-fade-up 260ms ease both;
}

.fl-signal-card:hover {
  border-color: rgba(80, 237, 178, 0.35);
  background: #0F1A2C;
}

.fl-signal-left {
  display: flex;
  align-items: center;
  gap: 11px;
  min-width: 0;
  flex: 1 1 200px;
}

.fl-signal-name {
  font-size: 13.5px;
  font-weight: 600;
  color: var(--fl-text);
  line-height: 1.3;
}

.fl-signal-desc {
  font-size: 12px;
  color: var(--fl-muted);
  line-height: 1.35;
}

.fl-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 11.5px;
  font-weight: 700;
  letter-spacing: 0.03em;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}

/* KPI summary cards */
.fl-kpi-card {
  display: flex;
  align-items: center;
  gap: 16px;
  background: var(--fl-surface);
  border: 1px solid var(--fl-border);
  border-radius: 16px;
  padding: 18px 20px;
  box-shadow: 0 10px 26px rgba(3, 8, 16, 0.28);
  transition: border-color 180ms ease, transform 180ms ease;
}

.fl-kpi-card:hover {
  border-color: rgba(80, 237, 178, 0.35);
  transform: translateY(-1px);
}

.fl-metric-mini {
  border-top: 2px solid rgba(80, 237, 178, 0.42);
}

.fl-kpi-card > div:last-child {
  min-width: 0;
  overflow-wrap: anywhere;
}

.fl-kpi-icon {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.fl-kpi-value {
  font-family: 'Manrope', 'Segoe UI', sans-serif;
  font-size: 1.75rem;
  font-weight: 800;
  color: var(--fl-text);
  font-variant-numeric: tabular-nums;
  line-height: 1.1;
}

.fl-kpi-label {
  font-size: 13px;
  color: var(--fl-muted);
  margin-top: 3px;
}

.fl-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.fl-panel-title {
  font-family: 'Manrope', 'Segoe UI', sans-serif;
  font-size: 1.18rem;
  font-weight: 700;
  color: var(--fl-text);
  margin: 0 0 2px 0;
}

.fl-panel-subtitle {
  font-size: 13px;
  color: var(--fl-muted);
  margin: 0 0 12px 0;
}

/* Donut legend */
.fl-donut-legend {
  display: flex;
  flex-direction: column;
  gap: 11px;
  justify-content: center;
  padding: 8px 4px;
}

.fl-legend-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  font-size: 13.5px;
}

.fl-legend-left {
  display: flex;
  align-items: center;
  gap: 9px;
  color: var(--fl-text);
  font-weight: 500;
}

.fl-legend-swatch {
  width: 11px;
  height: 11px;
  border-radius: 3px;
  flex-shrink: 0;
}

.fl-legend-val {
  color: var(--fl-muted);
  font-variant-numeric: tabular-nums;
  font-weight: 600;
}

/* Transaction history table */
.fl-table-wrap {
  width: 100%;
  overflow-x: auto;
  border-radius: 12px;
  border: 1px solid rgba(37, 55, 75, 0.75);
  background: var(--fl-surface-alt);
}

.fl-table {
  width: 100%;
  border-collapse: collapse;
  min-width: 640px;
  font-size: 13.5px;
}

.fl-table th {
  text-align: left;
  padding: 12px 14px;
  font-size: 11.5px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--fl-muted);
  border-bottom: 1px solid var(--fl-border);
  white-space: nowrap;
}

.fl-table td {
  padding: 12px 14px;
  color: var(--fl-text);
  border-bottom: 1px solid rgba(37, 55, 75, 0.55);
  font-variant-numeric: tabular-nums;
  vertical-align: middle;
}

.fl-table tr:last-child td {
  border-bottom: none;
}

.fl-table tr:hover td {
  background: rgba(80, 237, 178, 0.035);
}

.fl-score-cell {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 150px;
}

.fl-score-num {
  width: 44px;
  font-weight: 700;
  font-variant-numeric: tabular-nums;
}

.fl-bar-track {
  flex: 1;
  height: 7px;
  border-radius: 999px;
  background: rgba(37, 55, 75, 0.8);
  overflow: hidden;
}

.fl-bar-fill {
  height: 100%;
  border-radius: 999px;
}

/* Model intelligence pipeline */
.fl-pipeline {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 14px;
  align-items: stretch;
  margin-top: 10px;
}

.fl-stage {
  background: var(--fl-surface-alt);
  border: 1px solid var(--fl-border);
  border-radius: 14px;
  padding: 14px 14px 16px;
  overflow-wrap: break-word;
  word-break: normal;
  transition: border-color 180ms ease, transform 180ms ease;
}

.fl-stage:hover {
  border-color: rgba(80, 237, 178, 0.38);
  transform: translateY(-1px);
}

.fl-stage-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}

.fl-stage-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 24px;
  height: 24px;
  border-radius: 999px;
  background: rgba(80, 237, 178, 0.14);
  color: var(--fl-primary);
  font-family: 'Manrope', sans-serif;
  font-size: 12px;
  font-weight: 800;
}

.fl-stage-arrow {
  color: var(--fl-primary);
  font-size: 15px;
  font-weight: 700;
  opacity: 0.78;
}

.fl-stage-title {
  font-family: 'Manrope', 'Segoe UI', sans-serif;
  font-size: 14px;
  font-weight: 700;
  color: var(--fl-text);
  margin-bottom: 5px;
  line-height: 1.25;
}

.fl-stage-desc {
  font-size: 12.5px;
  line-height: 1.45;
  color: var(--fl-muted);
}

.fl-empty-box {
  background: var(--fl-surface-alt);
  border: 1px dashed #324962;
  border-radius: 14px;
  padding: 28px 20px;
  text-align: center;
  color: var(--fl-muted);
  font-size: 13.5px;
  margin: 10px 0;
}

/* Tablet & narrow desktop breakpoint: stack top-level multi-column layouts cleanly */
@media (max-width: 1100px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding: 1.75rem 1.25rem 2.25rem;
  }
  .st-key-analyze_layout [data-testid="stHorizontalBlock"]:not([data-testid="stVerticalBlockBorderWrapper"] [data-testid="stHorizontalBlock"]),
  .st-key-activity_charts [data-testid="stHorizontalBlock"]:not([data-testid="stVerticalBlockBorderWrapper"] [data-testid="stHorizontalBlock"]),
  .st-key-intelligence_cols [data-testid="stHorizontalBlock"]:not([data-testid="stVerticalBlockBorderWrapper"] [data-testid="stHorizontalBlock"]) {
    flex-direction: column !important;
  }
  .st-key-analyze_layout [data-testid="stHorizontalBlock"]:not([data-testid="stVerticalBlockBorderWrapper"] [data-testid="stHorizontalBlock"]) > [data-testid="stColumn"],
  .st-key-activity_charts [data-testid="stHorizontalBlock"]:not([data-testid="stVerticalBlockBorderWrapper"] [data-testid="stHorizontalBlock"]) > [data-testid="stColumn"],
  .st-key-intelligence_cols [data-testid="stHorizontalBlock"]:not([data-testid="stVerticalBlockBorderWrapper"] [data-testid="stHorizontalBlock"]) > [data-testid="stColumn"] {
    width: 100% !important;
    flex: 1 1 100% !important;
    min-width: 0 !important;
  }
  .fl-pipeline {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 900px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding: 3.75rem 1rem 2rem !important;
  }
  .st-key-mobile_nav {
    display: block !important;
    margin-top: 0.25rem;
  }
  .st-key-mobile_nav [data-testid="stHorizontalBlock"] {
    flex-direction: row !important;
    gap: 6px !important;
  }
  .st-key-mobile_nav [data-testid="stColumn"] {
    flex: 1 1 0 !important;
    min-width: 0 !important;
    width: auto !important;
  }
  .st-key-mobile_nav button {
    padding: 0.45rem 0.4rem !important;
    font-size: 12.5px !important;
    min-height: 38px !important;
  }
  .st-key-activity_kpis [data-testid="stHorizontalBlock"] {
    flex-direction: column !important;
  }
  .st-key-activity_kpis [data-testid="stColumn"] {
    width: 100% !important;
    flex: 1 1 100% !important;
  }
}

@media (max-width: 768px) {
  .block-container,
  [data-testid="stMainBlockContainer"] {
    padding: 3.75rem 0.9rem 2rem !important;
  }
  .fl-kpi-card {
    padding: 14px 14px;
    gap: 12px;
  }
  .fl-kpi-value {
    font-size: clamp(1.1rem, 4.4vw, 1.45rem);
  }
  .fl-submetrics-grid {
    grid-template-columns: 1fr;
    gap: 10px;
  }
  .fl-submetric + .fl-submetric {
    border-left: none;
    border-top: 1px solid var(--fl-border);
    padding-left: 0;
    padding-top: 10px;
  }
  .fl-pipeline {
    grid-template-columns: 1fr;
  }
  [data-testid="stVerticalBlockBorderWrapper"] {
    padding: 16px 14px !important;
  }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
</style>
"""


def inject_theme() -> None:
    """Inject FraudLens design-system styles into the Streamlit app."""
    st.markdown(CSS, unsafe_allow_html=True)
