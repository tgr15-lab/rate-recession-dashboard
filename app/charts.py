"""Builds Plotly charts for the web pages."""

import plotly.graph_objects as go


def add_line(fig, observations, name):
    """Adds one line to a Plotly figure from a list of observations."""
    fig.add_trace(go.Scatter(
        x=[obs["date"] for obs in observations],
        y=[obs["value"] for obs in observations],
        mode="lines",
        name=name,
    ))


def line_chart(observations, title, y_title, zero_line=False, recessions=None, line_name=None, extra_lines=None):
    """
    Builds a line chart from a list of observations.

    Params:
        observations (list): dicts like {"date": "2026-11-27", "value": 0.25}.
        title (str): the chart title.
        y_title (str): the y-axis label, with units.
        zero_line (bool): if True, draws a dashed line at zero.
        recessions (list): optional periods from recession_periods, drawn as gray bands.
        line_name (str): optional legend name for the main line; defaults to the title.
        extra_lines (list): optional more lines, as dicts like {"name": "...", "observations": [...]}.

    Returns:
        HTML for the chart, ready to place in a template with |safe.
    """
    fig = go.Figure()
    add_line(fig, observations, line_name or title)
    for line in extra_lines or []:
        add_line(fig, line["observations"], line["name"])

    if zero_line:
        fig.add_hline(y=0, line_dash="dash", line_color="gray")

    for period in recessions or []:
        fig.add_vrect(x0=period["start"], x1=period["end"], fillcolor="gray", opacity=0.2, line_width=0)

    fig.update_layout(
        title=title,
        xaxis_title="Date",
        yaxis_title=y_title,
        template="plotly_white",
        height=420,
        margin=dict(l=40, r=20, t=60, b=40),
        showlegend=bool(extra_lines),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    return fig.to_html(full_html=False, include_plotlyjs="cdn")