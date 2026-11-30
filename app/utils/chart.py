"""Shared Plotly styling.

Registering a default template means every chart picks up the app's look, even
the ones that never call `style_chart` explicitly.
"""

import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

# The six chart colours. Every single-colour chart on a page uses a different
# one of these, so no two charts on the same page look alike.
GREEN = "#1fc98e"
YELLOW = "#f8d349"
BLUE = "#4f9cf7"
PEACH = "#f6c19a"
VIOLET = "#a78bfa"
CORAL = "#f28db2"

# Order for multi-series charts and donuts, starting like the reference donut
# (blue, peach, green, yellow). The two greys only appear past six slices.
CATEGORICAL = [BLUE, PEACH, GREEN, YELLOW, VIOLET, CORAL, "#8a8a8a", "#cfcfcf"]

# Semantic colours for profit/loss: they encode meaning, not identity.
POSITIVE = GREEN
NEGATIVE = "#f26d6d"
MIDPOINT = "#6e6e6e"

# Red -> grey -> green reads as a loss/gain axis. It is only legible because
# the charts using it also encode the sign by position (bars diverge from
# zero), so colour is reinforcement rather than the sole channel.
DIVERGING = [NEGATIVE, MIDPOINT, POSITIVE]

CARD = "#1e1e1e"  # card surface, also used to separate donut slices
TEXT_PRIMARY = "#ffffff"
TEXT_SECONDARY = "#9a9a9a"
GRID = "rgba(255,255,255,0.08)"


def fade(color, alpha):
    """A hex colour as rgba with the given opacity."""
    color = color.lstrip("#")
    red, green, blue = (int(color[i : i + 2], 16) for i in (0, 2, 4))
    return f"rgba({red},{green},{blue},{alpha})"


def smooth_area(fig, color):
    """Draw line traces as smoothed curves with a fading fill, like the reference."""
    fig.update_traces(
        line=dict(color=color, width=2.4, shape="spline", smoothing=0.8),
        fill="tozeroy",
        fillgradient=dict(
            type="vertical",
            colorscale=[[0, fade(color, 0)], [1, fade(color, 0.3)]],
        ),
    )
    return fig


def register_chart_theme():
    """Register and activate the app-wide Plotly template."""
    if "tr" not in pio.templates:
        pio.templates["tr"] = go.layout.Template(
            layout=dict(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                colorway=CATEGORICAL,
                font=dict(color=TEXT_SECONDARY, size=12, family="Inter, sans-serif"),
                margin=dict(l=10, r=10, t=10, b=10),
                hoverlabel=dict(
                    bgcolor=CARD,
                    bordercolor="#3c3c3c",
                    font=dict(color=TEXT_PRIMARY),
                ),
                legend=dict(
                    title=None,
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="left",
                    x=0,
                ),
                xaxis=dict(showgrid=False, zeroline=False, linecolor=GRID),
                yaxis=dict(
                    gridcolor=GRID,
                    griddash="dot",
                    zerolinecolor="rgba(255,255,255,0.14)",
                ),
                colorscale=dict(diverging=DIVERGING),
            )
        )
    pio.templates.default = "plotly_dark+tr"


def style_chart(fig, height=350):
    """Apply the per-figure settings the template cannot carry."""
    # Streamlit injects its own plot background, so clear it on each figure.
    fig.update_layout(height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    return fig


def show_chart(fig, height=350, key=None):
    """Render a chart with consistent sizing and no Plotly toolbar.

    Pass `key` when a page can render two charts from identical data;
    Streamlit rejects such charts as duplicates otherwise.
    """
    st.plotly_chart(
        style_chart(fig, height),
        width="stretch",
        # theme=None lets the app-wide Plotly template apply instead of Streamlit's.
        theme=None,
        config={"displayModeBar": False},
        key=key,
    )
