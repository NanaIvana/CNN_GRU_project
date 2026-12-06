import streamlit as st
from app_utils import load_css,page_header,t
load_css()
page_header(t("method_title"),"How each model transforms input data into an output.")
a,b=st.columns(2,gap="large")
with a:
 st.markdown(f'<div class="glass"><div class="eyebrow">COMPUTER VISION</div><h2>{t("method_skin")}</h2><p class="muted">{t("skin_method")}</p><h3>Output</h3><p class="muted">Five class probabilities, ranked from highest to lowest, with the top class and confidence displayed.</p></div>',unsafe_allow_html=True)
with b:
 st.markdown(f'<div class="glass"><div class="eyebrow">TIME-SERIES FORECASTING</div><h2>{t("method_stock")}</h2><h3>Output</h3><p class="muted">Twenty predicted daily returns and reconstructed adjusted closing prices, with a downloadable CSV.</p></div>',unsafe_allow_html=True)
st.write("")
st.markdown(f'<div class="glass"><div class="eyebrow">RESPONSIBLE USE</div><h3>{t("not_medical")}</h3><p class="muted">{t("not_financial")}</p><p class="muted">Model outputs can be uncertain and may be affected by data quality, distribution shifts and external events.</p></div>',unsafe_allow_html=True)
