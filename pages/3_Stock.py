
import streamlit as st
import plotly.graph_objects as go
import pandas as pd

from app_utils import (
    load_css,
    page_header,
    t,
    load_gru,
    get_stock_data,
    predict_gru
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

load_css()

page_header(
    t("stock"),
    "McDonald’s Corporation · NYSE: MCD · 20-session horizon",
    icon=":material/candlestick_chart:"
)

# --------------------------------------------------
# LOAD TRAINED GRU MODEL
# --------------------------------------------------

artifacts, found, error = load_gru()

if artifacts is None:
    st.error(
        "GRU artifacts could not be loaded. "
        "The application cannot generate real forecasts without them."
    )

    st.markdown("**Missing files / loading details**")

    for item in found:
        st.code(item)

    if error:
        st.exception(Exception(error))

    st.info(
        "The application searches the main project folder "
        "`outputs/models/` and the app-local `outputs/models/`. "
        "Keep your existing model files in place."
    )

    st.stop()

# --------------------------------------------------
# LOAD HISTORICAL STOCK DATA
# --------------------------------------------------

data = get_stock_data()

if data is None or data.empty:
    st.error(t("no_data"))
    st.stop()

# --------------------------------------------------
# GENERATE GRU FORECAST
# --------------------------------------------------

try:
    forecast, start, origin = predict_gru(data, artifacts)

except Exception as exc:
    st.error("An error occurred while generating the GRU forecast.")
    st.exception(exc)
    st.stop()

# --------------------------------------------------
# FORECAST SUMMARY METRICS
# --------------------------------------------------

end = float(forecast["Predicted Closing Price (USD)"].iloc[-1])

change = (end / start - 1) * 100

st.markdown(
    f"""
    <div class="glass" style="padding: 1rem; margin-bottom: 1rem;">
        <div class="eyebrow">
            {t("real")} · OPTIMIZED RETURN-BASED GRU
        </div>
        <p class="muted">
            Forecast origin: {origin:%d %b %Y}
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

m1, m2, m3 = st.columns(3)

m1.metric(
    t("latest"),
    f"${start:,.2f}"
)

m2.metric(
    t("end"),
    f"${end:,.2f}"
)

m3.metric(
    t("change"),
    f"{change:+.2f}%"
)

# --------------------------------------------------
# PREPARE HISTORICAL AND FORECAST DATA
# --------------------------------------------------

hist = data.tail(90)[["Date", "Close"]].copy()

# Convert historical dates into readable categorical labels
hist_labels = (
    pd.to_datetime(hist["Date"])
    .dt.strftime("%d %b %y")
    .tolist()
)

# Create labels for the next 20 trading sessions
forecast_labels = [
    f"S+{i:02d}"
    for i in range(1, len(forecast) + 1)
]

# Combine historical and future labels
all_labels = hist_labels + forecast_labels

hist_values = hist["Close"].astype(float).tolist()

# Start forecast from the last observed closing price
forecast_values = (
    [None] * (len(hist_values) - 1)
    + [start]
    + forecast["Predicted Closing Price (USD)"].astype(float).tolist()
)

# --------------------------------------------------
# BUILD STOCK FORECAST CHART
# --------------------------------------------------

fig = go.Figure()

# Historical stock prices
fig.add_trace(
    go.Scatter(
        x=all_labels[:len(hist_values)],
        y=hist_values,
        name=t("historical"),
        mode="lines",
        line=dict(
            color="#77BCE0",
            width=2.5
        ),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Historical close: $%{y:,.2f}"
            "<extra></extra>"
        )
    )
)

# GRU predicted stock prices
fig.add_trace(
    go.Scatter(
        x=all_labels[len(hist_values) - 1:],
        y=forecast_values[len(hist_values) - 1:],
        name=t("forecast_line"),
        mode="lines+markers",
        line=dict(
            color="#50D5BF",
            width=3,
            dash="dash"
        ),
        marker=dict(
            size=6,
            color="#50D5BF",
            line=dict(
                width=1,
                color="#D9FFF7"
            )
        ),
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Forecast: $%{y:,.2f}"
            "<extra></extra>"
        )
    )
)

# --------------------------------------------------
# FORECAST START MARKER
# FIX: Use add_shape instead of add_vline.
# add_vline can fail with categorical/string X values.
# --------------------------------------------------

fig.add_shape(
    type="line",
    x0=hist_labels[-1],
    x1=hist_labels[-1],
    y0=0,
    y1=1,
    xref="x",
    yref="paper",
    line=dict(
        color="rgba(210,225,238,0.55)",
        width=1.5,
        dash="dot"
    )
)

fig.add_annotation(
    x=hist_labels[-1],
    y=1,
    xref="x",
    yref="paper",
    text="Forecast starts",
    showarrow=False,
    xanchor="left",
    yanchor="bottom",
    font=dict(
        size=11,
        color="#C7D7E5"
    )
)

# Last observed closing price reference line
fig.add_hline(
    y=start,
    line_dash="dot",
    line_color="rgba(210,225,238,0.35)",
    annotation_text=f"Last close ${start:,.2f}",
    annotation_position="bottom right",
    annotation_font_color="#C7D7E5"
)

# --------------------------------------------------
# CHART LAYOUT AND STYLING
# --------------------------------------------------

fig.update_layout(
    template="plotly_dark",
    height=430,

    margin=dict(
        l=12,
        r=18,
        t=45,
        b=12
    ),

    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",

    xaxis=dict(
        title="Trading sessions",
        type="category",
        showgrid=False,
        tickangle=0,
        tickmode="array",
        tickvals=all_labels[
            ::max(1, len(all_labels) // 8)
        ],
        tickfont=dict(size=10),
        rangeslider=dict(visible=False)
    ),

    yaxis=dict(
        title="Share price (USD)",
        tickprefix="$",
        tickformat=".2f",
        showgrid=True,
        gridcolor="rgba(174,199,218,0.12)",
        zeroline=False
    ),

    legend=dict(
        orientation="h",
        y=1.12,
        x=0,
        font=dict(size=11)
    ),

    font=dict(
        color="#DCE8F2",
        family="Inter, sans-serif"
    ),

    hovermode="x unified"
)

# Display chart
st.plotly_chart(
    fig,
    use_container_width=True,
    config={
        "displayModeBar": False
    }
)

# --------------------------------------------------
# FORECAST RESULTS TABLE
# --------------------------------------------------

st.subheader(t("forecast_table"))

st.dataframe(
    forecast.style.format({
        "Predicted Return (%)": "{:+.3f}%",
        "Predicted Closing Price (USD)": "${:,.2f}"
    }),
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# DOWNLOAD FORECAST
# --------------------------------------------------

st.download_button(
    t("download"),
    forecast.to_csv(index=False).encode("utf-8"),
    "mcd_20_session_forecast.csv",
    "text/csv"
)

# --------------------------------------------------
# RESPONSIBLE USE NOTICE
# --------------------------------------------------

st.caption(t("stock_warning"))
