import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from app_utils import apply_theme, language_selector, tr, prepare_mcd_data, real_mcd_forecast, demo_mcd_forecast

apply_theme()
lang = language_selector()
st.title("⌁  " + tr("stock", lang))
st.caption("McDonald’s Corporation · NYSE: MCD · 20 future trading sessions")

data = prepare_mcd_data()
forecast = None
mode = "DEMO"
if data is not None:
    forecast, status = real_mcd_forecast(data)
    if forecast is not None:
        mode = "REAL MODEL"
if forecast is None:
    forecast = demo_mcd_forecast()
    st.info(tr("demo_notice", lang) + " Add the trained GRU, scaler and configuration to activate real forecasts.")

table = forecast["table"]
start_price = forecast["start_price"]
end_price = float(table["Predicted Closing Price (USD)"].iloc[-1])
change = (end_price / start_price - 1) * 100

st.markdown(f'<div class="glass-card"><div class="eyebrow">{mode}</div><h3>20-session forecast overview</h3><p class="muted">Forecast origin: {pd.Timestamp(forecast["latest_date"]).strftime("%d %b %Y")} · Price basis: adjusted closing price</p></div>', unsafe_allow_html=True)
m1, m2, m3 = st.columns(3)
m1.metric(tr("latest", lang), f"${start_price:,.2f}")
m2.metric(tr("forecast_end", lang), f"${end_price:,.2f}")
m3.metric(tr("change", lang), f"{change:+.2f}%")

if mode == "REAL MODEL" and data is not None:
    hist = data.tail(120)[["Date", "Close"]].copy()
else:
    hist = forecast["history"].tail(80).copy()
hist = hist.rename(columns={"Close": "Price"})
future = table.rename(columns={"Session": "Session", "Predicted Closing Price (USD)": "Price"})
fig = go.Figure()
fig.add_trace(go.Scatter(x=hist["Date"], y=hist["Price"], name="Historical close", mode="lines", line=dict(color="#65B6D7", width=2.2)))
future_x = list(range(1, len(future)+1))
fig.add_trace(go.Scatter(x=future_x, y=future["Price"], name="20-session forecast", mode="lines+markers", line=dict(color="#38C7B7", width=2.5, dash="dash"), marker=dict(size=6)))
fig.add_hline(y=start_price, line_dash="dot", line_color="#B4C4D4", annotation_text=f"Forecast origin ${start_price:.2f}")
fig.update_layout(template="plotly_dark", height=470, margin=dict(l=10,r=10,t=35,b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", yaxis_title="Price (USD)", xaxis_title="Historical dates / forecast sessions", legend=dict(orientation="h", y=1.12))
st.plotly_chart(fig, use_container_width=True)

st.subheader("Forecast detail")
display = table.copy()
display.columns = ["Session", "Predicted return (%)", "Predicted close (USD)"]
st.dataframe(display.style.format({"Predicted return (%)": "{:+.3f}%", "Predicted close (USD)": "${:,.2f}"}), use_container_width=True, hide_index=True)
csv = table.to_csv(index=False).encode("utf-8")
st.download_button("Download forecast CSV", data=csv, file_name="mcd_20_session_forecast.csv", mime="text/csv")
st.caption(tr("stock_warning", lang))
