"""End-to-end Streamlit AppTest, gauge geometry, and analytics tests for FraudLens."""
from __future__ import annotations

import csv
import io
import math
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from fraudlens.charts import (  # noqa: E402
    build_distribution_figure,
    build_timeline_figure,
    compute_distribution,
)
from fraudlens.components import (  # noqa: E402
    classify_risk,
    compute_needle_geometry,
    render_risk_gauge_svg,
)
from fraudlens.session import (  # noqa: E402
    EXAMPLES,
    history_csv_bytes,
    widget_key,
)
from risk_engine import analyze, load_assets  # noqa: E402


class GaugeAndChartsTest(unittest.TestCase):
    def test_risk_thresholds(self):
        self.assertEqual(classify_risk(0.0), "Low")
        self.assertEqual(classify_risk(0.2999), "Low")
        self.assertEqual(classify_risk(0.30), "Medium")
        self.assertEqual(classify_risk(0.4999), "Medium")
        self.assertEqual(classify_risk(0.50), "High")
        self.assertEqual(classify_risk(0.6999), "High")
        self.assertEqual(classify_risk(0.70), "Critical")
        self.assertEqual(classify_risk(1.0), "Critical")

    def test_needle_endpoints_and_boundaries(self):
        cx, cy, r = 220.0, 202.0, 140.0
        a0, x0, y0 = compute_needle_geometry(0.0, cx, cy, r)
        self.assertAlmostEqual(a0, math.pi)
        self.assertAlmostEqual(x0, cx - r)
        self.assertAlmostEqual(y0, cy)

        a30, _, _ = compute_needle_geometry(0.30, cx, cy, r)
        self.assertAlmostEqual(a30, 0.70 * math.pi)

        a50, x50, y50 = compute_needle_geometry(0.50, cx, cy, r)
        self.assertAlmostEqual(a50, 0.50 * math.pi)
        self.assertAlmostEqual(x50, cx)
        self.assertAlmostEqual(y50, cy - r)

        a70, _, _ = compute_needle_geometry(0.70, cx, cy, r)
        self.assertAlmostEqual(a70, 0.30 * math.pi)

        a100, x100, y100 = compute_needle_geometry(1.0, cx, cy, r)
        self.assertAlmostEqual(a100, 0.0)
        self.assertAlmostEqual(x100, cx + r)
        self.assertAlmostEqual(y100, cy)

    def test_gauge_svg_rendering(self):
        empty_svg = render_risk_gauge_svg(None, None)
        self.assertIn("AWAITING INPUT", empty_svg)

        for val, label in [(0.30, "Medium"), (0.50, "High"), (0.70, "Critical")]:
            svg = render_risk_gauge_svg(val, label)
            self.assertIn(f"{val * 100:.1f}%", svg)
            self.assertIn(f"{label.upper()} RISK", svg)
            self.assertIn("<polygon", svg)

    def test_timeline_and_distribution_same_second_records(self):
        records = [
            {
                "seq": 1,
                "Time (UTC)": "2026-12-22 10:00:00",
                "time_short": "10:00:00",
                "Amount (USD)": 75.0,
                "Transaction type": "Purchase",
                "Merchant category": "Grocery",
                "Risk score": 16.5,
                "Risk level": "Low",
                "Model score (%)": 17.0,
                "Rule score (%)": 15.0,
                "Credit utilization (%)": 8.0,
            },
            {
                "seq": 2,
                "Time (UTC)": "2026-12-22 10:00:00",
                "time_short": "10:00:00",
                "Amount (USD)": 2850.0,
                "Transaction type": "Purchase",
                "Merchant category": "Crypto",
                "Risk score": 93.4,
                "Risk level": "Critical",
                "Model score (%)": 92.0,
                "Rule score (%)": 97.0,
                "Credit utilization (%)": 92.0,
            },
        ]
        fig_single = build_timeline_figure(records[:1])
        self.assertEqual(len(fig_single.data), 1)
        self.assertEqual(fig_single.data[0].mode, "markers")

        fig_both = build_timeline_figure(records)
        score_trace = next(t for t in fig_both.data if t.name == "Risk score")
        elevated_trace = next(t for t in fig_both.data if t.name == "High / critical (>=50%)")
        self.assertEqual(list(score_trace.x), [1, 2])
        self.assertEqual(list(elevated_trace.x), [2])

        counts, total = compute_distribution(records)
        self.assertEqual(total, 2)
        self.assertEqual(counts, {"Low": 1, "Medium": 0, "High": 0, "Critical": 1})
        donut = build_distribution_figure(records)
        self.assertEqual(list(donut.data[0].values), [1, 1])

        csv_text = history_csv_bytes(records).decode("utf-8")
        parsed = list(csv.DictReader(io.StringIO(csv_text)))
        self.assertEqual(len(parsed), 2)
        self.assertEqual(parsed[0]["Merchant category"], "Grocery")


class AppTestSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model, cls.metadata = load_assets()

    def _run_at(self) -> AppTest:
        at = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=20)
        at.run()
        return at

    def test_examples_submission_navigation_and_clear(self):
        # Fixed time so time_seconds == 20000 inside risk_engine.analyze
        with patch("risk_engine.time.time", return_value=20000.0):
            at = self._run_at()
            self.assertFalse(at.exception)
            self.assertIsNone(at.session_state["last_result"])
            self.assertEqual(at.session_state["history"], [])

            # Load routine example and submit
            at.button(key="btn_load_routine").click().run()
            submit_btn = next(b for b in at.button if b.label == "Run risk analysis")
            submit_btn.click().run()

            self.assertFalse(at.exception)
            expected_low = analyze(
                EXAMPLES["routine"], self.model, self.metadata, time_seconds=20000
            )
            res_low = at.session_state["last_result"]
            self.assertEqual(res_low["risk"], "Low")
            self.assertAlmostEqual(res_low["score"], expected_low["score"], places=4)
            self.assertEqual(len(at.session_state["history"]), 1)

            # Load unusual example and submit
            at.button(key="btn_load_unusual").click().run()
            submit_btn = next(b for b in at.button if b.label == "Run risk analysis")
            submit_btn.click().run()

            self.assertFalse(at.exception)
            expected_high = analyze(
                EXAMPLES["unusual"], self.model, self.metadata, time_seconds=20000
            )
            res_high = at.session_state["last_result"]
            self.assertEqual(res_high["risk"], "Critical")
            self.assertAlmostEqual(res_high["score"], expected_high["score"], places=4)
            self.assertEqual(len(at.session_state["history"]), 2)
            # Newest-first in history
            self.assertEqual(at.session_state["history"][0]["Risk level"], "Critical")
            self.assertEqual(at.session_state["history"][1]["Risk level"], "Low")

            # Edit draft amount and switch pages; verify draft & result preserved and no extra history rows
            at.number_input(key=widget_key("amount")).set_value(1234.50).run()
            self.assertEqual(at.session_state["draft_inputs"]["amount"], 1234.50)
            self.assertTrue(
                any("Draft inputs changed since last run" in w.value for w in at.markdown)
            )
            at.sidebar.button(key="nav_sidebar_activity").click().run()
            self.assertFalse(at.exception)
            self.assertEqual(len(at.session_state["history"]), 2)

            at.sidebar.button(key="nav_sidebar_intelligence").click().run()
            self.assertFalse(at.exception)
            self.assertEqual(len(at.session_state["history"]), 2)

            at.sidebar.button(key="nav_sidebar_analyze").click().run()
            self.assertFalse(at.exception)
            self.assertEqual(at.session_state["draft_inputs"]["amount"], 1234.50)
            self.assertEqual(at.number_input(key=widget_key("amount")).value, 1234.50)
            self.assertEqual(at.session_state["last_result"]["risk"], "Critical")

            # Clear history on Session activity
            at.sidebar.button(key="nav_sidebar_activity").click().run()
            at.button(key="btn_clear_history").click().run()
            self.assertFalse(at.exception)
            self.assertEqual(at.session_state["history"], [])
            self.assertIsNone(at.session_state["last_result"])

    def test_zero_credit_limit_and_invalid_amount(self):
        with patch("risk_engine.time.time", return_value=20000.0):
            at = self._run_at()
            at.number_input(key=widget_key("creditLimit")).set_value(0.0).run()
            submit_btn = next(b for b in at.button if b.label == "Run risk analysis")
            submit_btn.click().run()
            self.assertFalse(at.exception)
            self.assertEqual(at.session_state["last_result"]["utilization"], 0)
            self.assertEqual(len(at.session_state["history"]), 1)

            # Invalid amount == 0.0 should show error and NOT add history
            at.number_input(key=widget_key("amount")).set_value(0.0).run()
            submit_btn = next(b for b in at.button if b.label == "Run risk analysis")
            submit_btn.click().run()
            self.assertFalse(at.exception)
            self.assertTrue(len(at.error) >= 1)
            self.assertEqual(len(at.session_state["history"]), 1)


if __name__ == "__main__":
    unittest.main()
