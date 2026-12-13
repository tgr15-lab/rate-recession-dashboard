"""Tests for app/charts.py."""

from app.charts import line_chart

SAMPLE = [
    {"date": "2026-12-10", "value": 0.20},
    {"date": "2026-12-11", "value": 0.14},
]


def test_line_chart_with_two_lines():
    """US-11: the spread chart shows both spreads, each with its own legend name."""
    html = line_chart(
        SAMPLE,
        "Treasury Yield Spreads",
        "Percentage points",
        line_name="10-Year minus 2-Year",
        extra_lines=[{"name": "10-Year minus 3-Month", "observations": SAMPLE}],
    )
    assert "10-Year minus 2-Year" in html
    assert "10-Year minus 3-Month" in html