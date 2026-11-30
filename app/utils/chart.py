"""Shared Plotly styling.

Registering a default template means every chart picks up the app's look, even
the ones that never call `style_chart` explicitly.
"""

import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

# Categorical slots, in fixed order, tuned for the white card surface.
# Purple leads (the brand), lavender pairs with it like the reference bars,
# then clearly separated hues for further series.
#
# Assign these in order and never cycle past the last slot. Only the first
# THREE are safe when every colour is compared against every other
# (pie/donut) - past that, use a sorted bar chart instead.
CATEGORICAL = [
    "#7c5cfc",  # purple
    "#b9a8ff",  # lavender
    "#2e2a47",  # ink
    "#f59e0b",  # amber
    "#14b8a6",  # teal
    "#ec4899",  # pink
    "#3b82f6",  # blue
    "#a3a1b5",  # grey
    "#ef4444",  # red
]

# Semantic colours for profit/loss. These sit outside the categorical band on
# purpose: they encode meaning, not identity.
POSITIVE = "#22a55b"
NEGATIVE = "#e5484d"
MIDPOINT = "#c9c6d6"

# Red -> grey -> green reads as a loss/gain axis. It is only legible because
# the charts using it also encode the sign by position (bars diverge from
# zero), so colour is reinforcement rather than the sole channel.
DIVERGING = [NEGATIVE, MIDPOINT, POSITIVE]

TEXT_SECONDARY = "#716d86"
GRID = "#efedf7"
SURFACE = "#ffffff"


def register_chart_theme():
    """Register and activate the app-wide Plotly template."""
    if "tr" not in pio.templates:
        pio.templates["tr"] = go.layout.Template(
            layout=dict(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                colorway=CATEGORICAL,
                font=dict(color=TEXT_SECONDARY, size=12, family="Plus Jakarta Sans, sans-serif"),
                margin=dict(l=10, r=10, t=10, b=10),
                hoverlabel=dict(
                    bgcolor=SURFACE,
                    bordercolor="#e7e3f5",
                    font=dict(color="#17162a"),
                ),
                bargap=0.35,
                legend=dict(
                    title=None,
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="left",
                    x=0,
                ),
                xaxis=dict(showgrid=False, zeroline=False),
                yaxis=dict(
                    gridcolor=GRID,
                    zerolinecolor="#dcd8ec",
                ),
                colorscale=dict(diverging=DIVERGING),
            )
        )
    pio.templates.default = "plotly_white+tr"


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
