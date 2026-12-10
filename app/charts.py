"""Builds Plotly charts for the web pages."""

import plotly.graph_objects as go


def line_chart(observations, title, y_title, zero_line=False):
    """
    Builds a line chart from a list of observations.

    Params:
        observations (list): dicts like {"date": "2026-11-27", "value": 0.25}.
        title (str): the chart title.
        y_title (str): the y-axis label, with units.
        zero_line (bool): if True, draws a dashed line at zero.

    Returns:
        HTML for the chart, ready to place in a template with |safe.
    """
    dates = [obs["date"] for obs in observations]
    values = [obs["value"] for obs in observations]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dates, y=values, mode="lines", name=title))

    if zero_line:
        fig.add_hline(y=0, line_dash="dash", line_color="gray")

    fig.update_layout(
        title=title,
        xaxis_title="Date",
        yaxis_title=y_title,
        template="plotly_white",
        height=420,
        margin=dict(l=40, r=20, t=60, b=40),
    )
    return fig.to_html(full_html=False, include_plotlyjs="cdn")